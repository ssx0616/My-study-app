import streamlit as st
import datetime
import json
import os
import random

# ========== 数据文件路径 ==========
DATA_FILE = "learning_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"words": {}, "knowledge": {}, "reading": {}, "records": []}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# ========== 第一周英语单词（航运/船舶管理/买卖） ==========
WEEK1_WORDS = {
    "Day 1": [
        {"en": "vessel", "zh": "船舶", "example": "The vessel will arrive at berth 5 tomorrow."},
        {"en": "berth", "zh": "泊位", "example": "We need to confirm the berth allocation."},
        {"en": "ETA", "zh": "预计到港时间", "example": "Please confirm the ETA."},
        {"en": "pilotage", "zh": "引航", "example": "Pilotage is arranged for 06:00."},
        {"en": "tugboat", "zh": "拖轮", "example": "Two tugboats are required."},
        {"en": "customs clearance", "zh": "清关", "example": "Customs clearance may take two days."},
        {"en": "manifest", "zh": "舱单", "example": "Please send the cargo manifest."},
        {"en": "laytime", "zh": "装卸时间", "example": "Laytime starts after NOR accepted."},
        {"en": "agent", "zh": "代理", "example": "The local agent will handle customs."},
        {"en": "cargo", "zh": "货物", "example": "The cargo is ready for loading."},
    ],
    "Day 2": [
        {"en": "ship management", "zh": "船舶管理", "example": "The ship management company handles crewing and insurance."},
        {"en": "crewing", "zh": "配员", "example": "Crewing is one of the core services of ship management."},
        {"en": "technical management", "zh": "技术管理", "example": "Technical management includes maintenance and dry docking."},
        {"en": "insurance", "zh": "保险", "example": "The manager ensures all necessary insurance is in place."},
        {"en": "classification society", "zh": "船级社", "example": "The vessel must comply with classification society rules."},
        {"en": "dry docking", "zh": "进坞检修", "example": "Dry docking is scheduled for next month."},
        {"en": "P&I Club", "zh": "保赔协会", "example": "The vessel is covered by a reputable P&I Club."},
        {"en": "safety management system", "zh": "安全管理体系", "example": "The SMS must be followed at all times."},
        {"en": "vetting", "zh": "审核/检查", "example": "The vessel passed the oil major vetting."},
        {"en": "charterer", "zh": "租家", "example": "The charterer requested a change of loading port."},
    ],
    "Day 3": [
        {"en": "memorandum of agreement", "zh": "买卖合同（MoA）", "example": "The MoA was signed yesterday."},
        {"en": "deposit", "zh": "押金", "example": "The deposit is usually 10% of the purchase price."},
        {"en": "escrow agent", "zh": "托管代理", "example": "The escrow agent will hold the deposit."},
        {"en": "delivery", "zh": "交船", "example": "Delivery is expected by the end of the month."},
        {"en": "cancelling date", "zh": "解约日", "example": "If delivery is not made by the cancelling date, the buyer may terminate."},
        {"en": "notice of readiness", "zh": "准备就绪通知书（NOR）", "example": "The seller must tender a valid NOR."},
        {"en": "inspection", "zh": "检验", "example": "The buyer will conduct a pre-purchase inspection."},
        {"en": "bunkers", "zh": "燃油", "example": "Bunkers remaining on board will be paid by the buyer."},
        {"en": "spares", "zh": "备件", "example": "Spares on board are included in the sale."},
        {"en": "KYC", "zh": "了解你的客户", "example": "Both parties must provide KYC documents."},
    ],
}

