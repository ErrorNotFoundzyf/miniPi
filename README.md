# MiniPi

MiniPi 是一个本地 Coding Agent。Python 内核负责模型调用、工具执行和会话管理，TypeScript TUI 通过 stdio JSON-RPC 接收流式输出与工具事件。

- **任务执行** · 支持多轮工具调用、任务执行中的 Steering、Follow-up 队列和取消。
- **会话与上下文** · JSONL 会话支持历史回退与分支。长上下文优先将大体积工具结果落盘，再按需摘要。
- **工具与扩展** · 提供工作区读写、搜索、Bash 等工具，通过事件订阅与生命周期钩子接入扩展。
- **回放与回归** · 将真实故障提炼为可复跑用例，由独立验证器检查工具事件和文件产物。GitHub Actions 运行离线回归。

## 从源码启动

需要 Python 3.11+、Node.js 22.19+、[uv](https://docs.astral.sh/uv/) 和 Git。Windows 上运行 Bash 相关功能及回归用例时，请使用 Git Bash。

~~~sh
git clone https://github.com/ErrorNotFoundzyf/miniPi.git
cd miniPi
uv sync --locked
npm ci
npm run build
~~~

在终端进程环境中设置模型凭据，例如 `DEEPSEEK_API_KEY`、`OPENAI_API_KEY` 或 `ANTHROPIC_API_KEY`。Windows PowerShell 启动示例：

~~~powershell
node miniPi-tui/bin/miniPi-agent.js --python-executable .venv/Scripts/python.exe --model deepseek/deepseek-flash
~~~

macOS / Linux：

~~~sh
node miniPi-tui/bin/miniPi-agent.js --python-executable .venv/bin/python --model deepseek/deepseek-flash
~~~

默认工作区为当前目录。可用 `--workspace` 指定另一个目录。运行 `node miniPi-tui/bin/miniPi-agent.js --help` 查看参数，进入 TUI 后可用 `/model` 查看模型选项。更多操作见 [终端界面](miniPi-tui/README.md)。

新安装默认使用 `~/.miniPi-agent/` 保存配置和会话。升级时会优先使用已有的旧目录，直到新目录就绪。可通过 `MY_AGENT_HOME` 显式指定数据目录。

## 测试与评测

~~~sh
uv run --locked python -m pytest
npm test
uv run --locked python miniPi-eval/scripts/run_regression.py run --case miniPi-eval/cases/bash-timeout-output --output .my_agent_core/regression/timeout-01
~~~

回归输出目录每次需使用新路径。离线回放使用固定模型动作和真实运行时，无需 Docker 或模型密钥。示例用例检查 Bash 超时后是否保留先前输出的诊断。

**Terminal-Bench 2.1 本地历史对照**中，MiniPi 累计通过 **71/89** 题，Pi 通过 **72/89** 题。评测使用 Harbor 与 Docker 的宿主侧工具桥接配置和相同的 DeepSeek 模型路由，部分任务曾单独补跑。评测口径和运行入口见 [评测指南](miniPi-eval/README.md)，回归用例格式见 [回放与回归](miniPi-eval/REGRESSION.md)。

## 仓库结构

| 目录 | 职责 |
|---|---|
| [src/my_agent_llm](src/my_agent_llm/) | 模型提供方、鉴权与流式响应 |
| [src/my_agent_core](src/my_agent_core/) | Agent Loop、工具调度、会话、上下文与扩展 |
| [src/my_coding_agent](src/my_coding_agent/) | Coding 工具、权限、CLI 与 JSON-RPC |
| [miniPi-tui](miniPi-tui/) | TypeScript 终端界面 |
| [miniPi-eval](miniPi-eval/) | 评测适配、回放用例与验证器 |
| [tests](tests/) | Python 测试 |

## 许可证

本项目采用 MIT 许可证，详情见 [LICENSE](LICENSE)。
