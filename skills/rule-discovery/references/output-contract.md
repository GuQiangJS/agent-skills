# 机读交接契约（candidate_rules.json）

通用规则发现的标准化机读输出参考。本文件为被披露参考：按 `SKILL.md` 第 6 节指针，在产出需要对接下游规则表、MCP 服务或自动化 A/B 评测时载入。

## 顶层结构

交付物与 Markdown 报告同目录输出，命名为 `candidate_rules.json`（UTF-8，JSON 对象）：

```json
{
  "schema_version": "1.0",
  "meta": {
    "generated_at": "ISO-8601",
    "mode": "A | B | C",
    "data_sources": ["数据源路径或标识"],
    "group_key": "实体分组主键名",
    "sample_count": 0,
    "group_count": 0,
    "scripts": ["可复现脚本路径"]
  },
  "rules": [
    {
      "rule_id": "R-001",
      "dimension": "构成与准入 | 层级与依赖拓扑 | 属性解析与语义映射 | 状态流转与顺序 | 定量公式阈值与配比 | 互斥反例与豁免 | 分组路由与继承",
      "scope": "适用范围描述",
      "conditions": {
        "include": ["正向触发条件或关键词"],
        "exclude": ["排除词或同名异物噪声"],
        "constraints": ["数量/数值/组合约束，如 count>=2"]
      },
      "exemptions": ["豁免/已被集成动作吸收的边界条件"],
      "action": "require | forbid | compute | override | ignore",
      "target": "目标结果、动作或公式表达式",
      "evidence": {
        "sample_tp": 0,
        "sample_fp": 0,
        "sample_fn": 0,
        "precision": 1.0,
        "recall": 1.0,
        "lift": 1.0,
        "group_precision": 1.0,
        "group_q_value": 0.0,
        "gkf_f1": null,
        "oot_f1": null
      },
      "verifier_verdict": "PASS | WARN | REJECT | NOT_RUN",
      "counterexamples": ["反例样本 ID"],
      "disposition": "保留 | 收窄 | 拆分 | 合并 | 放弃 | 受阻",
      "target_tier": "executable_table | knowledge_doc | human_review"
    }
  ],
  "mutual_exclusions": [
    {
      "left": "特征或对象 A",
      "right": "互斥目标 B",
      "left_count": 0,
      "right_count": 0,
      "co_occur": 0,
      "group_q_value": 0.0
    }
  ],
  "ignored_items": [
    {
      "item": "静默/无独立动作的对象",
      "reason": "不触发独立动作的原因",
      "sample_count": 0
    }
  ],
  "needs_human_review": [
    {
      "topic": "待确认项或空白属性组合",
      "reason": "冲突、孤例或历史未观测原因",
      "sample_ids": ["关联样本 ID"]
    }
  ],
  "verification_summary": {
    "decision_table_clashes": 0,
    "pruned_redundant_rules": 0,
    "uncovered_cells": ["未观测组合描述"],
    "temporal_drift_notes": ["时间切分发现的漂移说明"]
  }
}
```

## 写入约束

1. **零臆断**：仅 `disposition = "保留"` 且 `verifier_verdict != "REJECT"`、无决策表冲突的条目可标为 `target_tier = "executable_table"`；其余按规则落入 `knowledge_doc` 或 `human_review`。
2. **字段保真**：禁止省略 `exclude`、`exemptions` 与 `counterexamples` 字段（无值时显式写空数组 `[]`），确保下游规则引擎或 MCP 编译器可直接消费。
3. **脚本校验**：生成 `candidate_rules.json` 后须用脚本校验 JSON 语法、必填字段与 `decision_table_clashes == 0`。