# ========== 中文知识卡：船舶管理 & 船舶买卖 ==========
KNOWLEDGE_CARDS = [
    {
        "id": "km1",
        "topic": "船舶管理",
        "title": "船舶管理公司的核心职能",
        "content": """船东可以自己管理船舶，也可以委托专业船舶管理公司。管理公司负责：配备船员（船长、轮机长、各级船员），确保他们持有合规证书；保证船上食物、燃料、机油、配件充足；确保船长拥有最新海图和航海数据；为船舶投保各类险种（船壳险、保赔险、油污清理险等）。"""
    },
    {
        "id": "ks1",
        "topic": "船舶买卖",
        "title": "SALEFORM 2025 的关键变化",
        "content": """SALEFORM 是二手船买卖最常用的标准合同。2025 版最重要的变化是：把原来的“押金持有人”改为正式的托管代理结构，托管协议必须和买卖合同（MoA）同时签署交换，押金才能支付。同时新增了 KYC/反洗钱合规要求，双方必须及时提供相关文件。"""
    },
    {
        "id": "ks2",
        "topic": "船舶买卖",
        "title": "“现状、原地”原则与例外",
        "content": """二手船买卖的核心原则是“现状、原地”（as is, where is）：卖方按交船时实际状况交付，交船后发现问题卖方不保修。但例外是：卖方必须保证船级证书有效、所有证书干净。这是买方最重要的保护条款。"""
    },
    {
        "id": "ks3",
        "topic": "船舶买卖",
        "title": "解约日与交易损失",
        "content": """SALEFORM 规定卖方必须提前通知预计交船日期。如果卖方过失导致无法在解约日前完成合法过户，买方可以解约并索赔“交易损失”（loss of bargain）。2025 版明确把这一救济写入了标准条款。"""
    },
    {
        "id": "km2",
        "topic": "船舶管理",
        "title": "技术管理与船员管理的分工",
        "content": """船舶管理通常分为两块：技术管理（维护、进坞、修理、保险、船级社合规）和船员管理（招聘、培训、证书管理、工资发放）。管理公司可以同时提供两者，也可以只提供其中一项。SHIPMAN 是常用的船舶管理标准合同。"""
    },
]

# ========== 每周行业阅读 ==========
WEEKLY_READING = {
    "week1": {
        "title": "上海航运交易所国际船舶交易平台上线",
        "summary": """上海航运交易所“上海国际船舶交易平台”正式上线运行，在原中华船舶交易网基础上升级，具备挂牌交易、招投标、竞价拍卖、自主撮合、跨境交易等多种交易模式。平台覆盖新造船、二手船、船舶拆解等不同品类，旨在为境内外航运主体提供一站式船舶交易综合解决方案。""",
        "questions": [
            {
                "q": "这个平台是由哪家机构上线的？",
                "options": ["BIMCO", "上海航运交易所", "挪威船舶经纪人协会", "中国船级社"],
                "answer": "上海航运交易所"
            },
            {
                "q": "平台支持以下哪种交易模式？",
                "options": ["仅挂牌交易", "仅竞价拍卖", "挂牌、招投标、竞价拍卖等多种模式", "仅跨境交易"],
                "answer": "挂牌、招投标、竞价拍卖等多种模式"
            },
        ]
    }
}


# ========== 页面配置 ==========
st.set_page_config(page_title="航运商务英语 + 船舶知识", layout="wide")

# ========== 初始化 session ==========
if "data" not in st.session_state:
    st.session_state.data = load_data()
if "today_word_index" not in st.session_state:
    st.session_state.today_word_index = 0
if "current_tab" not in st.session_state:
    st.session_state.current_tab = "英语学习"


# ========== 侧边栏 ==========
st.sidebar.title("📚 学习中心")
st.sidebar.caption(f"今天：{datetime.date.today()}")

tab_options = ["英语学习", "行业知识", "学习记录"]
choice = st.sidebar.radio("选择模块", tab_options, index=tab_options.index(st.session_state.current_tab))
st.session_state.current_tab = choice


# ========== 工具函数 ==========
def get_today_day():
    """根据本周已过去的天数决定用哪天的词，简单轮转"""
    weekday = datetime.date.today().weekday()  # 0=周一
    day_names = ["Day 1", "Day 2", "Day 3", "Day 3", "Day 3", "Day 3", "Day 3"]
    return day_names[min(weekday, 6)]

def record_activity(activity_type, detail):
    record = {
        "date": str(datetime.date.today()),
        "time": datetime.datetime.now().strftime("%H:%M"),
        "type": activity_type,
        "detail": detail
    }
    st.session_state.data["records"].append(record)
    save_data(st.session_state.data)


