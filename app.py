import streamlit as st
import streamlit.components.v1 as components
import datetime
import json
import os
import glob
import importlib.util

# ========== 数据存储 ==========
DATA_FILE = "learning_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if "records" not in data or not isinstance(data["records"], dict):
                    data["records"] = {}
                if "bookmark" not in data:
                    data["bookmark"] = ""
                if "notes" not in data:
                    data["notes"] = ""
                return data
        except:
            pass
    return {"records": {}, "bookmark": "", "notes": ""}

def save_data(data):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        st.error(f"数据保存失败: {e}")

# ========== 终极多角色连播播放器 (带真实进度条) ==========
def get_full_mixed_audio_player(dialogue_list):
    js_lines = []
    for line in dialogue_list:
        text = line["en"].replace('"', '\\"').replace("'", "\\'").replace("\n", " ")
        role = line["role"]
        
        # 设置基础参数
        pitch = 1.0
        rate = 0.9 # 这里调整为你想要的 90% 语速，比原来的0.85快点
        if role in ["Agent", "Owner"]:
            pitch = 0.9
        elif role == "Captain":
            pitch = 0.8
        elif role in ["Buyer", "Charterer"]:
            pitch = 1.2
        elif role == "Seller":
            pitch = 1.1
        elif role == "PSCO":
            pitch = 0.85
            
        js_lines.append(f'{{text: "{text}", pitch: {pitch}, rate: {rate}}}')
    
    js_array_str = ", ".join(js_lines)
    
    html_code = f"""
    <div style="font-family: sans-serif;">
        <div style="display:flex; align-items:center; gap:10px;">
            <button id="playBtn" onclick="togglePlay()" style="width:40px; height:40px; border-radius:50%; border:none; background:#007BFF; color:white; cursor:pointer; font-size:16px;">▶</button>
            <div style="flex:1;">
                <input type="range" id="progressBar" min="0" max="100" value="0" style="width:100%;">
            </div>
            <span id="timeText" style="font-size:14px; color:#555;">0:00 / 0:00</span>
        </div>
        <p id="status" style="font-size: 12px; color: gray; margin-top: 5px;">状态：准备就绪</p>
    </div>
    
    <script>
        var lines = [{js_array_str}];
        var currentLine = 0;
        var isPlaying = false;
        var isPaused = false;
        var synth = window.speechSynthesis;
        var currentUtterance = null;
        
        var playBtn = document.getElementById("playBtn");
        var statusText = document.getElementById("status");

        function togglePlay() {{
            if (synth.speaking && !synth.paused) {{
                synth.pause();
                isPlaying = false;
                isPaused = true;
                playBtn.innerText = "▶";
                statusText.innerText = "状态：已暂停";
            }} else if (synth.paused) {{
                synth.resume();
                isPlaying = true;
                isPaused = false;
                playBtn.innerText = "⏸";
                statusText.innerText = "状态：播放中...";
            }} else {{
                // 从头开始或者继续
                if (currentLine >= lines.length) currentLine = 0;
                isPlaying = true;
                isPaused = false;
                playBtn.innerText = "⏸";
                playNext();
            }}
        }}

        function playNext() {{
            if (currentLine >= lines.length) {{
                statusText.innerText = "状态：播放完毕";
                isPlaying = false;
                currentLine = 0;
                playBtn.innerText = "▶";
                return;
            }}
            
            if (!isPlaying) return;
            
            var line = lines[currentLine];
            currentUtterance = new SpeechSynthesisUtterance(line.text);
            currentUtterance.lang = 'en-US';
            currentUtterance.rate = line.rate;
            currentUtterance.pitch = line.pitch;
            
            statusText.innerText = `状态：正在播放第 ${{currentLine + 1}} / ${{lines.length}} 句`;
            
            currentUtterance.onend = function() {{
                if (isPlaying) {{
                    currentLine++;
                    // 这里是关键：每句之间停顿 1.5 秒
                    setTimeout(playNext, 1500); 
                }}
            }};
            
            synth.speak(currentUtterance);
        }}
    </script>
    """
    return html_code

# ========== 单句发音按钮 ==========
def get_line_tts_html(text):
    safe_text = text.replace('"', '\\"').replace("'", "\\'").replace("\n", " ")
    html_code = f"""
    <button onclick="speakText()" style="padding:4px 10px; font-size:13px; background-color:#007BFF; color:white; border:none; border-radius:4px; cursor:pointer;">
        🔊 听这句
    </button>
    <script>
    function speakText() {{
        window.speechSynthesis.cancel();
        var u = new SpeechSynthesisUtterance("{safe_text}");
        u.lang = 'en-US';
        u.rate = 0.9; // 单句也改成 90% 语速
        window.speechSynthesis.speak(u);
    }}
    </script>
    """
    return html_code

