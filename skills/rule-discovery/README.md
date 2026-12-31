# rule-discovery：通用业务规则发现与统计检验

> 面向复杂历史数据的端到端业务规则挖掘、反向审计与防泄漏验证技能（Agent 执行入口见 [SKILL.md](SKILL.md)）。

## 解决什么痛点？

让 AI 直接从数据库、Excel、快照或日志里“总结业务规则”时，最容易出现 5 类翻车：

1. **伪重复假阳性**：把同一实体的多变体/多版本当成独立样本，导致统计检验虚高、CV 严重泄漏；
2. **标识过拟合与事后偏差**：用编码前缀或决策发生后才产生的下游状态做特征，存量 99% 准、新数据全崩；
3. **单表盲区与脏连接**：忽略跨表多层级串接（Roll-up 上卷 / Drill-down 下钻），或 1:N Join 把指标重复放大；
4. **自写自验偏差**：同一个 Agent 写特征提取正则又自己算准确率，难以发现同名异物污染或漏召回；
5. **规则过触发与逻辑冲突**：只顾着加新规则，不反向审计既有规则缺少的豁免边界，也不校验决策表是否自相矛盾。

`rule-discovery` 用一套结构化、渐进披露的协议把这 5 个坑全部机械化堵住。

---

## 核心工作流

```mermaid
flowchart TD
    A["1. 选定模式 & 多源接入<br/>A: 全量快照 / B: 样例对照 / C: 日志与规则审计"] --> B["多维多层串接与双向穿透<br/>多跳展开 · Roll-up 上卷 · Drill-down 下钻 · 防 1:N 膨胀"]
    B --> C["2. 防泄漏锁边<br/>去标识化 · 禁事后偏差 · GroupKFold + Out-of-Time · 保留缺失信号"]
    C --> D["3. 五法 + 7 类数据挖掘<br/>残差 / 对照对 / 不变量 / 盲发现 / 25+ 统计因果方法"]
    D --> E{"4. 双轨检验"}
    E -->|日常迭代/审计| E1["标准轨<br/>样本+分组双层 · BH-FDR · LOO · 稳定性选择"]
    E -->|高严谨盲测| E2["严格预注册盲测轨<br/>SHA-256 冻结 · 角色隔离"]
    E -->|按需叠加| E3["独立子代理协同<br/>真盲发现 · 对抗复核 · A/B 对照"]
    E1 & E2 & E3 --> F["5. 决策表四维逻辑校验<br/>一致性 · 吸收/冗余剪枝 · 完备性"]
    F --> G["6. 分级落盘<br/>可执行规则表 / 知识结论 / 待人工确认 + candidate_rules.json"]
```

---

## 覆盖的方法体系（7 大类 25+ 种）

| 类别 | 代表方法 |
|---|---|
| **1. 特征筛选与白盒规则学习** | 函数依赖（FD/AFD/IND）、信息论（互信息 / Theil U）、高熵残差分裂、浅层 CART、RIPPER、1/2/3 阶穷举+剪枝、Subgroup Discovery（WRAcc）、RuleFit、SHAP |
| **2. 关联、互斥与社区结构** | 多关系/多层级关联（MRDM/DFS）、Lift 零反例互斥矩阵、PMI 与 Louvain 社区发现、Spectral Biclustering、Jaccard 与层次聚类、二分图共享边界审计 |
| **3. 因果剥离与反事实检验** | G-test 双层条件独立（CMI）、分层贝叶斯网络 + 整组 Bootstrap、SEM 结构方程与中介路径、`do(X)` 反事实推演、CEM/PSM 匹配、DID 双重差分 |
| **4. 层级定量建模与公式反推** | 嵌套多水平 REML LMM + 二阶交互、幂律/缩放律回归、成分数据分析（CoDA/CLR）、NMF 与高阶张量分解（CP/Tucker）、固定倍率检测 + ANOVA $\eta^2$、跨层守恒律校验 |
| **5. 严格对照与非参数检验** | 同组控制变量成对对照（Wilcoxon + Bootstrap 95% CI）、Mann-Whitney U、Fisher 精确检验、$\chi^2$ 检验、BH-FDR 多重检验校正 |
| **6. 序列、拓扑与流程挖掘** | 有向多层依赖图（DAG）与异构图 Meta-Path、Markov 偏序与三元组缺口链、DFG 流程挖掘与一致性检查、Gini 集中度 |
| **7. 防泄漏、异常与规则审计** | `GroupKFold` + Out-of-Time + LOO、Isolation Forest / LMM 残差 / IQR / MAD 离群检测、既有规则全量反向审计、指纹碰撞审计、决策表四维逻辑校验 |

---

## 使用示例（脱敏 Prompt）

### 示例 1：从全量业务快照盲挖规则并启用对抗复核
```text
使用 /rule-discovery 技能，仅基于 ./data/orders_snapshot.parquet 和 ./data/items_tree.jsonl，
挖掘「订单配置属性 + 组成项」与「履约步骤/费率」之间的关系。
要求：禁用 SKU 编码前缀，按 template_id 分组做防泄漏校验，
并派发独立对抗复核子代理核查反例，最终输出 Markdown 报告与 candidate_rules.json。
```

### 示例 2：审计现网规则库的过触发与缺失豁免
```text
使用 /rule-discovery（模式 C），用 ./data/history_snapshot.db 反向审计 ./config/rules.json：
找出 Precision 偏低、缺少豁免边界的既有规则，并检查是否存在决策表冲突或冗余规则。
```

### 示例产出
- **结构化 Markdown 报告**：含数据盘点、候选规则表（含样本级/分组级 Precision、Recall、Lift、BH-FDR $q$ 值与 F1）、决策表校验结论、待人工确认项与可复现脚本路径。
- **机读交接文件 `candidate_rules.json`**（按需输出）：遵循 [references/output-contract.md](references/output-contract.md)，可直接对接下游规则表、MCP 服务或自动化 A/B 评测。

---

## 目录结构

| 文件 | 角色与加载时机 |
|---|---|
| [SKILL.md](SKILL.md) | 主执行协议（Agent 入口，保持精简） |
| [references/data-source-adapters.md](references/data-source-adapters.md) | 5 类常见数据源只读接入 + 多维多层串接与双向穿透 |
| [references/data-mining-methods.md](references/data-mining-methods.md) | 4 条前置纪律 + 7 类 25+ 种挖掘与因果方法选型 |
| [references/themes-and-counting.md](references/themes-and-counting.md) | 7 类通用规则维度、5 种发现法与去重计数口径 |
| [references/subagent-verification.md](references/subagent-verification.md) | 真盲发现 / 独立对抗复核 / A/B 对照评估子代理协议 |
| [references/preregistration-protocol.md](references/preregistration-protocol.md) | 高严谨度 SHA-256 预注册盲测轨协议 |
| [references/role-isolation.md](references/role-isolation.md) | 盲发现角色信息隔离与追加式检查点纪律 |
| [references/output-contract.md](references/output-contract.md) | 机读交接契约 `candidate_rules.json` Schema |

---

## 适用与不适用边界

- **适用**：表格/数据库/JSON 快照、多层嵌套结构、历史输入输出样例、线上/评测误差日志、既有规则库审计。
- **不适用**：纯非结构化创意写作、无历史数据的纯业务头脑风暴、或仅需做简单图表展示的一次性 BI 查询。
