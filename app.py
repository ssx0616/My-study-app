import streamlit as st
import streamlit.components.v1 as components
import datetime
import json
import os
import asyncio
import edge_tts
import base64
import glob
import importlib.util
import urllib.request
import urllib.parse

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

# ========== 语音生成工具 (Edge TTS 真实音频版) ==========
async def _generate_single_audio_async(text, voice):
    communicate = edge_tts.Communicate(text, voice)
    audio_data = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_data += chunk["data"]
    return audio_data

@st.cache_data(show_spinner=False)
def get_tts_audio(text, voice="en-US-GuyNeural"):
    try:
        audio_data = asyncio.run(_generate_single_audio_async(text, voice))
        b64 = base64.b64encode(audio_data).decode()
        return f'<audio controls src="data:audio/mp3;base64,{b64}" style="height: 35px; width: 100%;"></audio>'
    except Exception as e:
        return f"<p style='color:orange; font-size:12px;'>语音加载失败，请检查网络后刷新。</p>"

@st.cache_data(show_spinner=False)
def get_mixed_dialogue_audio(dialogue_list, voice_mapping):
    async def _fetch_mixed():
        full_audio = b""
        for line in dialogue_list:
            voice = voice_mapping.get(line["role"], "en-US-AriaNeural")
            audio_chunk = await _generate_single_audio_async(line["en"], voice)
            full_audio += audio_chunk
        return full_audio
    try:
        audio_data = asyncio.run(_fetch_mixed())
        b64 = base64.b64encode(audio_data).decode()
        return f'''
        <audio id="fullPlayer" controls src="data:audio/mp3;base64,{b64}" style="height: 40px; width: 100%;" onloadedmetadata="this.playbackRate = 0.9;"></audio>
        '''
    except Exception as e:
        return f"<p style='color:orange; font-size:12px;'>混音合成失败，可能是网络原因，请刷新重试。</p>"

# ========== 核心：动态加载外部数据 ==========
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

def load_weekly_news():
    filepath = "weekly_news.py"
    if os.path.exists(filepath):
        try:
            spec = importlib.util.spec_from_file_location("weekly_news", filepath)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            if hasattr(module, "WEEKLY_NEWS_LIST"):
                return module.WEEKLY_NEWS_LIST
        except Exception as e:
            st.error(f"加载周报失败: {e}")
    return []

DAILY_DATA = load_all_weeks()
if not DAILY_DATA:
    DAILY_DATA = {"提示": {"scene": "未找到数据文件", "dialogue": [], "words": []}}

WEEKLY_NEWS_LIST = load_weekly_news()

# ========== 页面与状态 ==========
st.set_page_config(page_title="航运英语与知识库", layout="centered")

if "data" not in st.session_state:
    st.session_state.data = load_data()

st.sidebar.title("🚢 航运学习中心")
menu = st.sidebar.radio("导航", ["🎧 英语情景练习", "📖 随查词典", "📚 知识库与书签", "📈 每周航运资讯", "📝 我的单词本"])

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
        
        voice_mapping = {
            "Agent": "en-US-GuyNeural", "Captain": "en-GB-RyanNeural",
            "Buyer": "en-US-JennyNeural", "Seller": "en-GB-SoniaNeural",
            "PSCO": "en-AU-WilliamNeural", "Owner": "en-US-GuyNeural",
            "Charterer": "en-US-AriaNeural"
        }

        st.markdown("### 🔊 沉浸式听力 (多角色混音版)")
        st.caption("⏳ 首次点击生成约需 10-15 秒。已为您调至 0.9 倍速。")
        st.markdown(get_mixed_dialogue_audio(data["dialogue"], voice_mapping), unsafe_allow_html=True)
        
        st.markdown("---")
        with st.expander("👇 展开逐句精听 (带发音和中文)", expanded=False):
            for idx, line in enumerate(data["dialogue"]):
                st.markdown(f"**{line['role']}:** {line['en']}")
                st.markdown(f"<span style='color:gray; font-size:14px;'>{line['zh']}</span>", unsafe_allow_html=True)
                voice = voice_mapping.get(line["role"], "en-US-AriaNeural")
                st.markdown(get_tts_audio(line['en'], voice), unsafe_allow_html=True)
        
        st.markdown("---")
        st.subheader("🎭 角色扮演训练 (盲听模式)")
        available_roles = list(set([line["role"] for line in data["dialogue"]]))
        role = st.radio("选择你要扮演的角色：", available_roles)
        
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
                if st.button(w['en'], key=f"w_{w['en']}"):
                    st.markdown(get_tts_audio(w['en'], "en-US-AriaNeural"), unsafe_allow_html=True)
                st.markdown(f"<div style='font-size:14px; color:gray; margin-top:-10px;'>{w['zh']}</div><br>", unsafe_allow_html=True)
                    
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
# 新增模块：随查词典
# ==========================================
elif menu == "📖 随查词典":
    st.title("📖 随查词典")
    st.caption("输入生词，立刻听发音、看英文释义，或直接跳转有道词典看中文。")
    
    word = st.text_input("输入英文单词 (例如: manifest, demurrage, bunker)", "").strip()
    
    if word:
        # 发音
        st.markdown("#### 🔊 发音")
        st.markdown(get_tts_audio(word, "en-US-AriaNeural"), unsafe_allow_html=True)
        
        # 查英文释义
        st.markdown("#### 📘 英文释义与例句")
        try:
            url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{urllib.parse.quote(word)}"
            req = urllib.request.Request(url)
            with urllib.request.urlopen(req) as response:
                data = json.loads(response.read().decode())
            
            for entry in data:
                if 'phonetics' in entry and entry['phonetics']:
                    phonetic = entry['phonetics'][0].get('text', '')
                    if phonetic:
                        st.markdown(f"**音标**: `{phonetic}`")
                
                for meaning in entry.get('meanings', []):
                    part_of_speech = meaning.get('partOfSpeech', '')
                    st.markdown(f"**[{part_of_speech}]**")
                    for definition in meaning.get('definitions', []):
                        st.markdown(f"- {definition.get('definition', '')}")
                        if 'example' in definition:
                            st.markdown(f"  *例: {definition['example']}*")
        except Exception as e:
            st.info("未在开源英英词库中找到该词（可能是航运合成词）。")

        # 查中文翻译
        st.markdown("---")
        st.markdown("#### 🇨🇳 查中文翻译")
        
        youdao_url = f"https://dict.youdao.com/result?word={urllib.parse.quote(word)}&lang=en"
        
        st.markdown(
            f'''
            <a href="{youdao_url}" target="_blank" style="display: inline-block; padding: 10px 20px; background-color: #D93025; color: white; text-decoration: none; border-radius: 5px; font-weight: bold; text-align: center; margin-top: 10px;">
                👉 点击查看有道中文释义
            </a>
            ''', 
            unsafe_allow_html=True
        )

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
# 模块三：每周航运资讯 (支持历史折叠)
# ==========================================
elif menu == "📈 每周航运资讯":
    st.title("📈 每周航运资讯")
    
    if not WEEKLY_NEWS_LIST:
        st.info("暂无周报数据。请在 weekly_news.py 中添加内容。")
    else:
        # 遍历列表，最新的在最上面，自动生成折叠框
        for i, news in enumerate(WEEKLY_NEWS_LIST):
            # 默认展开最新的一期（索引0），旧的折叠
            is_latest = (i == 0)
            with st.expander(f"📅 {news['title']}", expanded=is_latest):
                st.markdown(news['content'])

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