def get_word_tts_html(text):
    safe_text = text.replace('"', '\\"').replace("'", "\\'")
    html_code = f"""
    <button onclick="speakText()" style="padding:6px 12px; font-size:14px; background-color:#f0f2f6; color:#31333F; font-weight:bold; border:none; border-radius:5px; cursor:pointer; width: 100%; text-align: left;">
        {text}
    </button>
    <script>
    function speakText() {{
        window.speechSynthesis.cancel();
        var u = new SpeechSynthesisUtterance("{safe_text}");
        u.lang = 'en-US';
        u.rate = 0.9; // 单词也改成 90%
        window.speechSynthesis.speak(u);
    }}
    </script>
    """
    return html_code

# ========== 核心：动态加载所有周的数据 ==========
def load_all_weeks():
    all_data = {}
    for filepath in glob.glob("week*_data.py"):
        module_name = os.path.basename(filepath).replace(".py", "")
        try:
            spec = importlib.util.spec_from_file_location(module_name, filepath)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            if hasattr(module, "WEEK_DATA"):
                all_data.update(module.WEEK_DATA)
        except Exception as e:
            st.error(f"加载 {filepath} 失败: {e}")
    return all_data

DAILY_DATA = load_all_weeks()
if not DAILY_DATA:
    DAILY_DATA = {"提示": {"scene": "未找到数据文件", "dialogue": [], "words": []}}

# ========== 行业资讯 ==========
WEEKLY_MARKET = {
    "title": "本周航运市场简报",
    "rates": "Capesize 日租金约 $43,000/天；Panamax 约 $18,500/天；Supramax 约 $16,000/天。",
    "deals": [
        "海岬型 'ASL OTS 2' 轮 (18.1万吨, 2012年建)，以 4850 万美元成交。",
        "超灵便型 'GANNET BULKER' 轮 (5.78万吨, 2010年建)，以约 1625 万美元售予亚洲买家。"
    ]
}

# ========== 页面与状态 ==========
st.set_page_config(page_title="航运英语与知识库", layout="centered")

if "data" not in st.session_state:
    st.session_state.data = load_data()

st.sidebar.title("🚢 航运学习中心")
menu = st.sidebar.radio("导航", ["🎧 英语情景练习", "📚 知识库与书签", "📈 每周航运资讯", "📝 我的单词本"])

# ==========================================
# 模块一：英语情景练习
# ==========================================
if menu == "🎧 英语情景练习":
    st.title("🎧 每日情景练习")
    
    if "提示" in DAILY_DATA:
        st.warning("请先在 GitHub 仓库中创建英语数据文件（如 week1_data.py）。")
    else:
        day_choice = st.selectbox("选择练习场景", list(DAILY_DATA.keys()))
        data = DAILY_DATA[day_choice]
        
        st.header(data["scene"])
        
        # --- 沉浸式听力 ---
        st.markdown("### 🔊 沉浸式听力 (多角色连播版)")
        st.caption("点击播放键，每句间会自动停顿1.5秒。受限于浏览器自带引擎，进度条仅显示播放状态。")
        
        components.html(get_full_mixed_audio_player(data["dialogue"]), height=100)
        
        st.markdown("---")
        
        # --- 逐句精听 ---
        with st.expander("👇 展开逐句精听 (带发音和中文)", expanded=False):
            for idx, line in enumerate(data["dialogue"]):
                st.markdown(f"**{line['role']}:** {line['en']}")
                st.markdown(f"<span style='color:gray; font-size:14px;'>{line['zh']}</span>", unsafe_allow_html=True)
                
                line_btn_html = get_line_tts_html(line['en'])
                components.html(line_btn_html, height=40)
                st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("---")
        st.subheader("🎭 角色扮演训练 (盲听模式)")
        available_roles = list(set([line["role"] for line in data["dialogue"]]))
        role = st.radio("选择你要扮演的角色：", available_roles)
        st.info("英文台词已隐藏，只显示中文。请对着麦克风说出英文，说完可点『看提示』核对。")
        
        for line in data["dialogue"]:
            if line["role"] == role:
                st.markdown(f"🎤 **你的台词 ({line['role']}):**")
                st.markdown(f"💬 中文提示：**{line['zh']}**")
                col1, col2 = st.columns([1, 1])
                with col1:
                    if st.button(f"👀 看英文原句", key=f"hint_{line['en']}"):
                        st.info(f"{line['en']}")
                with col2:
                    st.audio_input("录音练习", key=f"rec_{line['en']}", label_visibility="collapsed")
            else:
                st.markdown(f"**对方 ({line['role']}):** {line['en']}")
        
        st.markdown("---")
        st.subheader(f"🔑 今日核心词汇 ({len(data['words'])}个)")
        cols = st.columns(3)
        for i, w in enumerate(data['words']):
            with cols[i % 3]:
                word_btn_html = get_word_tts_html(w['en'])
                components.html(word_btn_html, height=40)
                st.caption(f"↳ {w['zh']}")
                    
        if st.button("✅ 完成今日学习，存入单词本"):
            today_str = str(datetime.date.today())
            if today_str not in st.session_state.data["records"]:
                st.session_state.data["records"][today_str] = []
            
            for w in data["words"]:
                word_dict = {"en": w['en'], "zh": w['zh']}
                if not any(d.get('en') == w['en'] for d in st.session_state.data["records"][today_str]):
                    st.session_state.data["records"][today_str].append(word_dict)
            
            save_data(st.session_state.data)
            st.success("已存入今日单词本！")

