import streamlit as st
import datetime
import json
import os
import asyncio
import edge_tts
import base64
import glob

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
# 核心：单句生成工具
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
        return f"<p style='color:orange; font-size:12px;'>语音加载失败，请刷新。</p>"

# 核心：多角色混音连播工具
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
        # 同步执行异步任务
        audio_data = asyncio.run(_fetch_mixed())
        b64 = base64.b64encode(audio_data).decode()
        return f'<audio controls src="data:audio/mp3;base64,{b64}" style="height: 40px; width: 100%;"></audio>'
    except Exception as e:
        return f"<p style='color:orange; font-size:12px;'>混音合成失败，请刷新重试。</p>"


# ========== 英语学习数据 (Week 1) ==========
DAILY_DATA = {
    "Day 1": {
        "scene": "靠港前代理与船长的完整沟通 (Pre-arrival Communication)",
        "dialogue": [
            {"role": "Agent", "en": "Good morning, Captain. This is David from Ocean Star Agency. How is the voyage going?", "zh": "早上好，船长。我是海洋之星代理的David。航程顺利吗？"},
            {"role": "Captain", "en": "Good morning, David. Not bad, but we encountered some heavy weather yesterday. The vessel is a bit dirty.", "zh": "早上好，David。还不错，但我们昨天遇到了一些恶劣天气。船有点脏。"},
            {"role": "Agent", "en": "Sorry to hear that. Your vessel will berth at Terminal 3 tomorrow at 08:00. The pilot is arranged for 06:30.", "zh": "很遗憾听到这个。您的船明天早上8点靠3号泊位。引航员安排在06:30。"},
            {"role": "Captain", "en": "Understood. What is our maximum allowed draft at Terminal 3? Our current draft is 12.5 meters.", "zh": "明白。我们在3号泊位的最大允许吃水是多少？我们目前的吃水是12.5米。"},
            {"role": "Agent", "en": "The maximum draft is 13.0 meters, so you are fine. Two tugboats will assist with the berthing.", "zh": "最大吃水是13.0米，所以没问题。会有两艘拖轮协助靠泊。"},
            {"role": "Captain", "en": "Good. We also need to shift some cargo if the shore cranes are too slow. How many cranes will be provided?", "zh": "很好。如果岸桥太慢，我们还需要倒一下货。会提供几台吊机？"},
            {"role": "Agent", "en": "The terminal will provide two shore cranes. They will work 24 hours a day to ensure fast loading.", "zh": "码头会提供两台岸桥。他们会24小时作业以确保快速装货。"},
            {"role": "Captain", "en": "That's good. What about customs clearance and the manifest?", "zh": "那很好。清关和舱单呢？"},
            {"role": "Agent", "en": "We’ve submitted the manifest to customs. Clearance should be done before noon. Please prepare the crew list and ship's stores declaration.", "zh": "我们已经向海关提交了舱单。清关应该在中午前完成。请准备好船员名单和船舶物品申报单。"},
            {"role": "Captain", "en": "We have them ready. Also, I need to arrange a crew change. Two seafarers are going home, and two are joining.", "zh": "我们已经准备好了。另外，我需要安排换班。两名船员要回家，两名要上船。"},
            {"role": "Agent", "en": "No problem. I will arrange the immigration and their flights. Are the hatch covers in good condition? The port authority might check them.", "zh": "没问题。我会安排出入境和航班。舱盖状况良好吗？港务局可能会检查它们。"},
            {"role": "Captain", "en": "Yes, the hatch covers are watertight. We tested them last week. Please ensure the cargo is ready for loading when we arrive.", "zh": "是的，舱盖是水密的。我们上周测试过了。请确保我们到达时货物准备好装船。"},
            {"role": "Agent", "en": "Will do, Captain. See you tomorrow.", "zh": "会的，船长。明天见。"}
        ],
        "words": [
            {"en": "vessel", "zh": "船舶"}, {"en": "berth", "zh": "泊位"},
            {"en": "pilotage", "zh": "引航"}, {"en": "tugboat", "zh": "拖轮"},
            {"en": "customs clearance", "zh": "清关"}, {"en": "manifest", "zh": "舱单"},
            {"en": "cargo", "zh": "货物"}, {"en": "Terminal", "zh": "码头"},
            {"en": "draft", "zh": "吃水"}, {"en": "shore cranes", "zh": "岸桥/岸吊"},
            {"en": "crew change", "zh": "船员换班"}, {"en": "hatch covers", "zh": "舱盖"},
            {"en": "watertight", "zh": "水密的"}, {"en": "ship's stores", "zh": "船舶物料"},
            {"en": "immigration", "zh": "出入境/边检"}
        ]
    },
    "Day 2": {
        "scene": "二手船买卖的验船沟通 (Vessel Inspection)",
        "dialogue": [
            {"role": "Buyer", "en": "Thank you for showing us the vessel today. She looks generally well-maintained.", "zh": "感谢你今天带我们看船。她看起来保养得总体不错。"},
            {"role": "Seller", "en": "Yes, we have a strict PMS system. The last dry docking was completed in 2022 without any issues.", "zh": "是的，我们有严格的PMS系统。上一次坞修在2022年完成，没有任何问题。"},
            {"role": "Buyer", "en": "I noticed some rust in the ballast tanks. Are there any outstanding conditions of class from the classification society?", "zh": "我注意到压载舱里有一些锈迹。船级社有没有未解决的批注（Condition of Class）？"},
            {"role": "Seller", "en": "No, all class requirements are cleared. The rust is just normal wear and tear. We can provide the class records later.", "zh": "没有，所有船级社要求都已清除。锈迹只是正常磨损。稍后我们可以提供船级社记录。"},
            {"role": "Buyer", "en": "We also need to conduct an underwater inspection. Are we allowed to hire a diving team next week?", "zh": "我们还需要进行水下检验。下周允许我们雇佣潜水队吗？"},
            {"role": "Seller", "en": "Sure. But according to the MoA, you must declare your intention to do the underwater inspection at least 9 days before delivery.", "zh": "当然。但根据买卖合同，你们必须在交船前至少9天声明水下检验的意向。"},
            {"role": "Buyer", "en": "Understood. What about the spare parts and bunkers on board?", "zh": "明白。船上的备件和燃油怎么算？"},
            {"role": "Seller", "en": "All spares are included in the purchase price. For the bunkers, we will calculate the price based on the current market rate at the delivery port.", "zh": "所有备件都包含在购买价款中。至于燃油，我们将根据交船港的当前市场价格来计算。"},
            {"role": "Buyer", "en": "That sounds fair. I will send the formal inspection report to my board for approval.", "zh": "听起来很合理。我会把正式的验船报告发给董事会审批。"},
            {"role": "Seller", "en": "Great. We look forward to receiving your firm offer.", "zh": "太好了。我们期待收到你们的实盘（正式报价）。"}
        ],
        "words": [
            {"en": "PMS system", "zh": "计划维护系统"}, {"en": "dry docking", "zh": "进坞检修"},
            {"en": "ballast tanks", "zh": "压载舱"}, {"en": "outstanding conditions", "zh": "未解决的批注"},
            {"en": "classification society", "zh": "船级社"}, {"en": "wear and tear", "zh": "正常磨损"},
            {"en": "underwater inspection", "zh": "水下检验"}, {"en": "MoA", "zh": "买卖合同"},
            {"en": "spare parts", "zh": "备件"}, {"en": "bunkers", "zh": "燃油"},
            {"en": "firm offer", "zh": "实盘/正式报价"}, {"en": "intention", "zh": "意向"}
        ]
    },
    "Day 3": {
        "scene": "交船日与尾款支付的扯皮 (Closing & Payment)",
        "dialogue": [
            {"role": "Buyer", "en": "Our bank has initiated the SWIFT transfer for the balance 90%. Here is the payment advice.", "zh": "我们银行已经发起了90%尾款的电汇。这是付款通知。"},
            {"role": "Seller", "en": "Thank you. But we cannot sign the Protocol of Delivery and Acceptance (PDA) until the funds actually arrive in our account.", "zh": "谢谢。但在资金实际到达我们账户之前，我们不能签署交接协议（PDA）。"},
            {"role": "Buyer", "en": "The bank says it might take a few hours due to the time difference. Can we sign the PDA now and exchange documents?", "zh": "银行说由于时差，可能需要几个小时。我们现在能签PDA并交换文件吗？"},
            {"role": "Seller", "en": "No, our legal team insists on strict compliance. Once the PDA is signed, the risk and title transfer to you immediately.", "zh": "不行，我们的法务团队坚持严格遵守规定。一旦签署PDA，风险和所有权立即转移给你方。"},
            {"role": "Buyer", "en": "I understand. But my crew is on board, and we need to start the handover to familiarize ourselves with the engine room.", "zh": "我理解。但我的船员已经在船上了，我们需要开始交接以熟悉机舱。"},
            {"role": "Seller", "en": "Your crew can stay on board for familiarization, but the official handover only happens after the money is confirmed.", "zh": "你们船员可以留在船上熟悉情况，但正式的交接只有在资金确认后才会发生。"},
            {"role": "Buyer", "en": "Fair enough. Let's check the bunker survey report while waiting. The quantity seems slightly lower than what was in the noon report.", "zh": "很公平。趁等待的时间，我们检查一下燃油测量报告。数量似乎比正午报告里的少了一点。"},
            {"role": "Seller", "en": "The noon report is just an estimate. The independent surveyor's report is the final legal document. We must use their figures.", "zh": "正午报告只是一个估算。独立验船师的报告才是最终的法律文件。我们必须使用他们的数据。"},
            {"role": "Buyer", "en": "Agreed. The funds just arrived! Let's sign the Bill of Sale and the PDA now.", "zh": "同意。资金刚到账了！我们现在签卖契和PDA吧。"},
            {"role": "Seller", "en": "Excellent. Congratulations, Captain. The vessel is officially yours.", "zh": "太好了。恭喜你，船长。这艘船正式属于你了。"}
        ],
        "words": [
            {"en": "SWIFT transfer", "zh": "电汇"}, {"en": "balance", "zh": "尾款/余额"},
            {"en": "PDA", "zh": "交接协议"}, {"en": "funds", "zh": "资金"},
            {"en": "time difference", "zh": "时差"}, {"en": "compliance", "zh": "合规"},
            {"en": "title", "zh": "所有权"}, {"en": "handover", "zh": "交接"},
            {"en": "engine room", "zh": "机舱"}, {"en": "bunker survey", "zh": "燃油测量"},
            {"en": "independent surveyor", "zh": "独立验船师"}, {"en": "Bill of Sale", "zh": "卖契"}
        ]
    },
    "Day 4": {
        "scene": "应对 PSC 检查的现场对话 (PSC Inspection)",
        "dialogue": [
            {"role": "PSCO", "en": "Good morning, Captain. I am the Port State Control Officer. Please prepare the ship's certificates and the continuous synopsis record (CSR) for my initial inspection.", "zh": "早上好，船长。我是港口国监督官员。请准备好船舶证书和连续概要记录（CSR）供我进行初步检查。"},
            {"role": "Captain", "en": "Good morning, Officer. Here is the folder with all valid certificates. Our class is DNV, and all surveys are up to date.", "zh": "早上好，检查官。这是所有有效证书的文件夹。我们的船级社是DNV，所有检验都在有效期内。"},
            {"role": "PSCO", "en": "Thank you. I noticed the fire drill record from last month is missing the names of the crew members who participated.", "zh": "谢谢。我注意到上个月的消防演习记录缺少了参与船员的姓名。"},
            {"role": "Captain", "en": "I apologize for the oversight. We conducted the drill, but the Chief Officer forgot to attach the attendance list. I can provide the photo evidence right now.", "zh": "我为这个疏忽道歉。我们进行了演习，但大副忘记附上签到表了。我现在可以提供照片证据。"},
            {"role": "PSCO", "en": "Okay, please show me the photos. Also, I need to check the sewage treatment plant and the oil water separator. Are they in good working order?", "zh": "好的，请给我看照片。另外，我需要检查生活污水处理装置和油水分离器。它们运行正常吗？"},
            {"role": "Captain", "en": "Yes, they are running perfectly. The Chief Engineer has the maintenance records ready in the engine room.", "zh": "是的，它们运行得非常完美。轮机长在机舱里准备好了维护记录。"},
            {"role": "PSCO", "en": "During the detailed inspection, I found a minor leak in the emergency fire pump. This is a deficiency, but I will allow you to rectify it before departure.", "zh": "在详细检查中，我发现应急消防泵有轻微泄漏。这是一个缺陷，但我允许你们在开航前纠正。"},
            {"role": "Captain", "en": "Thank you, Officer. We will fix it immediately and send you the report and photos. We will not delay the vessel's departure.", "zh": "谢谢你，检查官。我们会立刻修复，并把报告和照片发给你。我们不会耽误船的开航。"},
            {"role": "PSCO", "en": "Good. Please make sure all safety equipment is strictly maintained. Have a safe voyage.", "zh": "很好。请确保所有安全设备得到严格维护。祝你们航程平安。"}
        ],
        "words": [
            {"en": "PSCO", "zh": "港口国监督官员"}, {"en": "CSR", "zh": "连续概要记录"},
            {"en": "valid certificates", "zh": "有效证书"}, {"en": "fire drill", "zh": "消防演习"},
            {"en": "oversight", "zh": "疏忽"}, {"en": "sewage treatment plant", "zh": "生活污水处理装置"},
            {"en": "oil water separator", "zh": "油水分离器"}, {"en": "Chief Engineer", "zh": "轮机长"},
            {"en": "minor leak", "zh": "轻微泄漏"}, {"en": "emergency fire pump", "zh": "应急消防泵"},
            {"en": "deficiency", "zh": "缺陷"}, {"en": "rectify", "zh": "纠正"}
        ]
    },
    "Day 5": {
        "scene": "商务谈判：滞期费与燃油结算 (Demurrage & Bunker Negotiation)",
        "dialogue": [
            {"role": "Charterer", "en": "Captain, we received your claim for demurrage of 50,000 US dollars. We believe the delay was caused by bad weather, which is an excepted period.", "zh": "船长，我们收到了你们 5 万美元的滞期费索赔。我们认为延误是由恶劣天气造成的，这属于除外时间。"},
            {"role": "Owner", "en": "The weather was bad, but the delay happened because the shipper couldn't provide the cargo on time. The port log clearly shows we were waiting for cargo, not weather.", "zh": "天气确实不好，但延误发生是因为发货人未能按时提供货物。港口日志清楚地显示我们在等货，而不是等天气。"},
            {"role": "Charterer", "en": "But the notice of readiness (NOR) was tendered while the vessel was still at the anchorage. We don't think it was valid.", "zh": "但是准备就绪通知书（NOR）是在船还在锚地时递交的。我们认为它是无效的。"},
            {"role": "Owner", "en": "The NOR is valid because the vessel was physically and legally ready to load. We had free pratique and all customs clearances.", "zh": "NOR是有效的，因为船在物理和法律上都已准备好装货。我们获得了检疫通行证和所有清关手续。"},
            {"role": "Charterer", "en": "Let's not argue over the past. We are willing to pay half of the demurrage claim as a commercial settlement. What about the bunkers left on board?", "zh": "我们不要纠结过去了。我们愿意支付一半的滞期费索赔作为商业和解。船上剩下的燃油怎么算？"},
            {"role": "Owner", "en": "We can accept a 50% settlement if you agree to buy the remaining bunkers at the price stated in our invoice, not the current market price.", "zh": "如果你们同意按我们发票上标明的价格（而不是当前市场价）购买剩余燃油，我们可以接受50%的和解。"},
            {"role": "Charterer", "en": "The market price has dropped since you bought the fuel. We can only pay the current market price at this port.", "zh": "自从你们买了油之后，市场价格已经下跌了。我们只能按这个港口的当前市场价格支付。"},
            {"role": "Owner", "en": "The contract says bunkers are to be paid at the actual purchase price plus a 5% delivery margin. Please review Clause 12 of the charter party.", "zh": "合同规定燃油应按实际采购价加5%的交货利润支付。请查看租船合同的第12条。"},
            {"role": "Charterer", "en": "Alright. I will confirm with our operations team and get back to you by the end of the day. We want to keep a good relationship for future voyages.", "zh": "好吧。我会和我们的运营团队确认，并在今天下班前回复你。我们希望为未来的航次保持良好关系。"},
            {"role": "Owner", "en": "Thank you. We appreciate your cooperation and look forward to working with you again.", "zh": "谢谢。我们感谢你的合作，并期待再次与你们合作。"}
        ],
        "words": [
            {"en": "demurrage", "zh": "滞期费"}, {"en": "excepted period", "zh": "除外时间"},
            {"en": "shipper", "zh": "发货人"}, {"en": "port log", "zh": "港口日志"},
            {"en": "notice of readiness", "zh": "准备就绪通知书"}, {"en": "anchorage", "zh": "锚地"},
            {"en": "free pratique", "zh": "检疫通行证"}, {"en": "commercial settlement", "zh": "商业和解"},
            {"en": "delivery margin", "zh": "交货利润/差价"}, {"en": "charter party", "zh": "租船合同"},
            {"en": "operations team", "zh": "运营团队"}, {"en": "cooperation", "zh": "合作"}
        ]
    }
}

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
    
    day_choice = st.selectbox("选择练习场景", list(DAILY_DATA.keys()))
    data = DAILY_DATA[day_choice]
    
    st.header(data["scene"])
    
    # 语音角色映射字典
    voice_mapping = {
        "Agent": "en-US-GuyNeural",       # 美音男
        "Captain": "en-GB-RyanNeural",    # 英音男
        "Buyer": "en-US-JennyNeural",     # 美音女
        "Seller": "en-GB-SoniaNeural",    # 英音女
        "PSCO": "en-AU-WilliamNeural",    # 澳洲男
        "Owner": "en-US-GuyNeural",       # 美音男
        "Charterer": "en-US-AriaNeural"   # 美音女
    }

    # --- 一键播放总开关（多角色混音） ---
    st.markdown("### 🔊 沉浸式听力 (多角色版)")
    st.caption("⏳ 首次点击生成约需 10-15 秒，合成后即可顺畅播放。")
    # 将数据传入混音生成函数
    st.markdown(get_mixed_dialogue_audio(data["dialogue"], voice_mapping), unsafe_allow_html=True)
    
    st.markdown("---")
    # --- 逐句精听 ---
    with st.expander("👇 展开逐句精听 (带发音和字幕)", expanded=False):
        for idx, line in enumerate(data["dialogue"]):
            voice = voice_mapping.get(line["role"], "en-US-AriaNeural")
            st.markdown(f"**{line['role']}:** {line['en']}")
            st.markdown(get_tts_audio(line['en'], voice), unsafe_allow_html=True)
    
    st.markdown("---")
    st.subheader("🎭 角色扮演训练")
    role = st.radio("选择你要扮演的角色：", ["Agent", "Captain", "Buyer", "Seller", "PSCO", "Owner", "Charterer"])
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
                st.markdown(get_tts_audio(w['en'], "en-US-AriaNeural"), unsafe_allow_html=True)
                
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
# 模块二：知识库与书签 (自动读取 Markdown 文件)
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
# 模块四：极简单词本
# ==========================================
elif menu == "📝 我的单词本":
    st.title("📝 我的单词本")
    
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
