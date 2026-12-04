import streamlit as st
import datetime
import json
import os
import asyncio
import edge_tts
import base64

# ========== 数据存储 ==========
DATA_FILE = "learning_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"records": {}, "bookmark": "", "notes": ""}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# ========== 语音生成工具 (Edge TTS) ==========
@st.cache_data(show_spinner=False)
def get_tts_audio(text, voice="en-US-GuyNeural"):
    """生成真人语音，缓存结果避免重复请求"""
    try:
        communicate = edge_tts.Communicate(text, voice)
        audio_data = b""
        async def fetch():
            nonlocal audio_data
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    audio_data += chunk["data"]
        asyncio.run(fetch())
        b64 = base64.b64encode(audio_data).decode()
        return f'<audio controls src="data:audio/mp3;base64,{b64}" style="height: 35px; width: 100%;"></audio>'
    except Exception as e:
        return f"<p style='color:red;'>语音生成失败，请检查网络: {e}</p>"

# ========== 学习内容数据 (Day 1-3 示例) ==========
DAILY_DATA = {
    "Day 1": {
        "scene": "靠港前代理与船长的沟通",
        "dialogue": [
            {"role": "Agent", "en": "Good morning, Captain. This is David from Ocean Star Agency. Your vessel will berth at Terminal 3 tomorrow at 08:00.", "zh": "早上好，船长。我是海洋之星代理的David。您的船明天早上8点靠3号泊位。"},
            {"role": "Captain", "en": "Good morning. Has the pilot been arranged?", "zh": "早上好。引航员安排好了吗？"},
            {"role": "Agent", "en": "Yes, pilotage is confirmed for 06:30. Two tugboats will assist.", "zh": "是的，引航确认在06:30。会有两艘拖轮协助。"},
            {"role": "Captain", "en": "What about customs clearance?", "zh": "清关呢？"},
            {"role": "Agent", "en": "We’ve submitted the manifest. Clearance should be done before noon.", "zh": "我们已经提交了舱单。清关应该在中午前完成。"},
            {"role": "Captain", "en": "Great. Please ensure the cargo is ready for loading.", "zh": "太好了。请确保货物准备好装船。"}
        ],
        "words": [
            {"en": "vessel", "zh": "船舶"}, {"en": "berth", "zh": "泊位"},
            {"en": "pilotage", "zh": "引航"}, {"en": "tugboat", "zh": "拖轮"},
            {"en": "customs clearance", "zh": "清关"}, {"en": "manifest", "zh": "舱单"},
            {"en": "cargo", "zh": "货物"}, {"en": "Terminal", "zh": "码头"},
            {"en": "arrange", "zh": "安排"}, {"en": "submit", "zh": "提交"}
        ]
    },
    "Day 2": {
        "scene": "商务晚餐与滞期费谈判",
        "dialogue": [
            {"role": "Client", "en": "Thanks for coming tonight. How was your flight?", "zh": "感谢今晚能来。航班顺利吗？"},
            {"role": "You", "en": "It was a bit long, but I’m glad to be here. The hotel is excellent.", "zh": "有点长，但我很高兴能来。酒店很不错。"},
            {"role": "Client", "en": "Glad to hear that. Let's talk about the laytime issue over dinner.", "zh": "很高兴听到这个。我们边吃边聊聊装卸时间的问题吧。"},
            {"role": "You", "en": "Sure. We understand the delay was caused by the heavy rain. Can we extend the laytime?", "zh": "好的。我们理解延误是大雨造成的。我们能延长装卸时间吗？"},
            {"role": "Client", "en": "We can discuss it. But the charterer is pushing for demurrage.", "zh": "可以讨论。但租家正在施压要求滞期费。"}
        ],
        "words": [
            {"en": "laytime", "zh": "装卸时间"}, {"en": "delay", "zh": "延误"},
            {"en": "extend", "zh": "延长"}, {"en": "charterer", "zh": "租家"},
            {"en": "demurrage", "zh": "滞期费"}, {"en": "negotiate", "zh": "谈判"},
            {"en": "excellent", "zh": "优秀的"}, {"en": "issue", "zh": "问题"}
        ]
    }
}

