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


## 许可证

本项目采用 [MIT 许可证](LICENSE)。
