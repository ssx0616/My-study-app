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

# ========== 语音生成工具 (Edge TTS) ==========
@st.cache_data(show_spinner=False)
def get_tts_audio(text, voice="en-US-GuyNeural"):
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
        return f"<p style='color:orange; font-size:12px;'>语音加载失败，请刷新。</p>"

# ========== 英语学习数据 ==========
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

# ========== 深度中文知识库 ==========
KNOWLEDGE_BASE = [
    {
        "id": "ch_mgmt_1",
        "title": "第一章：船舶管理总览与商业模式",
        "summary": "船舶管理分为技术管理、船员管理和商务管理三大块。船东可选择自管或委托第三方管理公司。第三方通常采用 SHIPMAN 标准合同，按船舶艘数或吨位收取固定管理费。",
        "content": """【业务如何开展】
1. 商业模式：船舶管理公司（Ship Manager）不拥有船舶，只提供专业服务。收入来源主要是固定的管理费（Management Fee），有时也包括采购物资的佣金或船员派遣的利润。
2. 管理分工：
   - 技术管理（Technical Management）：负责船舶维护、坞修、备件采购、证书管理、应对船级社和PSC检查。
   - 船员管理（Crew Management）：负责全球招募、培训、证书审核、工资发放、差旅安排。
   - 商务管理（Commercial Management）：负责租船（揽货）、航次估算、算油、收取运费/租金、处理装卸货纠纷。
3. 委托流程：船东寻找管理公司 -> 发出尽职调查问卷（DDQ） -> 签署 SHIPMAN 合同 -> 船舶交接给管理公司体系（SMS） -> 开始日常运营。"""
    },
    {
        "id": "ch_mgmt_2",
        "title": "第二章：船舶运营与日常执行",
        "summary": "运营的核心是航次执行（Voyage Operations）。从接指令、港口代理安排、装卸货监控，到签发提单和处理突发事件。24/7 待命是运营的基本要求。",
        "content": """【业务如何开展】
1. 航次指令（Voyage Instruction）：由租家或船东发出，明确装货港、卸货港、货物种类、积载因数、运费条款（如 FILO, FIO, Liner Terms）。
2. 港口代理（Port Agent）：负责安排引航、拖轮、靠泊、清关、船员换班、淡水补给等。代理的选择直接影响船舶在港效率。
3. 装卸监控：运营人员需跟踪装卸速率（Loading/Discharging Rate），如果发现装货慢，需要及时发函（Letter of Protest）给租家保留索赔权利（如滞期费 Demurrage）。
4. 单证流转：大副收据（Mate's Receipt） -> 提单（B/L） -> 舱单（Manifest）。如遇货损，需在单据上批注（Clausing）。"""
    },
    {
        "id": "ch_mgmt_3",
        "title": "第三章：船舶机务与修船管理",
        "summary": "机务管理负责船舶的适航性。核心节点包括：年度检验（Annual Survey）、中间检验（Intermediate Survey）和特检坞修（Special Survey / Dry Docking，通常每5年一次）。",
        "content": """【业务如何开展】
1. 备件与物料采购：结合船舶库存（PMS系统）和航次计划，在全球各港口安排备件转运（Spare Parts Delivery）。
2. 坞修工程（Dry Docking）：提前半年制定坞修计划（Specification），寻找船厂询价，安排进坞时间，控制预算和修船期。
3. 预防性维护：处理突发机损事故（如主机故障），联系原厂（OEM）工程师，协调修船港口和抢修时间。
4. 公约合规：应对环保新规（如压载水处理系统 BWMS 安装、低硫燃油合规、EEXI/CII 碳强度指标评估）。"""
    },
    {
        "id": "ch_snp_1",
        "title": "第四章：船舶买卖（二手船）流程概述",
        "summary": "二手船买卖通常通过经纪人（Broker）撮合。核心流程为：询盘->报盘->验船->签约（MoA）->支付定金->交接。MoA通常采用 SALEFORM 格式。",
        "content": """【业务如何开展】
1. 买卖途径：主要通过国际船舶经纪公司（如 Braemar, Clarksons）。Broker 收取成交价 1%-2% 的佣金（双方各付一半）。
2. 初步接触与报盘：买方提出需求（船型、吨位、船龄、预算）-> 卖方发船舶规范（Firm Offer）-> 买方发出意向（Indication）-> 洽谈价格。
3. 验船（Inspection）：分为初步外观检查（Walk-on inspection）和水下检验（Underwater inspection/diving）。买方还会审查船级社记录（Class records）。
4. 签署合同：达成一致后，签署 MoA。买方通常在 3 个银行工作日内支付 10% 的定金到第三方托管账户。"""
    },
    {
        "id": "ch_snp_2",
        "title": "第五章：二手船交接（Delivery）实务",
        "summary": "交接是买卖的终点。核心是准备交接协议（Protocol of Delivery and Acceptance, PDA），完成船款结算（含燃油和备件核算），并完成实体交接。",
        "content": """【业务如何开展】
1. 卖方准备：发交船通知（Notice of Readiness），确保证书有效，清理债务（无船舶优先权）。
2. 燃油与备件核算：交船时船上剩余燃油（Bunkers）、未开封的润滑油、备件等，买方需按约定价格（通常是交船地市价）折现买下。
3. 船舶交接文件：PDA 是证明双方交接完成的法律文件。同时签署卖契（Bill of Sale），卖方注销原船籍，买方登记新船籍。
4. 船员安排：卖方船员下船，买方（或新管理公司）安排的接船船员上船，通常会有几天的重叠期进行熟悉（Handover）。"""
    },
    {
        "id": "ch_snp_3",
        "title": "第六章：SALEFORM 2025 核心变化与合规",
        "summary": "2025版重点更新了第三方托管账户（Escrow）机制，将定金保护提升到新高度，并强制加入了针对 KYC 和反洗钱（AML）的合规要求。",
        "content": """【业务如何开展】
1. 托管机制升级：以前定金直接打给卖方或双方律师，现在必须使用专业的第三方托管代理（Escrow Agent）。如果卖方违约，买方可以通过托管机制快速拿回定金，避免了跨国诉讼。
2. 付款流程：提供了三种付款方案（如分阶段付款），必须在 MoA 签署时同时确定托管协议。
3. KYC与制裁条款：交易双方必须及时提供实际控制人信息和反洗钱文件，如果涉及受制裁实体或国家，交易将被合法终止。"""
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

st.sidebar.title("🚢 航运学习中心")
menu = st.sidebar.radio("导航", ["🎧 英语情景练习", "📚 知识库与书签", "📈 每周航运资讯", "📝 我的单词本"])

# ==========================================
# 模块一：英语情景练习
# ==========================================
if menu == "🎧 英语情景练习":
    st.title("🎧 每日情景练习")
    
    day_choice = st.selectbox("选择练习场景", list(DAILY_DATA.keys()))
    data = DAILY_DATA[day_choice]
    
    st.header(data["scene"])
    
    with st.expander("🔊 收听整段对话 (真人发音)", expanded=False):
        for idx, line in enumerate(data["dialogue"]):
            voice = "en-US-GuyNeural" if line["role"] in ["Agent", "Client"] else "en-US-JennyNeural"
            st.markdown(f"**{line['role']}:** {line['en']}")
            st.markdown(get_tts_audio(line['en'], voice), unsafe_allow_html=True)
    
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
                st.audio_input("录音练习", key=f"rec_{line['en']}")
        else:
            st.markdown(f"**对方 ({line['role']}):** {line['en']}")
    
    st.markdown("---")
    with st.expander("📖 查看完整中文翻译", expanded=False):
        for line in data["dialogue"]:
            st.markdown(f"**{line['role']}:** {line['zh']}")
            
    st.markdown("---")
    st.subheader(f"🔑 今日核心词汇 ({len(data['words'])}个)")
    cols = st.columns(3)
    for i, w in enumerate(data['words']):
        with cols[i % 3]:
            st.markdown(f"**{w['en']}** - {w['zh']}")
            if st.button(f"🔊 听", key=f"w_{w['en']}"):
                st.markdown(get_tts_audio(w['en']), unsafe_allow_html=True)
                
    if st.button("✅ 完成今日学习，存入单词本"):
        today_str = str(datetime.date.today())
        if today_str not in st.session_state.data["records"]:
            st.session_state.data["records"][today_str] = []
        for w in data["words"]:
            if w['en'] not in st.session_state.data["records"][today_str]:
                st.session_state.data["records"][today_str].append(w['en'])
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
    
    for chapter in KNOWLEDGE_BASE:
        with st.expander(f"📖 {chapter['title']}"):
            st.markdown(f"**💡 核心复盘：** *{chapter['summary']}*")
            st.markdown("---")
            st.markdown(chapter['content'])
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
                    st.markdown(f"{', '.join(words)}")
                else:
                    st.markdown(f"{words}")
                st.markdown("---")
        except Exception as e:
            st.error(f"数据读取异常，请刷新页面。")