# ========== 中文知识库 (教科书模式) ==========
KNOWLEDGE_BASE = [
    {
        "id": "ch1",
        "title": "第一章：船舶管理基础与 ISM 体系",
        "summary": "ISM 体系强制要求船舶建立 SMS 安全管理体系。船东/管理公司需持有 DOC 证书，船舶需持有 SMC 证书，这是船舶合法营运的底线。",
        "content": """1. 核心职能：船东或管理公司负责配员、物资补给、维护保养和保险安排。
2. ISM Code (国际安全管理规则)：要求公司建立安全管理体系 (SMS)。
3. DOC 与 SMC：公司需取得符合证明 (DOC)，船舶需取得安全管理证书 (SMC)。船级社或船旗国负责审核。"""
    },
    {
        "id": "ch2",
        "title": "第二章：船舶买卖 (Sale and Purchase)",
        "summary": "二手船买卖多采用 SALEFORM 格式。2025版强化了 KYC 及托管代理（Escrow）机制，买卖双方在交船前需完成严格的检验与文件交接。",
        "content": """1. 标准合同：最常用的是 BIMCO 的 SALEFORM 2025。
2. 托管机制：押金（通常10%）必须交由第三方托管代理，不可直接打给卖方。
3. 现状交付：原则上按交船时的实际状况交付 (As is, where is)，但卖方必须保证船级证书干净有效。"""
    }
]

# ========== 行业资讯 ==========
WEEKLY_MARKET = {
    "title": "第 49 周航运市场简报",
    "rates": "Capesize 日租金约 $43,000/天 (周涨8%)；Panamax 约 $18,500/天；Supramax 约 $16,000/天。",
    "deals": [
        "海岬型 'ASL OTS 2' 轮 (18.1万吨, 2012年建)，以 4850 万美元成交。",
        "超灵便型 'GANNET BULKER' 轮 (5.78万吨, 2010年建)，以约 1625 万美元售予亚洲买家。"
    ]
}

# ========== 页面与状态 ==========
st.set_page_config(page_title="航运英语与知识库", layout="centered")

if "data" not in st.session_state:
    st.session_state.data = load_data()

# 初始化左侧导航
st.sidebar.title("🚢 航运学习中心")
menu = st.sidebar.radio("导航", ["🎧 英语情景练习", "📚 知识库与书签", "📈 每周航运资讯", "📝 我的单词本"])