# ============================================================
# 模块一：英语学习
# ============================================================
if st.session_state.current_tab == "英语学习":
    st.title("🚢 航运商务英语")
    st.caption("听 → 说 → 确认。不学语法，只练能用的。")

    today_day = get_today_day()
    words = WEEK1_WORDS[today_day]

    st.subheader(f"📅 今日单词（{today_day}）")
    st.info(f"共 {len(words)} 个词。先听发音，再跟读，最后看释义。")

    # 单词卡片
    for i, w in enumerate(words):
        with st.expander(f"{i+1}. {w['en']}  —  点击展开", expanded=(i == 0)):
            col1, col2 = st.columns([1, 2])

            with col1:
                st.markdown(f"### {w['en']}")
                # 用浏览器 TTS 朗读
                tts_html = f"""
                <button onclick="speak('{w['en']}')" style="margin-bottom:8px;">🔊 听单词</button>
                <button onclick="speak('{w['example']}')" style="margin-bottom:8px;">🔊 听例句</button>
                <script>
                function speak(text) {{
                    var u = new SpeechSynthesisUtterance(text);
                    u.lang = 'en-US';
                    u.rate = 0.9;
                    speechSynthesis.speak(u);
                }}
                </script>
                """
                st.components.v1.html(tts_html, height=80)

            with col2:
                st.markdown(f"**中文**：{w['zh']}")
                st.markdown(f"**例句**：*{w['example']}*")

            # 录音跟读
            st.markdown("---")
            st.markdown("**🎤 跟读录音**（录完后回放，自己对比）")
            audio = st.audio_input(f"录制 {w['en']}", key=f"audio_{today_day}_{i}")
            if audio:
                st.audio(audio)
                st.caption("回放你的录音，和上面的 TTS 发音对比。")

    # 每日复习答题
    st.markdown("---")
    st.subheader("✅ 今日复习答题")
    st.caption("从今天学的词里随机出题。")

    if len(words) >= 4:
        quiz_word = random.choice(words)
        distractors = random.sample([x for x in words if x["en"] != quiz_word["en"]], 3)
        options = [quiz_word["zh"]] + [d["zh"] for d in distractors]
        random.shuffle(options)

        answer = st.radio(f"“{quiz_word['en']}” 的意思是？", options, key=f"quiz_{datetime.date.today()}")
        if st.button("提交答案"):
            if answer == quiz_word["zh"]:
                st.success("✅ 正确")
                record_activity("英语答题", f"正确回答 {quiz_word['en']}")
            else:
                st.error(f"❌ 错误。正确答案是：{quiz_word['zh']}")
                record_activity("英语答题", f"答错 {quiz_word['en']}，正确答案 {quiz_word['zh']}")

    # 周末复述题（仅周末显示）
    if datetime.date.today().weekday() >= 5:
        st.markdown("---")
        st.subheader("📝 周末复述答题")
        st.markdown("""
        **题目**：请用英语复述本周学到的航运场景。
        要求：尽可能用上 vessel, berth, pilotage, tugboat, customs clearance, manifest 这几个词。
        """)
        st.markdown("**🎤 录音复述**")
        re_audio = st.audio_input("录制你的复述", key="weekend_retell")
        if re_audio:
            st.audio(re_audio)
            st.caption("回放你的复述，检查是否用上了关键词。")
            record_activity("周末复述", "完成录音复述")


# ============================================================
# 模块二：行业知识
# ============================================================
elif st.session_state.current_tab == "行业知识":
    st.title("📖 行业知识")
    st.caption("中文内容。船舶管理 + 船舶买卖 + 每周行业阅读。")

    # 知识卡片
    st.subheader("📌 今日知识卡")
    today_idx = datetime.date.today().toordinal() % len(KNOWLEDGE_CARDS)
    card = KNOWLEDGE_CARDS[today_idx]
    st.markdown(f"**{card['topic']}** — {card['title']}")
    st.write(card["content"])

    record_activity("知识卡阅读", card["title"])

    # 本周行业阅读
    st.markdown("---")
    st.subheader("📰 本周行业阅读")
    reading = WEEKLY_READING["week1"]
    st.markdown(f"### {reading['title']}")
    st.write(reading["summary"])

    st.markdown("**理解题**")
    for i, q in enumerate(reading["questions"]):
        ans = st.radio(q["q"], q["options"], key=f"read_q_{i}")
        if st.button(f"检查第 {i+1} 题", key=f"check_read_{i}"):
            if ans == q["answer"]:
                st.success("✅ 正确")
            else:
                st.error(f"❌ 正确答案：{q['answer']}")


# ============================================================
# 模块三：学习记录（按日期列表视图）
# ============================================================
elif st.session_state.current_tab == "学习记录":
    st.title("📋 学习记录")
    st.caption("按日期倒序排列，看看你每天学了什么。")

    records = st.session_state.data.get("records", [])

    if not records:
        st.info("还没有学习记录。去「英语学习」或「行业知识」完成一些任务吧。")
    else:
        # 按日期分组
        by_date = {}
        for r in records:
            d = r["date"]
            if d not in by_date:
                by_date[d] = []
            by_date[d].append(r)

        for date_str in sorted(by_date.keys(), reverse=True):
            items = by_date[date_str]
            with st.expander(f"📅 {date_str}（{len(items)} 条记录）", expanded=False):
                for item in items:
                    st.markdown(f"- **{item['time']}** · {item['type']}：{item['detail']}")
