# Agent Skills

一套面向 AI Coding / Data Agent（Claude Code、Antigravity、Cursor、Codex 等）的**开源、跨领域、独立自包含**的技能集合，遵循开放 Agent Skills `SKILL.md` 规范。

## 技能目录

| 技能 | 简介 | 文档 | 状态 |
|---|---|---|---|
| **rule-discovery** | 从业务快照、历史输入输出样例或评测失分日志中，用多方法数据挖掘、统计因果检验、双子代理对抗复核与决策表逻辑校验，发现并验证可执行的业务规则。 | [详细说明](skills/rule-discovery/README.md) · [SKILL.md](skills/rule-discovery/SKILL.md) | ✅ 可用 |

> 每个 Skill 在 `skills/<name>/` 下独立自包含，不硬编码依赖其他 Skill；`SKILL.md` 面向 Agent 精简编排，`README.md` 面向人类阅读（不占用 Agent 常驻上下文）。

---

## 快速安装

### 方式 1：使用 Agent Skills CLI（推荐）

```bash
npx skills add GuQiangJS/agent-skills --skill rule-discovery
```

### 方式 2：Git Clone + 软链接（适合持续拉取更新）

```bash
git clone https://github.com/GuQiangJS/agent-skills.git
```

然后按你使用的 Agent 客户端，将目标技能目录软链（或复制）到对应的技能根目录：

| 客户端 / 规范 | 常见全局技能目录 | 示例命令 |
|---|---|---|
| 通用 / Antigravity | `~/.agents/skills/` | `ln -s "$(pwd)/agent-skills/skills/rule-discovery" ~/.agents/skills/rule-discovery` |
| Claude Code | `~/.claude/skills/` | `ln -s "$(pwd)/agent-skills/skills/rule-discovery" ~/.claude/skills/rule-discovery` |
| 项目级共享 | `<your-repo>/.agents/skills/` | 复制或软链至项目内技能目录 |

---

## 仓库结构与本地校验

```text
agent-skills/
├── README.md
├── LICENSE
├── scripts/check_skills.py
├── .github/workflows/check-skills.yml
└── skills/
    └── <skill-name>/
        ├── README.md      # 给人看的详细说明、流程图与示例
        ├── SKILL.md       # 给 Agent 读的精简执行协议
        └── references/    # 按需披露的细则参考
```

提交前运行本地校验（与 GitHub Actions CI 同源）：

```bash
python3 scripts/check_skills.py
```

## License

[MIT](LICENSE)
