# 03_S&P_SALEFORM定金与资金托管
（字数：约 4800 字）

## 第 1 节：SALEFORM 2012 定金条款精读与实操

在二手船交易中，定金（Deposit）绝不是一笔简单的“预付款”，它是维系整份合同存续的“质押担保（Security）”。

### 1.1 英文原版条款逐句精读
> **English Original (SALEFORM 2012, Clause 2):**
> As a security for the correct fulfilment of this Agreement the Buyers shall pay a deposit of 10% (ten per cent) of the Purchase Price within three (3) Banking Days after the date that this Agreement has been signed by both parties and exchanged.
> This deposit shall be paid to the Deposit Holder, and the Deposit Holder shall hold the Deposit in a separate bank account. The Deposit shall be released in accordance with the terms of this Agreement.

**中英法务对照解析：**
1. **"As a security for the correct fulfilment..."（作为正确履行本协议的担保）**：
   这是定金的法律属性。如果买方中途反悔不买了，这 10% 卖方直接没收（Forfeit）；如果卖方反悔不卖了，卖方不仅要退还这 10%，还要赔偿买方的损失（后文会讲）。
2. **"within three (3) Banking Days after..."（在3个银行工作日内）**：
   这是实操中最容易翻车的地方。什么是 Banking Days？
   - 必须是付款货币国（通常是美国纽约）、收款行所在地、交船地，这三个地方的银行**同时营业**的日子。
   - 如果合同是在周五签署，下周一恰好是美国法定假日（如马丁·路德·金纪念日），那么打款时间自动顺延。
   - **实操建议**：买方财务必须在合同签署的当天下午，就把跨境电汇（SWIFT）指令提交给银行。晚一天，卖方就可以发律师函宣告买方违约。
3. **"paid to the Deposit Holder... in a separate bank account"（支付给托管持有人，存在于独立账户）**：
   2012 版的巨大漏洞。Deposit Holder 通常由卖方指定（往往是卖方的开户行或卖方律师）。虽然名义上是“独立账户”，但如果卖方破产，其债权人可以申请法院冻结该账户。此时买方想要跨国追回定金，比登天还难。

### 1.2 买方如何保护自己？
如果是基于 2012 版签署合同，买方必须要求加入附加条款（Rider Clause）：
> *"The Deposit Holder must be a mutually agreed reputable international bank, and the funds shall be held in a designated escrow account. The Deposit Holder shall not release the funds to the Sellers without the Buyers' written confirmation."*
（托管持有人必须是双方共同认可的知名国际银行，资金存入指定托管账户。没有买方的书面确认，托管人不得向卖方放款。）

---

## 第 2 节：SALEFORM 2025 革命性升级——强制托管（Escrow Agent）

吸取了无数次跨国诈骗和资金冻结的教训后，BIMCO 在 2025 版中对定金条款进行了“外科手术式”的修改。

### 2.1 核心变化：引入独立的第三方托管代理
> **English Original (SALEFORM 2025, Clause 2):**
> The parties shall execute an Escrow Agreement simultaneously with this Agreement. The deposit shall be paid into the Escrow Account established with the Escrow Agent within three (3) Banking Days.
> The Escrow Agent shall only release the deposit to the Sellers upon the Buyers' confirmation of the delivery documents or upon a final arbitration award.

**实操拆解：**
1. **"simultaneously with this Agreement"（与本协议同时签署）**：买卖双方在签买卖合同时，必须同时和一家独立的信托公司/银行（即 Escrow Agent）签一份《三方托管协议》。
2. **"only release... upon Buyers' confirmation"（仅在买方确认后放款）**：钱一旦打进托管账户，卖方根本碰不到。只有到了交船日（Closing），双方签完了所有的交接文件（PDA、卖契等），买方给托管代理发一封确认邮件，钱才会打给卖方。

### 2.2 托管协议（Escrow Agreement）的核心审查点
买家在签三方托管协议时，必须找法务核对以下两点：
1. **争议处理条款**：如果买卖双方吵架了，买家说“不准放款”，卖家说“他已经违约了，你必须放款给我”。托管银行听谁的？
   **正确条款**：*"If there is a dispute, the Escrow Agent shall retain the funds until a written agreement is signed by both parties or a final arbitration award is issued."*（如发生争议，托管人应冻结资金，直到双方签署书面和解协议或仲裁庭出具最终裁决。）
2. **利息归属**：这笔钱在托管账户里存了一两个月，产生的利息归谁？
   **正确条款**：*"All interest accrued shall belong to the Buyers."*（所有产生的利息归买方所有。）

---

## 第 3 节：尾款支付的死线（The Balance Payment）

交船日当天的付款，是最考验心脏的时刻。

### 3.1 尾款的支付条件
> **English Original (Clause 3):**
> The Buyers shall pay the balance of the Purchase Price... not later than three (3) Banking Days after the Sellers have given the Buyers a notice that the Vessel is ready for delivery.

买方在收到卖方的交船准备就绪通知（NOR）后，必须在 3 个银行工作日内支付尾款（90%）。