# ==========================================
# 模块一：英语情景练习
# ==========================================
if menu == "🎧 英语情景练习":
    st.title("🎧 每日情景练习")
    st.caption("每天2分钟，听、说、练。")
    
    day_choice = st.selectbox("选择练习场景 (后续会随日期更新)", list(DAILY_DATA.keys()))
    data = DAILY_DATA[day_choice]
    
    st.header(data["scene"])
    
    # --- 播放整段对话 ---
    with st.expander("🔊 收听整段对话 (真人发音)", expanded=False):
        for idx, line in enumerate(data["dialogue"]):
            voice = "en-US-GuyNeural" if line["role"] in ["Agent", "Client"] else "en-US-JennyNeural"
            st.markdown(f"**{line['role']}:** {line['en']}")
            st.markdown(get_tts_audio(line['en'], voice), unsafe_allow_html=True)
    
    # --- 角色扮演练习 ---
    st.markdown("---")
    st.subheader("🎭 角色扮演训练")
    role = st.radio("选择你要扮演的角色：", ["Agent", "Captain", "Client", "You", "任意角色"])
    
    st.info("进入角色后，对方的台词会显示，你的台词会隐藏。请对着麦克风说出来，录完可回放。")
    
    for line in data["dialogue"]:
        if line["role"] == role:
            st.markdown(f"🎤 **你的台词 ({line['role']}):**")
            col1, col2 = st.columns([1, 1])
            with col1:
                if st.button(f"👀 看提示", key=f"hint_{line['en']}"):
                    st.info(f"{line['en']} (翻译: {line['zh']})")
            with col2:
                st.audio_input("录音练习", key=f"rec_{line['en']}", label_visibility="collapsed")
        else:
            st.markdown(f"**对方 ({line['role']}):** {line['en']}")
    
    # --- 中文翻译置底 ---
    st.markdown("---")
    with st.expander("📖 查看完整中文翻译 (练完再看)", expanded=False):
        for line in data["dialogue"]:
            st.markdown(f"**{line['role']}:** {line['zh']}")
            
    # --- 核心词汇 ---
    st.markdown("---")
    st.subheader(f"🔑 今日核心词汇 ({len(data['words'])}个)")
    cols = st.columns(3)
    for i, w in enumerate(data["words"]):
        with cols[i % 3]:
            st.markdown(f"**{w['en']}** - {w['zh']}")
            # 只让用户点发音，不自动生成太多音频
            if st.button(f"🔊 听", key=f"w_{w['en']}"):
                st.markdown(get_tts_audio(w['en']), unsafe_allow_html=True)
                
    # 记录单词本
    if st.button("✅ 完成今日学习，存入单词本"):
        today_str = str(datetime.date.today())
        if today_str not in st.session_state.data["records"]:
            st.session_state.data["records"][today_str] = []
        for w in data["words"]:
            if w['en'] not in st.session_state.data["records"][today_str]:
                st.session_state.data["records"][today_str].append(w['en'])
        save_data(st.session_state.data)
        st.success("已存入今日单词本！可在左侧『我的单词本』查看。")

# ==========================================
# 模块二：知识库与书签
# ==========================================
elif menu == "📚 知识库与书签":
    st.title("📚 行业知识库")
    
    # 书签与笔记
    st.sidebar.markdown("### 🔖 我的书签")
    saved_bookmark = st.sidebar.text_input("读到哪一章了？", value=st.session_state.data.get("bookmark", ""))
    saved_notes = st.sidebar.text_area("个人笔记备注", value=st.session_state.data.get("notes", ""))
    
    if saved_bookmark != st.session_state.data.get("bookmark") or saved_notes != st.session_state.data.get("notes"):
        st.session_state.data["bookmark"] = saved_bookmark
        st.session_state.data["notes"] = saved_notes
        save_data(st.session_state.data)
        st.sidebar.success("✅ 书签已自动保存")
        
    if saved_bookmark:
        st.info(f"📌 **当前书签进度：** {saved_bookmark}")
    
    # 展示知识库章节
    for chapter in KNOWLEDGE_BASE:
        with st.expander(f"📖 {chapter['title']}"):
            st.markdown(f"**💡 核心复盘：** *{chapter['summary']}*")
            st.markdown("---")
            st.text(chapter['content'])
            if st.button(f"标记读到这里 (设为书签)", key=f"mark_{chapter['id']}"):
                st.session_state.data["bookmark"] = chapter['title']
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
# 模块四：极简单词本
# ==========================================
elif menu == "📝 我的单词本":
    st.title("📝 我的单词本")
    st.caption("极简记录，按日期倒序，方便日后复习。")
    
    records = st.session_state.data.get("records", {})
        records = st.session_state.data.get("records", {})
    
    # 兼容性修复：防止云端把字典变成列表
    if isinstance(records, list):
        records = {}
        st.session_state.data["records"] = {}

    if not records:
        st.info("还没有记录。去『英语情景练习』完成学习并点击保存吧。")
    else:
        try:
            # 按日期倒序排列
            for date_str in sorted(records.keys(), reverse=True):
                words = records[date_str]
                st.markdown(f"#### 📅 {date_str}")
                if isinstance(words, list):
                    st.markdown(f"{', '.join(words)}")
                else:
                    st.markdown(f"{words}")
                st.markdown("---")
        except Exception as e:
            st.error(f"数据读取异常，请尝试点击「完成今日学习」重新保存。错误：{e}")
