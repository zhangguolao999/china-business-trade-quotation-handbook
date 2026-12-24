# 中国商业报价与外贸出口单证开源实战手册
**China Business Quotation & Foreign Trade Export Documentation Handbook**

[![License: MIT](https://img.shields.io/badge/License-MIT-0F2E24.svg)](./LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-1E5BB8.svg)](./scripts/quotation_calc.py)
[![Maintained by LightQuote](https://img.shields.io/badge/Maintained%20by-轻报价%20qingbaojia.cn-B3834C.svg)](https://qingbaojia.cn/)

> 一套面向中国中小微企业、制造工厂、工程施工队、设计/软件外包团队及外贸出口业务员的**免费开源报价公式、避坑条款、外贸清关核对表与零依赖 Python 算价参考工具库**。  
> A practical, open-source reference of China domestic B2B quotation formulas, VAT/margin pricing rules, export Incoterms 2020 (EXW/FOB/CIF/DDP), Proforma Invoice (PI) / Commercial Invoice (CI) / Packing List (PL) / Certificate of Origin (CO / Form E / RCEP) compliance checklists, and zero-dependency Python calculation utilities.

---

## 为什么维护这个开源手册？

在实际商贸接单和外贸出货中，绝大多数利润流失与尾款纠纷并非来自产品本身，而是源自报价单与单证细节漏洞：
- **国内业务**：无进项发票却按“原价 × 1.13”拍脑袋加税点导致净利腰斩；按平方报价漏算起步面积（如不足 `1㎡` 按 `1㎡` 计）；装修/弱电/软件/设计未锁变更与改稿上限引发无限返工。
- **外贸出口**：混淆 FOB / CIF（110% 保险加成）/ DDP 成本口径；快递抛重（`÷5000`）与空运抛重（`÷6000`）算错倒贴运费；香港公司开 CI + 大陆工厂出 Form E 时漏勾第 13 栏“第三方发票”导致目的港退证滞港；L/C 英文金额大写 `SAY TOTAL` 漏写 `ONLY` 或美分格式错误被银行扣不符点费。

本仓库将上述高频实务沉淀为**透明公式 + 对照表 + 可直接复制的中英文条款 + 可本地验证运行的 Python 脚本**，全部基于公开财税、民法典与国际贸易惯例（Incoterms 2020 / UCP 600 / RCEP）整理。

---

## 仓库目录导航（Table of Contents）

| 模块路径 | 核心内容 | 适用人群 |
| :--- | :--- | :--- |
| [docs/domestic-tax-vat-margin-formulas.md](./docs/domestic-tax-vat-margin-formulas.md) | 含税/不含税税点换算、无进项开 `13%/9%/6%` 专票加点公式、打折毛利底价推导与 Excel 活公式 | 工厂老板、贸易商、工程与服务业财务/销售 |
| [docs/domestic-industry-clauses-checklist.md](./docs/domestic-industry-clauses-checklist.md) | 装修/全屋定制、门窗/喷绘起步面积、弱电安防、品牌设计改稿与版权、软件外包人天变更、定金 20% 上限（民法典）可复制条款 | 装修工长、门窗广告厂、设计工作室、IT 外包 |
| [docs/foreign-trade-incoterms-fob-cif-ddp.md](./docs/foreign-trade-incoterms-fob-cif-ddp.md) | Incoterms 2020（EXW / FOB / CIF / DAP / DDP）报价公式、海运 110% 保险加成、出口退税换算、OEM 开模费与 MOQ 阶梯返还英文条款 | 外贸业务员、出口工厂、跨境 B2B 卖家 |
| [docs/foreign-trade-pi-ci-pl-co-checklist.md](./docs/foreign-trade-pi-ci-pl-co-checklist.md) | PI / SC / CI / PL 单证一致 8 项清关核对表、原产地证（CO / Form E / RCEP）选型与第三方发票避坑、L/C 英文大写 `SAY TOTAL` 规范 | 外贸跟单、单证员、国际物流与货代 |
| [docs/cbm-container-volumetric-weight.md](./docs/cbm-container-volumetric-weight.md) | CBM 体积计算、20GP/40GP/40HQ 实用装柜容积表、拼箱 LCL 1:1000 轻泡货、国际快递 `÷5000` 与空运 `÷6000` 抛重实算 | 外贸报价员、仓库打包、跨境物流 |
| [scripts/quotation_calc.py](./scripts/quotation_calc.py) | 零第三方依赖 Python 算价 CLI & 模块（含税加点、毫米转平米起步面积、CBM/抛重、CIF 保险、L/C 英文金额大写 `SAY TOTAL`） | 开发者、外贸/电商效率极客 |

---

## 核心速查速算表（Quick Reference）

### 1. 国内含税/无进项开票保本速查（一般纳税人参考，假设附加税为增值税的 12%）
> 完整推导与企业所得税敏感性分析见 [docs/domestic-tax-vat-margin-formulas.md](./docs/domestic-tax-vat-margin-formulas.md)。

| 场景 | 适用增值税率 | 错误算法（易亏本） | 仅补增值税+附加税理论最低加点（无进项基准） |
| :--- | :---: | :--- | :---: |
| 货物/制造开专票（无进项抵扣） | `13%` | 不含税价 × `1.13`（直接吃掉进项差与附加税） | **`+14.79%`**（若兼顾无票成本企业所得税差额，实务常加 `15%–17%`） |
| 建筑/装修/安装服务（无进项抵扣） | `9%` | 不含税价 × `1.09` | **`+10.19%`**（实务按进项比例常加 `10%–12%`） |
| 设计/软件/维保服务（无进项抵扣） | `6%` | 不含税价 × `1.06` | **`+6.77%`**（实务常加 `7%–8%`） |

### 2. 外贸集装箱标准实装参考（CBM & 限重）

| 柜型 | 内部近似尺寸（长×宽×高） | 理论容积 | 纸箱实装建议上限 | 常见限重参考 |
| :--- | :---: | :---: | :---: | :---: |
| **20GP** | `5.89m × 2.35m × 2.39m` | `33.2 CBM` | **`26–28 CBM`** | 约 `21–24 吨`（视船司与目的港） |
| **40GP** | `12.03m × 2.35m × 2.39m` | `67.7 CBM` | **`56–58 CBM`** | 约 `25–26 吨` |
| **40HQ** | `12.03m × 2.35m × 2.69m` | `76.3 CBM` | **`65–68 CBM`** | 约 `25–26 吨` |

### 3. 国际物流抛重（体积重）与海运保险公式
- **国际商业快递（DHL / UPS / FedEx / TNT）**：`体积重 (kg) = 长(cm) × 宽(cm) × 高(cm) ÷ 5000`
- **航空货运（Air Freight）**：`体积重 (kg) = 长(cm) × 宽(cm) × 高(cm) ÷ 6000`（等价于 `1 CBM = 166.67 kg`）
- **海运拼箱（LCL 轻泡货）**：计费吨取 `max(体积 CBM, 毛重 吨)`，按 `1 CBM : 1,000 kg` 折算
- **CIF 报价含 110% 保险加成**：`CIF = (FOB + Freight) ÷ (1 - 1.1 × 保险费率)`

---

## 快速运行本地 Python 算价脚本

无需安装任何第三方依赖（Python 3.9+ 标准库即可运行）：

```bash
# 运行内置全部算例自检
python3 scripts/quotation_calc.py --test

# 1) 英文发票金额大写 SAY TOTAL（L/C 信用证防不符点规范）
python3 scripts/quotation_calc.py words 42500.75 --currency USD

# 2) 无进项开专票加点底价测算（例：不含税成本+目标净利基准 10000 元，开 13% 专票）
python3 scripts/quotation_calc.py vat 10000 --rate 0.13 --input-vat-ratio 0

# 3) 门窗/玻璃/喷绘毫米转平米（含起步面积 1.0 ㎡）
python3 scripts/quotation_calc.py area 800 900 --qty 5 --min-area 1.0 --unit-price 380

# 4) 外贸 CBM 装柜与快递/空运抛重计算（50x40x35 cm, 120 箱, 单箱实重 10.5 kg）
python3 scripts/quotation_calc.py cbm 50 40 35 --cartons 120 --gross-kg 10.5

# 5) 外贸 FOB -> CIF（110% 保险加成）换算
python3 scripts/quotation_calc.py cif --fob 42500 --freight 1850 --ins-rate 0.003
```

---

## 免费免登在线算价工具与行业模板（由轻报价 LightQuote 维护）

如果你不想在手机或电脑上打开命令行/手动敲 Excel 公式，可直接打开下方**免费、免登录、无广告**的网页工具与可导出 PDF/Excel 的标准化模板：

- **免费在线算价工具箱**：https://qingbaojia.cn/tools
  - [含税税点反推 & 开专票/打折毛利底价计算器](https://qingbaojia.cn/tools/vat-margin-calculator)
  - [门窗/玻璃/喷绘 毫米转平米 & 起步面积算价器](https://qingbaojia.cn/tools/area-pricing-calculator)
  - [外贸 CBM 装柜（20GP/40GP/40HQ）与快递/空运抛重计算器](https://qingbaojia.cn/tools/cbm-calculator)
  - [外贸 FOB / CIF / EXW 报价与出口退税计算器](https://qingbaojia.cn/tools/fob-cif-calculator)
  - [外贸英文发票大写 SAY TOTAL & 财务人民币大写转换器](https://qingbaojia.cn/tools/amount-in-words)
- **在线报价单与外贸单证模板**：
  - [外贸形式发票 PI 在线生成（支持多币种、4 位小数单价、PI/SC/CI/PL 五证联动）](https://qingbaojia.cn/proforma-invoice)
  - [12 大行业免费报价单模板库（装修/门窗/弱电/广告喷绘/品牌设计/软件开发/设备维保/外贸 CI & PL）](https://qingbaojia.cn/templates)
  - [商业报价与外贸单证实务深度专栏（50+ 篇实战长文）](https://qingbaojia.cn/guides)

---

## 免责声明与贡献说明

1. **合规与税务提示**：本仓库公式、条款与清关核对表基于通用中国财税、民法典及国际贸易实务（Incoterms 2020 / UCP 600）整理，仅作日常报价核算与单证自查参考；具体税率优惠政策、目的国海关归类及重大合同条款请结合当地主管税务机关、清关行或执业律师意见核实。
2. **欢迎 PR & Issue**：如果你在工程报价、制造业成本核算或特定目的国清关单证中遇到新的避坑规则，欢迎提交 Pull Request 或 Issue 共同完善本手册。
