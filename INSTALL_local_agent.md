# 安装到本地 Agent

本 skill 是 Markdown 方法论加一个纯 Python 标准库脚本，不依赖任何专有工具。本地只需要 Python 3，不用 pip 安装任何包。

## 方式一：支持 Agent Skills 的工具

把整个 `software_architecture/` 文件夹放进本地 Agent 的 skills 目录，新开会话即可识别。`SKILL.md` 已带标准 name 和 description frontmatter。

- Claude Code：`~/.claude/skills/software_architecture/`
- Codex：`~/.codex/skills/software_architecture/`
- 其他工具：放进其文档说明的 skills 目录。

## 方式二：不支持 skill 的 Agent

把 `SKILL.md` 全文粘贴为系统提示或项目规则文件，如 `AGENTS.md` 或 `CLAUDE.md`，并把 `references/` 放在项目内供其按需读取。

## 两种用法

- 让它按架构原理干活：直接给功能需求。它应先写约束与估算，再给备选方案和推荐，重要决定写 ADR，最后小步实现。
- 让它教人：说「用 software_architecture skill 教我软件架构，从第一章开始」。它应先摸底，再按 18 章大纲一章一章讲并布置作业。

## 验证安装

在 skill 目录运行：

```bash
python3 tests/test_estimate.py
python3 scripts/estimate.py --dau 10000 --actions-per-user 20
```

第一条应输出 ok，第二条应输出 JSON 估算结果。
