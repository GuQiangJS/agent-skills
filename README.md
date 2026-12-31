# Agent Skills (`GuQiangJS/agent-skills`)

一套面向 AI Coding / Data Agent（Claude Code、Antigravity、Cursor、Codex 等）的**开源、跨领域、独立自包含**的技能集合（遵循开放 Agent Skills `SKILL.md` 规范）。

## 技能目录

| 技能 | 目录 | 适用场景 | 状态 |
|---|---|---|---|
| **rule-discovery** | [`skills/rule-discovery/`](skills/rule-discovery/SKILL.md) | 从业务快照、历史输入输出样例或评测失分日志中，用多方法数据挖掘、统计因果检验、双子代理对抗复核与决策表逻辑校验，发现并验证可执行的业务规则。 | ✅ 可用 |

> 每个 Skill 在 `skills/<name>/` 下完全独立自包含，不硬编码依赖其他 Skill。

---

## 快速安装

### 方式 1：Git Clone + 软链接（推荐，便于持续更新）

```bash
git clone git@github.com:GuQiangJS/agent-skills.git ~/Documents/agent-skills
ln -s ~/Documents/agent-skills/skills/rule-discovery ~/.agents/skills/rule-discovery
```

### 方式 2：使用 Agent Skills CLI

```bash
npx skills add GuQiangJS/agent-skills --skill rule-discovery
```

---

## 核心技能速览：`rule-discovery`

面向复杂历史数据的端到端规则挖掘与验证协议：

1. **三种研究模式分流**：全量快照挖掘（A）/ 成对样例对照与回放（B）/ 评测误差日志与既有规则反向审计（C）。
2. **多源接入与多维多层串接**：覆盖关系型数据库、Excel/CSV/Parquet、JSON/JSONL 日志、既有规则库与文本证据；强调多跳递归展开、自底向上 Roll-up、自顶向下 Drill-down，以及防 1:N 连接膨胀与断链显式标记。
3. **7 类 25+ 种数据挖掘与统计因果方法**：函数依赖（FD/AFD）、信息论（Theil $U$）、浅层 CART / RIPPER / Subgroup Discovery / RuleFit、Lift 零反例互斥、二分图共享边界、G-test 双层 CMI、分层贝叶斯网络 + 整组 Bootstrap、SEM 中介路径、CEM/PSM 与 DID、嵌套多水平 REML LMM、高阶张量分解、守恒律校验、Markov 偏序与缺口链、指纹碰撞与异常检测。
4. **严格防泄漏与逻辑验证**：去标识化、防事后偏差、`GroupKFold` + Out-of-Time 时间切分、BH-FDR 多重检验校正、Bootstrap 稳定性选择，以及落盘前**决策表四维逻辑校验**（一致性、吸收与冗余剪枝、完备性）。
5. **按需子代理协同**：支持**真盲发现（Blind Explorer）**、**独立对抗复核（Red-Team Verifier）**与 **A/B 对照评估（A/B Evaluator）**，并可输出标准机读契约 `candidate_rules.json`。

---

## 本地校验

```bash
python3 scripts/check_skills.py
```

校验所有 `skills/*/SKILL.md` 的 YAML frontmatter、Markdown 相对链接完整性，以及防止本机绝对路径误提交。

## License

[MIT](LICENSE)