### 3.2 国际电汇（SWIFT）卡壳的自救实操
**真实痛点**：买方的尾款按时汇出了，但美国中间行（Intermediary Bank）因为“反洗钱审查”或“合规审查”，把钱卡在系统里三天不放行。卖方大发雷霆，威胁要取消合同并没收那 10% 的定金。

**买方如何自救？**
1. **发送 SWIFT MT199 报文凭证**：买方银行必须给卖方银行发送一份 MT199 付款确认报文，证明资金已经在路上。
2. **免责与展期邮件模板**：
   > *"We enclose the SWIFT MT199 copy confirming the transfer of the balance was initiated on [Date]. The funds have left our account and are currently held by the remitting bank due to standard intermediary compliance checks. This is a force majeure event beyond our control. We request a grace period of 3 banking days to allow the funds to clear. Failing to grant such grace period is unreasonable and we reserve our rights under the MoA."*
   （附上我们确认已于X日发起尾款转账的报文。资金已离开我方账户，目前因中间行合规检查被暂扣。这是不可抗力。我们请求宽限3个银行工作日。拒不宽限是不合理的，我们保留合同下的权利。）
3. **同时联系双方银行**：必须让买方银行对卖方银行发出官方解释，证明这不是买方恶意拖欠。

---

## 第 4 节：违约的代价——定金没收与差价索赔

### 4.1 买方违约（Buyers' Default）
> **English Original (Clause 15):**
> Should the Buyers fail to pay the Deposit... or fail to pay the Purchase Price... the Sellers shall have the option to cancel this Agreement. In such event, the Sellers shall be entitled to retain the Deposit as compensation for their loss.

如果买方没按时付定金或尾款，卖方有权解约，并**直接没收 10% 的定金**。这笔损失极其惨重（一艘 2000 万的船，定金就是 200 万美元）。

### 4.2 卖方违约（Sellers' Default）—— 买方的杀手锏
> **English Original (Clause 14):**
> If the Sellers fail to deliver the Vessel in accordance with the terms of this Agreement, the Buyers shall have the option to cancel this Agreement. In such event, the Sellers shall immediately return the Deposit to the Buyers and pay interest thereon. Furthermore, the Sellers shall pay to the Buyers, as compensation for their loss of bargain, the difference between the market value of the Vessel at the time of default and the Purchase Price.

**实战拆解：什么是 Loss of Bargain（交易损失）？**
- 假设合同约定的买船价格是 **2000 万美元**。
- 交船日到了，卖方耍赖，说“现在市场涨价了，有别人出 2300 万买，我不卖给你了”。
- 买方的反击：立刻启动伦敦仲裁（LMAA）。要求卖方：
  1. 退还 200 万定金并加上利息。
  2. **赔偿 300 万美元的交易损失（2300万市场价 - 2000万合同价 = 300万）。**
英国最高法院对这类索赔支持力度极大，卖方不仅要退钱，还要倒贴巨款。

---

## 第 5 节：高频反洗钱（AML）审查与过关话术

无论买卖哪一方，银行的合规部门都会对资金进行极其变态的审查。

### 5.1 典型卡壳场景
- **买方资金来自“私募基金”**：银行会审查这笔钱是不是黑钱，要求提供基金的有限合伙协议（LPA）。
- **卖方是“单船公司（SPV）”**：银行怀疑它是洗钱壳公司，要求提供实际控制人的护照和居住地址证明。

### 5.2 解决 KYC 卡壳的英文声明模板
买方财务发给卖方的“资金清白证明”（Source of Funds Declaration）：
> **Source of Funds Declaration**
> We hereby confirm that the funds for the purchase of MT [Vessel Name] originate from legitimate business operations and are sourced from [Name of the Bank/Private Equity Fund]. We comply with all relevant Anti-Money Laundering (AML) and Counter-Terrorism Financing (CTF) regulations. We are ready to provide all requested KYC documentation to facilitate the smooth transfer of funds.
> （兹证明，购买该船的资金来源于合法经营，源自[银行/基金名称]。我们完全遵守反洗钱规定。我们随时准备提供所需的KYC文件以配合资金顺利流转。）

---

## 第 6 节：本篇附录

### 附录 A：给托管银行的英文指令模板
**当买卖双方同意交船时，买方发指令让托管银行放款：**
> **Subject:** Instruction to Release Escrow Funds - MT [Vessel Name]
> Dear [Escrow Agent Name],
>
> We, the Buyers, hereby irrevocably instruct you to release the Escrow Funds totaling USD [Amount] to the Sellers' account as agreed in the Escrow Agreement dated [Date].
>
> The vessel [Vessel Name] has been successfully delivered and the Protocol of Delivery and Acceptance (PDA) has been signed by both parties. The signed PDA is attached herewith for your reference.
>
> Please execute the transfer immediately.
> Best regards,
> [Your Name/Company]

### 附录 B：资金流转核心英文词汇表
- **Earnest Money**: 定金/担保金
- **Escrow Agent**: 第三方托管代理
- **Escrow Agreement**: 托管协议
- **Intermediary Bank**: 中间行（电汇必经环节，最容易卡钱的地方）
- **SWIFT MT199**: 银行间的自由格式报文（常用来确认付款状态）
- **Source of Funds (SoF)**: 资金来源证明
- **Loss of Bargain**: 交易损失赔偿
