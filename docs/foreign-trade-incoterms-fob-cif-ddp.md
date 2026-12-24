# 外贸 Incoterms 2020 报价公式、出口退税与 OEM 开模条款手册

> **核心结论**：外贸报价切忌拿国内含税成本直接除以汇率就报 FOB 或 CIF；必须把**国内港杂拖车、出口退税冲减、海运费、110% 保险加成、银行收汇手续费与汇率波动缓冲**逐项落入公式，并在 PI 里锁定报价有效期与开模返还规则。

## 一、Incoterms 2020 五大高频贸易术语报价公式

| 术语 | 中文简称 | 风险转移节点 | 标准报价核算公式 | 实务高频避坑点 |
| :--- | :--- | :--- | :--- | :--- |
| **EXW** | 工厂交货 | 卖方工厂交货给买方承运人 | `EXW = 出厂成本 × (1 + 毛利率)` | 出口报关若由买方指定货代买单，卖方将**无法享受出口退税** |
| **FOB** | 装运港船上交货 | 装运港货物越过船舷/装上船 | `FOB = (采购含税成本 - 出口退税 + 国内港杂拖车报关费 + 利润) ÷ 锁汇汇率` | 务必写明具体装运港（如 `FOB SHENZHEN`），注意控制目的港客户指定货代的高额 FOB 港杂费 |
| **CFR** | 成本加运费 | 装运港装上船（卖方付至目的港海运费） | `CFR = FOB + 国际海运费 (Freight)` | 海运旺季附加费（PSS/GRI）波动大，报价必须写死海运费有效期（如 7–15 天） |
| **CIF** | 成本加保险费加运费 | 装运港装上船（卖方代办保险并付运费） | `CIF = (FOB + Freight) ÷ (1 - 1.1 × 保险费率)` | **保险默认按 CIF 价值的 `110%` 投保**，分母必须含 `1.1 × r`，漏除会少算保费 |
| **DAP / DDP** | 目的地交货 / 完税后交货 | 目的港指定地点交货 | `DDP = CIF + 目的港清关费 + 进口关税 + 目的港 VAT + 尾程派送 + 查验缓冲` | **DDP 风险极高**：必须在报价单锁定 HS 税率假设，并注明不含目的港海关额外查验滞港费 |

### 出口退税精准换算公式（一般纳税人工厂/外贸公司）
设工厂开具的增值税专用发票含税采购价为 $P_{\text{含税}}$（发票税率通常为 `13%`），对应 HS Code 出口退税率为 $r_{\text{退}}$（如 `13%`、`9%`、`0%`）：

$$\text{退税额} = \frac{P_{\text{含税}}}{1 + 13\%} \times r_{\text{退}}$$

$$\text{净采购成本} = P_{\text{含税}} - \text{退税额}$$

> **示例**：采购含税价 `¥113.00`，若该产品退税率为 `13%`，退税额为 `¥13.00`，净采购成本降至 `¥100.00`；若退税率仅为 `9%`，退税额为 `¥9.00`，仍有 `¥4.00` 不可退税差额必须留在成本里！

## 二、外贸 OEM 定制开模费（Tooling Fee）与 MOQ 返还黄金结构

对于定制注塑/压铸/冲压 OEM 订单，最稳妥的报价方式是 **“开模费单列收款 + 累计下单达量返还（Credit Note）”**，而非盲目摊进首批单价（导致单价虚高丢单）或“免费开模”（试单失败工厂倒亏）：

```text
TOOLING / MOLD & MOQ REBATE TERMS:
1. Tooling Cost & Payment: Custom mold fee USD [AMOUNT] (50% upon 3D drawing freeze to start tooling, 50% upon T1 sample approval prior to mass production).
2. Tooling Rebate (Credit): The tooling fee shall be 100% credited against future purchase orders once Buyer's cumulative paid order quantity reaches [TARGET QTY] pcs within 12 months from T1 approval.
3. Ownership & Exclusive Use: Upon full tooling payment, the mold is dedicated exclusively to Buyer's orders and Seller shall not produce or sell the same custom design to any third party. Routine maintenance is provided free of charge up to its rated lifespan of [SHOTS] shots.
4. Dormancy & Modification: Redesign after 3D drawing sign-off will be quoted separately. If no repeat order is placed for 24 consecutive months, Seller reserves the right to charge storage fees or dispose of the mold after 30 days' written notice.
```

## 三、汇率锁定与报价有效期英文条款（防汇率波动亏利）

```text
QUOTATION VALIDITY & FX ADJUSTMENT CLAUSE:
1. Validity: This quotation is valid for 15 calendar days from the issue date based on current raw material costs and USD/CNY exchange rate of [RATE].
2. FX Fluctuation: Should the USD/CNY exchange rate fluctuate by more than ±2.5% prior to receipt of deposit, Seller reserves the right to adjust unit prices accordingly.
3. Payment Terms: 30% T/T deposit upon PI confirmation to initiate production; 70% T/T balance payable against copy of B/L (or prior to shipment). All intermediary bank charges shall be borne by Buyer (OUR).
```

---

- 免登在线核算工具：[外贸 FOB / CIF / EXW 报价与出口退税计算器](https://qingbaojia.cn/tools/fob-cif-calculator)
- 延伸实战指南：
  - [外贸形式发票 PI 在线生成（多币种、4 位小数单价与英文模板）](https://qingbaojia.cn/proforma-invoice)
  - [外贸 OEM 定制开模费怎么报价？模具归属权、MOQ 返还阶梯与 PI 英文条款](https://qingbaojia.cn/guides/foreign-trade-oem-tooling-molding-fee-moq-quotation-clause-guide)
  - [外贸 FOB/CIF/EXW 报价公式与实算案例](https://qingbaojia.cn/guides/foreign-trade-fob-cif-exw-quotation-formula-guide)
