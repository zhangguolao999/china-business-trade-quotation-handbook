# 外贸五证（PI / SC / CI / PL）与原产地证（CO / Form E / RCEP）清关核对清单

> **核心结论**：海外目的港扣货、退证补税与 L/C 银行拒付，超过 80% 源自单证之间差了一个数字、编号或勾选框。装船发正本前，务必拿草稿按本清单做一次全字段交叉核对。

## 一、PI / CI / PL / BL / 原产地证 8 项一致性自查清单

| 序号 | 核对字段 | 跨单一致性铁律 | 常见致命错误 |
| :---: | :--- | :--- | :--- |
| **1** | **买卖双方抬头与地址** | CI / PL / BL / CO 收货人与发货人英文全称、地址严格一致 | 拼错 Co., Ltd. 简写或漏写税号（欧盟 EORI / 巴西 CNPJ / 墨西哥 RFC） |
| **2** | **商业发票号与日期** | 原产地证第 10 栏必须填**清关用 CI 编号与日期** | 复制粘贴时错填成早期 PI 编号导致目的港退证 |
| **3** | **HS Code 前 6 位** | CI / PL / 原产地证的前 6 位国际统一编码完全吻合 | 客户要求改品名却未核查是否改变原产地降税税率 |
| **4** | **品名与数量单位** | 件数（CTNS / PKGS）、总数量（PCS / SETS）四单严丝合缝 | 仓库临时多塞备品未同步更新箱单与发票 |
| **5** | **毛重、净重与体积** | PL 总毛重（G.W.）与总体积（CBM）必须等于提单 BL | 用 PI 阶段估算重量直接出箱单，目的港抽磅扣柜 |
| **6** | **唛头（Shipping Marks）** | 外箱实际印刷唛头、PL 唛头与提单/产地证唛头完全一致 | 混填 `N/M`（无唛头）与实际带字外箱引发查验 |
| **7** | **单价小数精度与总价** | 小商品支持 4 位小数（如 `$0.1850`），`单价 × 数量 = 行小计` 精确平账 | 2 位小数抹零引发几百美金总账不平 |
| **8** | **英文金额大写 SAY TOTAL** | 严格遵循国际信用证规范，大小写总额逐位相等 | 漏写币种全称、美分格式错误或漏写结尾 `ONLY` |

## 二、5 类高频出口原产地证选型与避雷表

| 证书类型 | 主要适用市场 | 关税减免作用 | 高频退证雷区 |
| :--- | :--- | :--- | :--- |
| **一般原产地证（CO）** | 全球通用（中东/南美/非洲多用） | 仅证原产国，基本不减关税 | 中东部分国家需另办使馆加签（报价单须注明买方承担） |
| **东盟产地证（Form E）** | 越南、泰国、印尼、马来、新加坡等东盟十国 | 多数工业品进口关税由 `5%–15%` 降至 **`0%`** | **香港公司开 CI + 大陆工厂出证时，第 13 栏漏勾 “Third Party Invoicing”** |
| **RCEP 原产地证** | 日本、韩国、澳新、东盟十国（15 国） | **出口日本**首次享协定降税，支持区域累积 | 出口东盟时需对比 Form E 与 RCEP 当期税率，择优办理 |
| **中澳 / 中韩 FTA** | 澳大利亚、韩国 | 双边零关税或阶梯减税 | 开船超期申办漏注后发（Issued Retroactively）标识 |
| **亚太贸易协定（Form B）** | 印度、斯里兰卡、孟加拉等 | 特定税目享部分关税减让 | 印度海关查验严苛，HS 前 6 位与货描须高度精准 |

## 三、英文发票金额大写（SAY TOTAL）标准规范（UCP 600 / L/C 防不符点）

1. **标准固定开头与结尾**：`SAY TOTAL` + `币种全称` + `英文大写金额` + `ONLY.`
2. **常见币种全称**：
   - USD → `US DOLLARS`（或 `U.S. DOLLARS`）
   - EUR → `EUROS`
   - GBP → `POUNDS STERLING`
   - CNY / RMB → `CHINESE YUAN`（或 `RENMINBI`）
3. **带美分（小数点后 2 位）规范写法**：
   - `USD 42,500.00` → `SAY TOTAL US DOLLARS FORTY-TWO THOUSAND FIVE HUNDRED ONLY.`
   - `USD 42,500.75` → `SAY TOTAL US DOLLARS FORTY-TWO THOUSAND FIVE HUNDRED AND CENTS SEVENTY-FIVE ONLY.`
   - 切忌写成 `POINT SEVEN FIVE` 或把 `AND` 错放进整百位混淆美分边界。

---

- 免登在线校对与生成工具：
  - [英文发票金额大写 SAY TOTAL & 财务人民币大写转换器](https://qingbaojia.cn/tools/amount-in-words)
  - [外贸商业发票 CI 标准英文模板](https://qingbaojia.cn/templates/commercial-invoice) ｜ [外贸装箱单 PL 标准英文模板](https://qingbaojia.cn/templates/packing-list)
  - 延伸攻略：[外贸 PI、CI 与 PL 防清关扣货 8 项核对清单](https://qingbaojia.cn/guides/foreign-trade-pi-ci-pl-consistency-customs-clearance-checklist) ｜ [外贸原产地证 CO / Form E / RCEP 关税减免核算指南](https://qingbaojia.cn/guides/foreign-trade-certificate-of-origin-co-form-e-rcep-tariff-quotation-guide)
