# GitHub Repo Conventions

用 Agent 整理 GitHub 仓库的 README、代理指令和协作文件。根据项目用途选择需要的文件，用模板起草，再用本地脚本检查现有文档。

[安装](#安装) · [首次使用](#首次使用)

## 安装

使用 Node.js 22.20 或更新版本时，可以在目标项目目录运行这条命令，再选择你用的 Agent。默认安装到当前项目，加 `-g` 可供其他项目使用。 [Skills CLI 文档](https://github.com/vercel-labs/skills#install-a-skill)

```sh
npx skills@latest add The-time-forever/github-repo-conventions --skill github-repo-conventions
```

也可以展开对应的安装方式。同一个 Agent 选一种即可。

<details>
<summary><strong>Codex · CLI 和桌面端</strong></summary>

在终端添加插件来源并安装。

```sh
codex plugin marketplace add The-time-forever/github-repo-conventions
codex plugin add github-repo-conventions@the-time-forever
```

使用 Codex 桌面端时，也可以在本机终端运行上面的命令，然后在桌面端打开新会话，通过 `@` 选择已安装的插件。 [Codex 插件文档](https://learn.chatgpt.com/docs/plugins)

</details>

<details>
<summary><strong>Claude Code</strong></summary>

在终端运行下面两条命令。

```sh
claude plugin marketplace add The-time-forever/github-repo-conventions
claude plugin install github-repo-conventions@the-time-forever
```

在 Claude Code 会话内也可以直接安装。 [Claude Code 插件文档](https://code.claude.com/docs/en/plugins/install)

```text
/plugin install github-repo-conventions --marketplace The-time-forever/github-repo-conventions
```

</details>

<details>
<summary><strong>Gemini CLI</strong></summary>

在终端运行，默认安装到用户范围。只在当前项目使用时加 `--scope workspace`。 [Gemini CLI 技能文档](https://geminicli.com/docs/cli/skills/)

```sh
gemini skills install https://github.com/The-time-forever/github-repo-conventions.git --path skills/github-repo-conventions
```

</details>

<details>
<summary><strong>Cursor、OpenCode、GitHub Copilot</strong></summary>

在目标项目目录运行对应的一条命令。 [Skills CLI 支持的 Agent](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)

```sh
# Cursor
npx skills@latest add The-time-forever/github-repo-conventions --skill github-repo-conventions -a cursor

# OpenCode
npx skills@latest add The-time-forever/github-repo-conventions --skill github-repo-conventions -a opencode

# GitHub Copilot
npx skills@latest add The-time-forever/github-repo-conventions --skill github-repo-conventions -a github-copilot
```

</details>

## 首次使用

在 Agent 中打开要整理的项目，然后发送这条请求。在 Codex CLI 可以用 `$` 选择技能，在 Claude Code 可以用 `/` 搜索技能。

```text
用 github-repo-conventions 检查当前仓库。按个人开源工具的需求，
列出 README 和 AGENTS.md 最优先的三项修改，并核对已有的安装和测试命令。
先给审查结果，等我确认后再改文件。
```

如果 `AGENTS.md` 引用了不存在的测试脚本，本地审计会给出这样的提示。

```text
[WARN ] AGENTS.md: references paths that do not exist: scripts/test.py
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
