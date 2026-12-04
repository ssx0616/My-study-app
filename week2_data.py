WEEK_DATA = {
    "Week 2 - Day 1": {
        "scene": "航次估算争议 (Voyage Estimation Dispute)",
        "dialogue": [
            {"role": "Charterer", "en": "We need to fix the freight rate for the iron ore shipment from Brazil to China. We offer 25 dollars per ton.", "zh": "我们需要确定从巴西到中国的铁矿石运费。我们出价每吨25美元。"},
            {"role": "Owner", "en": "25 dollars is too low. The fuel price has increased significantly, and the Panama Canal transit is very expensive now.", "zh": "25美元太低了。燃油价格大幅上涨，而且现在巴拿马运河的过境费非常昂贵。"},
            {"role": "Charterer", "en": "I understand, but the market index shows a downward trend. We are your regular customer, so please give us a competitive rate.", "zh": "我理解，但市场指数呈下降趋势。我们是你们的老客户了，请给我们一个有竞争力的价格。"},
            {"role": "Owner", "en": "We can do 28 dollars per ton. This is our best offer based on the current bunker price in Singapore.", "zh": "我们可以做到每吨28美元。这是基于新加坡当前燃油价格的最佳报价。"},
            {"role": "Charterer", "en": "Let's meet in the middle. 26.5 dollars, and we will guarantee the full cargo of 170,000 tons without any deadfreight.", "zh": "我们各退一步。26.5美元，并且我们保证满载17万吨，不产生任何亏舱费。"},
            {"role": "Owner", "en": "26.5 is still very tight. How about 27? We also need to consider the demurrage risk at the loading port.", "zh": "26.5美元还是太紧张了。27美元怎么样？我们还需要考虑装货港的滞期费风险。"},
            {"role": "Charterer", "en": "Okay, 27 dollars it is. But the laytime must be strictly 48 hours, and the demurrage rate will be 20,000 dollars per day.", "zh": "好吧，就27美元。但装卸时间必须严格限定在48小时内，滞期费率为每天2万美元。"},
            {"role": "Owner", "en": "Agreed. We will issue the charter party draft by this afternoon. Please review and confirm.", "zh": "同意。我们会在今天下午出具租船合同草稿。请审阅并确认。"}
        ],
        "words": [
            {"en": "freight rate", "zh": "运费率"}, {"en": "iron ore", "zh": "铁矿石"},
            {"en": "transit", "zh": "过境/通行"}, {"en": "market index", "zh": "市场指数"},
            {"en": "downward trend", "zh": "下降趋势"}, {"en": "regular customer", "zh": "老客户/常客"},
            {"en": "deadfreight", "zh": "亏舱费"}, {"en": "charter party draft", "zh": "租船合同草稿"}
        ]
    },
    "Week 2 - Day 2": {
        "scene": "装卸货争议与抗议信 (Cargo Dispute & Letter of Protest)",
        "dialogue": [
            {"role": "Chief Officer", "en": "Captain, the shore crane operator just dropped a heavy steel coil onto the deck. The deck plating is dented.", "zh": "船长，岸桥操作员刚才把一个重型钢卷砸到了甲板上。甲板板面凹陷了。"},
            {"role": "Captain", "en": "Is anyone injured? Did you take photos of the damage?", "zh": "有人受伤吗？你拍了损坏的照片吗？"},
            {"role": "Chief Officer", "en": "No one is hurt, but the damage is serious. We need to issue a Letter of Protest to the stevedores immediately.", "zh": "没人受伤，但损坏很严重。我们需要立刻向装卸工签发抗议信。"},
            {"role": "Captain", "en": "Agreed. Call the port agent and the local surveyor. We need an independent report to protect our insurance claim.", "zh": "同意。叫港口代理和当地验船师。我们需要一份独立报告来保护我们的保险索赔。"},
            {"role": "Stevedore", "en": "Captain, it was an accident. The crane had a sudden hydraulic failure. Our company will take responsibility.", "zh": "船长，这是个意外。吊机突然发生液压故障。我们公司会承担责任。"},
            {"role": "Captain", "en": "I understand, but I must issue this Letter of Protest. The owner will need it to claim repair costs against the charterer.", "zh": "我理解，但我必须签发这封抗议信。船东需要它来向租家索赔修理费用。"},
            {"role": "Stevedore", "en": "Please write in the LOP that the damage was caused by a sudden mechanical failure, not human error.", "zh": "请在抗议信中写明，损坏是由突发的机械故障引起的，而非人为失误。"},
            {"role": "Captain", "en": "I will record the facts as they happened. Please ensure the surveyor arrives within two hours so we can start the repair.", "zh": "我会如实记录事实。请确保验船师在2小时内到达，以便我们开始修理。"}
        ],
        "words": [
            {"en": "shore crane", "zh": "岸桥"}, {"en": "steel coil", "zh": "钢卷"},
            {"en": "deck plating", "zh": "甲板板面"}, {"en": "Letter of Protest", "zh": "抗议信"},
            {"en": "stevedore", "zh": "装卸工/码头工人"}, {"en": "independent report", "zh": "独立报告"},
            {"en": "hydraulic failure", "zh": "液压故障"}, {"en": "mechanical failure", "zh": "机械故障"}
        ]
    },
    "Week 2 - Day 3": {
        "scene": "机务备件清关延误 (Spare Parts Customs Delay)",
        "dialogue": [
            {"role": "Master", "en": "Tech Manager, the main engine fuel pump spare parts are stuck in customs at the port. We cannot repair the engine without them.", "zh": "机务主管，主机燃油泵的备件卡在港口的清关处了。没有这些备件，我们无法修理引擎。"},
            {"role": "Tech Manager", "en": "Why is it delayed? Did the supplier provide the correct HS Code and original invoice?", "zh": "为什么会延误？供应商提供了正确的海关编码和原始发票吗？"},
            {"role": "Master", "en": "The agent says the customs suspect the goods are new and want to charge a huge import duty, but we declared them as ship's stores.", "zh": "代理说海关怀疑这批货是全新的，想收取高额的进口关税，但我们申报的是船舶物料。"},
            {"role": "Tech Manager", "en": "This is a common issue. Do not accept the customs valuation. I will contact our local agent and the P&I Club correspondent immediately.", "zh": "这是常见问题。不要接受海关的估价。我会立刻联系我们的当地代理和保赔协会的通代。"},
            {"role": "Master", "en": "We are losing time. The vessel is scheduled to sail tomorrow. If the parts are not installed, we must cancel the voyage.", "zh": "我们在损失时间。船计划明天开航。如果备件装不上，我们必须取消航次。"},
            {"role": "Tech Manager", "en": "I will apply for an urgent release. Tell the agent to pay the deposit under protest and get a receipt. We will claim it back later.", "zh": "我会申请紧急放行。告诉代理在抗议下支付押金并拿到收据。我们稍后会把这笔钱要回来。"},
            {"role": "Master", "en": "Understood. Please send the authorization letter as soon as possible. The engineers are ready to work overnight.", "zh": "明白。请尽快发来授权信。轮机员们已经准备好熬夜干活了。"}
        ],
        "words": [
            {"en": "fuel pump", "zh": "燃油泵"}, {"en": "stuck in customs", "zh": "卡在海关"},
            {"en": "HS Code", "zh": "海关编码"}, {"en": "original invoice", "zh": "原始发票"},
            {"en": "import duty", "zh": "进口关税"}, {"en": "ship's stores", "zh": "船舶物料"},
            {"en": "customs valuation", "zh": "海关估价"}, {"en": "urgent release", "zh": "紧急放行"}
        ]
    },
    "Week 2 - Day 4": {
        "scene": "防损检查与油污事件 (Loss Prevention & Oil Spill)",
        "dialogue": [
            {"role": "P&I Surveyor", "en": "Captain, during my inspection, I noticed an oil sheen around the vessel's stern. It seems to be coming from the bilge discharge.", "zh": "船长，在我的检查中，我注意到船尾周围有油膜。似乎是从舱底水排放处来的。"},
            {"role": "Captain", "en": "That's impossible. We strictly follow the MARPOL regulations. The Oil Water Separator is working perfectly, and we have the records.", "zh": "那不可能。我们严格遵守防污染公约。油水分离器工作正常，我们有记录。"},
            {"role": "P&I Surveyor", "en": "I see the records, but the sheen is visible. The port authority has already been notified. They will board the ship in one hour.", "zh": "我看到了记录，但油膜是肉眼可见的。港务局已经接到通知了。他们一小时后登船。"},
            {"role": "Captain", "en": "We must find the source immediately. Maybe there is a leak in the deck machinery or the mooring winch hydraulic pipe.", "zh": "我们必须立刻找到泄漏源。可能是甲板机械或系泊绞车液压管漏油。"},
            {"role": "Chief Engineer", "en": "Captain, I found it. The hydraulic pipe for the aft mooring winch is slightly cracked. The oil dripped directly into the sea.", "zh": "船长，我找到了。尾部系泊绞车的液压管有轻微裂缝。油直接滴进海里了。"},
            {"role": "Captain", "en": "Shut down the winch and put a bucket under the leak! Deploy the oil absorbent pads immediately. We must clean it up before the authority arrives.", "zh": "关掉绞车，在漏油处放个桶！立刻部署吸油毡。我们必须在当局到达前清理干净。"},
            {"role": "P&I Surveyor", "en": "I will document everything for the P&I Club. You must report this to the port state control and the flag state immediately. Hiding it will cause bigger trouble.", "zh": "我会为保赔协会记录一切。你们必须立刻向港口国监督和船旗国报告。隐瞒会带来更大的麻烦。"}
        ],
        "words": [
            {"en": "oil sheen", "zh": "油膜/水面浮油"}, {"en": "bilge discharge", "zh": "舱底水排放"},
            {"en": "Oil Water Separator", "zh": "油水分离器"}, {"en": "mooring winch", "zh": "系泊绞车"},
            {"en": "hydraulic pipe", "zh": "液压管"}, {"en": "absorbent pads", "zh": "吸油毡"},
            {"en": "P&I Club", "zh": "保赔协会"}, {"en": "flag state", "zh": "船旗国"}
        ]
    },
    "Week 2 - Day 5": {
        "scene": "交船检验与缺陷报告 (Pre-delivery Inspection & Defect List)",
        "dialogue": [
            {"role": "Buyer", "en": "We have completed the pre-delivery inspection. We found several deficiencies in the engine room and the accommodation area.", "zh": "我们完成了交船前检验。我们在机舱和生活区发现了几处缺陷。"},
            {"role": "Seller", "en": "We are surprised. The vessel was in good condition when you inspected her last month. What are the deficiencies?", "zh": "我们很惊讶。你们上个月验船时，船的状况还很好。是什么缺陷？"},
            {"role": "Buyer", "en": "The emergency generator failed to start, and several fire dampers are seized. These are critical items under SOLAS.", "zh": "应急发电机无法启动，而且几个防火风闸卡死了。这些是国际海上人命安全公约下的关键项目。"},
            {"role": "Seller", "en": "The vessel is being sold on an 'as is, where is' basis. We don't have the obligation to repair normal wear and tear.", "zh": "这艘船是以“现状、原地”的方式出售的。我们没有义务修理正常磨损。"},
            {"role": "Buyer", "en": "This is not normal wear and tear. These are outstanding conditions that affect the class certificate. You must clear them before delivery.", "zh": "这不是正常磨损。这些是影响船级证书的未解决批注。你们必须在交船前清除它们。"},
            {"role": "Seller", "en": "Our class surveyor is coming tomorrow. If he confirms these are not class conditions, we will not repair them.", "zh": "我们的船级社验船师明天会来。如果他确认这些不是船级批注，我们就不会修。"},
            {"role": "Buyer", "en": "If the class surveyor does not clear the fire dampers, we have the right to reject the delivery and claim the deposit back.", "zh": "如果船级社验船师不清除防火风闸的问题，我们有权拒绝接船并要求退还定金。"},
            {"role": "Seller", "en": "Let's wait for the surveyor's report. If they are class conditions, we will fix them immediately. We want to close this deal smoothly.", "zh": "我们等验船师的报告吧。如果确实是船级批注，我们会立刻修复。我们希望能顺利完成这笔交易。"}
        ],
        "words": [
            {"en": "pre-delivery inspection", "zh": "交船前检验"}, {"en": "deficiencies", "zh": "缺陷"},
            {"en": "accommodation area", "zh": "生活区"}, {"en": "emergency generator", "zh": "应急发电机"},
            {"en": "fire dampers", "zh": "防火风闸"}, {"en": "as is, where is", "zh": "现状、原地"},
            {"en": "class certificate", "zh": "船级证书"}, {"en": "reject the delivery", "zh": "拒绝接船"}
        ]
    }
}
