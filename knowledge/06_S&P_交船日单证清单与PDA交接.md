# 06_S&P_交船日单证清单与PDA交接

## 第 1 节：交船日（Closing）的极限时刻

交船日，是整场买卖的大结局。这天的核心只有两件事：**文件对齐、资金过桥**。只要有一个文件没签，钱就不能打；只要钱不到账，船就不算交。

### 1.1 交船日的时间线 SOP
1. **08:00** 买方银行发出尾款电汇草稿（MT199），卖方银行确认能看到钱。
2. **09:00** 双方代表（通常通过邮件或视频会议）开始核对文件。
3. **10:00** 独立验船师（Surveyor）出具 **Bunker Survey Report（燃油测量报告）**。
4. **11:00** 买方技术团队做最后一次机舱巡视。
5. **12:00** 卖方签署 **Bill of Sale（卖契）**，买方确认无债务（Certificate of Encumbrance）。
6. **14:00** 双方签署 **Protocol of Delivery and Acceptance (PDA)**。
7. **14:01** 买方银行点击“确认付款”，90% 的尾款释放给卖方。

---

## 第 2 节：核心单证解析与法务避坑

### 2.1 Bill of Sale（卖契）
> **用途**：证明船舶所有权转移的法律凭证。
**英文原版关键条款：**
> *"The Seller hereby transfers to the Buyer the full and exclusive title to the vessel... free from all mortgages, maritime liens, encumbrances, and debts whatsoever."*
> （卖方特此将船舶的完全和排他所有权转移给买方……没有任何抵押、海事优先权、债务。）

**避坑点**：卖契上的签字人必须是公司合法授权的董事（Director）。买方必须核对卖方公司的《董事会决议（Board Resolution）》，确认签字人不是“临时工”，否则卖契可能是一张废纸。

### 2.2 Certificate of Ownership and Encumbrance（无债务证明）
**避坑点**：必须由卖方的律师或银行出具，证明这艘船没有被冻结。如果有，必须先解除（Delete），否则一旦船舶交接，这笔债就变成了买方的“资产负担”。

### 2.3 PDA（交接协议）
> **用途**：这是船舶物理交接和风险转移的法律文件。
**英文原版关键条款：**
> *"The Vessel was delivered and accepted by the Buyers at [Time] on [Date] at [Location] in accordance with the terms and conditions of the MoA."*
> （该船已按合同条款，于[时间]在[地点]交付给买方。）

**法务意义**：签字的那一刻起，这艘船的火灾风险、碰撞风险、港口费、船员工资，全部归买方。如果一小时后船在港口着火了，保险公司赔买方，而不是卖方。

---

## 第 3 节：燃油测量（Bunker Survey）与账目结算

船上的剩油，也是一笔巨款（通常价值几十万美元）。

### 3.1 测量与计算
由双方认可的独立验船师上船，测量每个油舱的液位、温度。
计算公式：**实际体积（Volume） × 密度修正系数（VCF） = 重量（Metric Tons）**。

### 3.2 价格结算与争议
按 SALEFORM 合同，买方必须按 **交船港当天的市场价** 或 **卖方采购原价** 买下这些油。
**避坑话术**：
> *"We note that the unit price of the remaining bunkers should be based on the Platts market price at the port of delivery on the delivery date. Please provide the original bunker invoices for verification."*
> （注意，剩油价格应按交船日交船港的 Platts 市场价计算。请提供原始加油发票以供核对。）

---

## 第 4 节：船舶交接后的待办事项（Post-Closing）

交接完成后，买方要立刻去跑手续，否则船寸步难行。

1. **船舶登记（Registration）**：拿着卖契和原船旗国的注销证明，去新船旗国登记。
2. **换旗（Flag Change）**：在船上降下旧国旗，升起新国旗。
3. **更改 AIS 信息**：立刻通知 ITU（国际电信联盟）更新船舶的呼号（Call Sign）和 MMSI。
4. **通知 P&I Club（保赔协会）**：保险必须从交船的瞬间开始生效，不能有空窗期。
5. **通知船级社（Class）**：确认船级证书转入买方的名下。

---

## 第 5 节：真实案例复盘（一个被漏签的 PDA 引发的灾难）

**案情**：2022年，某中国买家买下一艘 5 万吨散货船。交船当天，双方签署了所有文件。买方的船舶运营团队为了赶船期，当天下午就开船了。但买方财务因为疏忽，晚了一天将 90% 的尾款汇出。卖方当时没说什么，但船开走后，卖方以“买方迟延付款（Late Payment）”为由，拒绝承认 PDA，并在伦敦仲裁庭申请对船东的财产进行冻结，要求撤销船舶过户。

**教训**：
1. PDA 的签字必须在“资金已确认到账”的前提下进行。
2. 任何情况下，买方银行必须提前锁定尾款，确保交船日当天能实时到账。
3. 交接文件的签字必须与资金到账同步（DVP：Delivery versus Payment）。如果资金没到，卖方有权不交出船舶的产权证明。

---

## 第 6 节：本篇附录（交船文件清单与PDA英文模板）

### 附录 A：交船文件移交清单
| 文件名称 | 状态 (买方已收) | 备注 |
| :--- | :--- | :--- |
| Bill of Sale (卖契) | [ ] | 需公证 |
| Certificate of Ownership and Encumbrance | [ ] | 证明无债务 |
| Certificate of Deletion (注销证明) | [ ] | 原船旗国出具 |
| Certificate of Class (船级证书) | [ ] | 交船日有效 |
| Confirmation of Class (无批注证明) | [ ] | 确认无 Open COC |
| Continuous Synopsis Record (CSR) | [ ] | 船舶历史户口本 |
| PDA (交接协议) | [ ] | 证明物權转移 |

### 附录 B：PDA 英文原版模板
> **PROTOCOL OF DELIVERY AND ACCEPTANCE**
>
> Date: [Date]
> Vessel: MT [Vessel Name]
>
> This is to confirm that the Vessel has been delivered by the Sellers and accepted by the Buyers at [Time] on [Date] at [Location]. The Sellers confirm that the Vessel was delivered in accordance with the terms and conditions of the Memorandum of Agreement dated [MoA Date].
>
> All documents regarding the delivery have been exchanged, and the full Purchase Price has been received by the Sellers.
>
> Signed by:
> For and on behalf of the Sellers: [Name/Signature]
> For and on behalf of the Buyers: [Name/Signature]
