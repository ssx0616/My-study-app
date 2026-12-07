import streamlit as st
import datetime
import json
import os
import asyncio
import edge_tts
from streamlit.components.v1 import html
import base64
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

# ========== 语音生成工具 (Edge TTS - 原生慢速版) ==========
async def _generate_single_audio_async(text, voice):
    communicate = edge_tts.Communicate(text, voice)
    audio_data = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_data += chunk["data"]
    return audio_data

@st.cache_data(show_spinner=False)
def get_tts_audio(text, voice="en-US-GuyNeural-Slow"):
    try:
        audio_data = asyncio.run(_generate_single_audio_async(text, voice))
        b64 = base64.b64encode(audio_data).decode()
        return f'<audio controls src="data:audio/mp3;base64,{b64}" style="height: 35px; width: 100%;"></audio>'
    except Exception as e:
        return f"<p style='color:orange; font-size:12px;'>语音加载失败，请刷新。</p>"

@st.cache_data(show_spinner=False)
def get_mixed_dialogue_audio(dialogue_list, voice_mapping):
    async def _fetch_mixed():
        full_audio = b""
        for line in dialogue_list:
            voice = voice_mapping.get(line["role"], "en-US-AriaNeural-Slow")
            audio_chunk = await _generate_single_audio_async(line["en"], voice)
            full_audio += audio_chunk
        return full_audio
    try:
        audio_data = asyncio.run(_fetch_mixed())
        b64 = base64.b64encode(audio_data).decode()
        return f'<audio controls src="data:audio/mp3;base64,{b64}" style="height: 40px; width: 100%;"></audio>'
    except Exception as e:
        return f"<p style='color:orange; font-size:12px;'>混音合成失败，请刷新重试。</p>"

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
        
        # 全部使用 -Slow 慢速发音人
        voice_mapping = {
            "Agent": "en-US-GuyNeural-Slow", 
            "Captain": "en-GB-RyanNeural-Slow",
            "Buyer": "en-US-JennyNeural-Slow", 
            "Seller": "en-GB-SoniaNeural-Slow",
            "PSCO": "en-AU-WilliamNeural-Slow", 
            "Owner": "en-US-GuyNeural-Slow",
            "Charterer": "en-US-AriaNeural-Slow"
        }

        st.markdown("### 🔊 沉浸式听力 (慢速版)")
        st.caption("⏳ 首次点击生成约需 10-15 秒，合成后即可顺畅播放。")
                # 浏览器原生 TTS 一键连播
        js_full_text = " ".join([line["en"] for line in data["dialogue"]])
        full_tts_html = f"""
        <button onclick="speakFull()" style="padding:10px 20px; font-size:16px; background-color:#4CAF50; color:white; border:none; border-radius:5px; cursor:pointer;">
        🔊 播放整段对话 (浏览器发音)
        </button>
        <script>
        function speakFull() {{
            var u = new SpeechSynthesisUtterance("{js_full_text}");
            u.lang = 'en-US';
            u.rate = 0.85;
            speechSynthesis.speak(u);
        }}
        </script>
        """
        html(full_tts_html, height=60)
        
        st.markdown("---")
        with st.expander("👇 展开逐句精听 (带发音和中文)", expanded=False):
            for idx, line in enumerate(data["dialogue"]):
                voice = voice_mapping.get(line["role"], "en-US-AriaNeural-Slow")
                st.markdown(f"**{line['role']}:** {line['en']}")
                st.markdown(f"<span style='color:gray; font-size:14px;'>{line['zh']}</span>", unsafe_allow_html=True)
                                line_tts_html = f"""
                <button onclick="speakLine()" style="padding:5px 10px; font-size:14px; background-color:#007BFF; color:white; border:none; border-radius:3px; cursor:pointer;">
                🔊 听这句
                </button>
                <script>
                function speakLine() {{
                    var u = new SpeechSynthesisUtterance("{line['en']}");
                    u.lang = 'en-US';
                    u.rate = 0.85;
                    speechSynthesis.speak(u);
                }}
                </script>
                """
                html(line_tts_html, height=40)
        
        st.markdown("---")
        st.subheader("🎭 角色扮演训练 (盲听模式)")
        available_roles = list(set([line["role"] for line in data["dialogue"]]))
        role = st.radio("选择你要扮演的角色：", available_roles)
        st.info("英文台词已隐藏，只显示中文。请对着麦克风说出英文，说完可点『看提示』核对。")
        
        for line in data["dialogue"]:
            if line["role"] == role:
                st.markdown(f"🎤 **你的台词 ({line['role']}):**")
                st.markdown(f"💬 中文提示：**{line['zh']}**") # 中文一直显示
                col1, col2 = st.columns([1, 1])
                with col1:
                    if st.button(f"👀 看英文原句", key=f"hint_{line['en']}"):
                        st.info(f"{line['en']}")
                with col2:
                    st.audio_input("录音练习", key=f"rec_{line['en']}")
            else:
                st.markdown(f"**对方 ({line['role']}):** {line['en']}")
        
        st.markdown("---")
        st.subheader(f"🔑 今日核心词汇 ({len(data['words'])}个)")
        cols = st.columns(3)
        for i, w in enumerate(data['words']):
            with cols[i % 3]:
                # 把英文单词做成按钮，点一下直接播报
                if st.button(w['en'], key=f"w_{w['en']}"):
                    st.markdown(get_tts_audio(w['en'], "en-US-AriaNeural-Slow"), unsafe_allow_html=True)
                st.caption(w['zh'])
                    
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
        st.warning("未找到知识库内容。")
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
                                # 盲考模式：用折叠框隐藏中文
                                with st.expander(f"🔹 {en_text}"):
                                    st.markdown(f"**中文：{zh_text}**")
                            else:
                                # 正常模式：左英右中
                                col_en, col_zh = st.columns([1, 1])
                                with col_en:
                                    st.markdown(f"🔹 **{en_text}**")
                                with col_zh:
                                    st.markdown(f"{zh_text}")
                st.markdown("---")
        except Exception as e:
            st.error(f"数据读取异常，请刷新页面。")
