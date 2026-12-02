<h1 align="center">MiniPi</h1>

<p align="center"><strong>带故障回放与回归评测的终端 Coding Agent</strong></p>

<p align="center">
  <a href="https://github.com/ErrorNotFoundzyf/miniPi/actions/workflows/regression-ci.yml"><img src="https://github.com/ErrorNotFoundzyf/miniPi/actions/workflows/regression-ci.yml/badge.svg?branch=main" alt="离线回归状态"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT 许可证"></a>
</p>

<p align="center">
  <a href="#快速开始">快速开始</a> ·
  <a href="#核心能力">核心能力</a> ·
  <a href="#架构">架构</a> ·
  <a href="#评测与回归">评测与回归</a>
</p>

<p align="center">
  <img src="assets/minipi-terminal.png" width="840" alt="miniPi 终端截图，展示工具调用、模型回复和上下文占用">
</p>

MiniPi 在本地工作区运行。它能读写文件、搜索代码和执行 Bash，并在 TUI 中流式显示模型输出与工具进度。上图展示了 miniPi 使用 DeepSeek Flash 时的工具调用、模型回复和上下文占用。

## 快速开始

需要 Python 3.11+、Node.js 22.19+、Git 和 [uv](https://docs.astral.sh/uv/)。Windows 下 Bash 功能和相关回归用例使用 Git Bash。

~~~sh
git clone https://github.com/ErrorNotFoundzyf/miniPi.git
cd miniPi
uv sync --locked
npm ci
npm run build
~~~

在当前终端设置所用模型的凭据。DeepSeek 对应 `DEEPSEEK_API_KEY`，OpenAI 和 Anthropic 分别使用 `OPENAI_API_KEY` 和 `ANTHROPIC_API_KEY`。以下以 DeepSeek 为例。

**macOS / Linux**

~~~sh
node miniPi-tui/bin/miniPi-agent.js --python-executable .venv/bin/python --model deepseek/deepseek-flash
~~~

**Windows PowerShell**

~~~powershell
node miniPi-tui/bin/miniPi-agent.js --python-executable .venv/Scripts/python.exe --model deepseek/deepseek-flash
~~~

默认以当前目录为工作区，使用 `--workspace` 可以指定其他目录。启动后可以输入「先阅读当前项目，告诉我入口文件和测试命令」，或按 `/` 打开命令菜单。快捷键和其他选项见 [TUI 使用说明](miniPi-tui/README.md)。

<details>
<summary>配置与会话存储</summary>

新安装默认使用 `~/.miniPi-agent/` 保存配置和会话。已有安装在新目录创建前继续使用旧数据目录，也可以用 `MY_AGENT_HOME` 指定目录。

</details>

## 核心能力

| 能力 | 在 MiniPi 中如何使用 |
| --- | --- |
| **多轮工具执行** | 根据工具结果继续推理。用 Steering 调整当前任务，或用 Follow-up 排队下一项工作。 |
| **流式交互与取消** | 查看模型输出和工具进度，按 `Esc` 请求停止当前执行，运行时为未完成的工具调用补齐中断结果。 |
| **分支会话与长上下文** | 通过 JSONL 保存会话历史，按分支恢复对话。大体积工具结果可落盘，必要时摘要早期历史。 |
| **事件与插件扩展** | 订阅运行事件，或使用生命周期钩子在相应阶段干预工具操作。 |
| **故障回放** | 从历史会话提炼用例，在指定版本上重跑，由独立验证器检查工具返回和最终文件。 |

## 架构

~~~mermaid
flowchart LR
    TUI["TypeScript TUI"] <-->|"stdio · JSON-RPC"| RPC["Python CLI / RPC"]
    RPC --> Core["Agent Runtime"]
    Core --> Models["模型适配器"]
    Core --> Tools["工作区工具与权限"]
    Core --> State["会话与上下文"]
~~~

| 目录 | 职责 |
| --- | --- |
| [miniPi-tui](miniPi-tui/) | 终端界面、流式事件和 JSON-RPC 客户端 |
| [src/my_agent_core](src/my_agent_core/) | Agent Loop、工具调度、会话、上下文与扩展 |
| [src/my_coding_agent](src/my_coding_agent/) | Coding 工具、权限、CLI 与 JSON-RPC 服务端 |
| [src/my_agent_llm](src/my_agent_llm/) | 模型提供方、鉴权与流式响应 |
| [miniPi-eval](miniPi-eval/) | Harbor 适配器、回放用例与验证器 |
| [tests](tests/) | Python 测试 |

## 评测与回归

**Terminal-Bench 2.1 本地历史对照**中，MiniPi 累计通过 **71/89** 题，Pi 通过 **72/89** 题。两组使用相同的 DeepSeek 模型路由和 Harbor + Docker 的宿主侧工具桥接配置。该汇总包含部分单题补跑，详见 [基准评测口径](miniPi-eval/README.md#terminal-bench-21-历史本地对照)。

### 复跑 Bash 超时用例

脚本先输出诊断，然后等待超时。验证器检查 Bash 是否报告超时、是否保留该诊断，以及产物是否符合预期。离线模式使用固定模型动作和真实工具，无需 API Key 或 Docker。

~~~sh
uv run --locked python miniPi-eval/scripts/run_regression.py run --case miniPi-eval/cases/bash-timeout-output --output .my_agent_core/regression/timeout-01
~~~

查看输出目录中的 `scorecard.json` 和单次判定。重复执行时给 `--output` 一个新路径。旧实现对照、真实模型回放和新增用例的步骤见 [回放与回归](miniPi-eval/REGRESSION.md)。[GitHub Actions](.github/workflows/regression-ci.yml) 在 PR 和推送到 `main` 时运行离线检查。

## 开发

~~~sh
uv run --locked python -m pytest
npm run build
npm test
~~~

## 许可证

[MIT](LICENSE)