# ==========================================
# 模块二：知识库与书签
# ==========================================
elif menu == "📚 知识库与书签":
    st.title("📚 行业知识库")
    
    st.sidebar.markdown("### 🔖 我的书签")
    saved_bookmark = st.sidebar.text_input("读到哪一章了？", value=st.session_state.data.get("bookmark", ""))
    saved_notes = st.sidebar.text_area("个人笔记备注", value=st.session_state.data.get("notes", ""))
    
    if saved_bookmark != st.session_state.data.get("bookmark") or saved_notes != st.session_state.data.get("notes"):
        st.session_state.data["bookmark"] = saved_bookmark
        st.session_state.data["notes"] = saved_notes
        save_data(st.session_state.data)
        st.sidebar.success("✅ 书签已保存")
        
    if saved_bookmark:
        st.info(f"📌 **当前书签进度：** {saved_bookmark}")
    
    md_files = glob.glob("knowledge/*.md")
    
    if not md_files:
        st.warning("未找到知识库内容。请确保在 GitHub 仓库中创建了 `knowledge` 文件夹，并放入 `.md` 文件。")
    else:
        md_files.sort() 
        for filepath in md_files:
            filename = os.path.basename(filepath)
            title = filename.replace(".md", "")
            
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
                
            with st.expander(f"📖 {title}", expanded=False):
                st.markdown(content)
                if st.button(f"标记读到这里", key=f"mark_{filename}"):
                    st.session_state.data["bookmark"] = title
                    save_data(st.session_state.data)
                    st.success("书签已更新！")
                    st.rerun()

# ==========================================
# 模块三：每周航运资讯
# ==========================================
elif menu == "📈 每周航运资讯":
    st.title("📈 每周航运市场简报")
    st.markdown(f"### {WEEKLY_MARKET['title']}")
    
    st.subheader("💰 各船型当周租金水平")
    st.info(WEEKLY_MARKET["rates"])
    
    st.subheader("🤝 二手船当周成交记录")
    for deal in WEEKLY_MARKET["deals"]:
        st.markdown(f"- {deal}")

# ==========================================
# 模块四：我的单词本（盲考模式）
# ==========================================
elif menu == "📝 我的单词本":
    st.title("📝 我的单词本")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ 清空单词本所有记录"):
            st.session_state.data["records"] = {}
            save_data(st.session_state.data)
            st.success("单词本已清空！")
            st.rerun()
    with col2:
        hide_zh = st.toggle("🙈 开启盲考模式 (隐藏中文)")
    
    st.markdown("---")
    
    records = st.session_state.data.get("records", {})
    
    if not isinstance(records, dict):
        records = {}
        st.session_state.data["records"] = {}

    if not records:
        st.info("还没有记录。去『英语情景练习』完成学习并点击保存吧。")
    else:
        try:
            for date_str in sorted(records.keys(), reverse=True):
                words = records[date_str]
                st.markdown(f"#### 📅 {date_str}")
                
                if isinstance(words, list):
                    for w in words:
                        if isinstance(w, dict):
                            en_text = w.get('en', '')
                            zh_text = w.get('zh', '暂无中文')
                            
                            if hide_zh:
                                with st.expander(f"🔹 {en_text}"):
                                    st.markdown(f"**中文：{zh_text}**")
                            else:
                                col_en, col_zh = st.columns([1, 1])
                                with col_en:
                                    st.markdown(f"🔹 **{en_text}**")
                                with col_zh:
                                    st.markdown(f"{zh_text}")
                st.markdown("---")
        except Exception as e:
            st.error(f"数据读取异常，请刷新页面。")
