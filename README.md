# GitHub Repo Conventions

一个用于编写、整理和审查 GitHub 仓库文档的 Agent Skill。它根据仓库的用途和协作方式，帮你决定应保留哪些文件、每份文件该写什么，并提供模板和本地审计脚本。

## 快速开始

将本仓库完整检出到 `~/.agents/skills/github-repo-conventions/`，确保 `SKILL.md` 就在该目录下。然后在 Codex 中打开要整理的项目，可以直接输入下面这条请求。其他支持 Agent Skills 的工具可按各自的安装方式加载此目录。 [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)

```text
$github-repo-conventions 检查这个仓库。按个人开源工具的需求整理 README 和 AGENTS.md，核对文档里的安装和测试命令，并列出需要我确认的信息。
```

## 能做什么

| 任务 | 技能提供的帮助 |
| --- | --- |
| 整理仓库入口 | 根据项目类型选择所需文件，编写清楚介绍项目、安装方式和用法的 README。 |
| 编写代理指令 | 梳理 `AGENTS.md` 或 `CLAUDE.md`，保留代理执行任务所需的命令和项目约束。 |
| 配置协作文件 | 起草贡献指南、安全政策、`CODEOWNERS` 以及 Issue 和 Pull Request 模板。 |
| 检查现有仓库 | 查找缺少的文件、未替换的占位内容、`AGENTS.md` 中指向不存在的路径，以及 Issue 表单中的常见问题。 |

## 单独运行审计

在本技能目录下用 Python 3 执行以下命令，将 `.` 换成要检查的仓库路径。审计脚本读取目标文件并输出报告。

```bash
python scripts/audit_repo.py . --profile solo
python scripts/audit_repo.py . --profile solo --json
```

`--profile` 支持 `solo`（个人项目）、`research`（研究项目）、`oss`（开源项目，默认）和 `team`（团队项目）。脚本按 `ERROR`、`WARN` 和 `INFO` 标记发现的问题，出现 `ERROR` 时退出码为 1。安装 PyYAML 后，脚本会用它解析 Issue 表单。

## 指南与模板

- [技能说明](SKILL.md)
- [README 指南](references/readme.md)和 [AGENTS.md 指南](references/agents-md.md)
- [社区协作文件指南](references/community-files.md)和 [Issue / PR 模板指南](references/templates-and-forms.md)
- [可复用模板](assets/templates/)

## 许可证

本项目采用 [MIT 许可证](LICENSE)。
