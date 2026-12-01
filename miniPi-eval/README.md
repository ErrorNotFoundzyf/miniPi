# MiniPi 评测

| 入口 | 评测目标 | 环境 |
|---|---|---|
| [离线回归](REGRESSION.md) | 固定模型动作，检查真实运行时的工具行为和产物 | 本地 Python、Bash |
| [真实模型回放](REGRESSION.md#真实模型回放) | 模型从同一题面重新完成任务，独立验证结果 | Harbor、Linux Docker、模型凭据 |
| Harbor 基准评测 | 使用公开题集评估终端任务完成情况 | Harbor、Linux Docker、模型凭据 |

## Terminal-Bench 2.1 历史本地对照

| Agent | 通过题数 |
|---|---:|
| MiniPi | 71 / 89 |
| Pi | 72 / 89 |

历史评测通过 Harbor 将宿主侧工具操作桥接至 Docker 容器。两组使用相同的 `deepseek/deepseek-chat` 模型路由，历史报告标注底座为 DeepSeek-V4.1-Flash。通过数按 89 道题的最终逐题结果计数，包含环境中断后的单题补跑。上下文压缩调整后仅补跑了先前未通过的任务，因此这个数字是历史本地汇总，适合描述该次对照的结果。

## 运行容器评测

先按 [原生评估指南](NATIVE_EVALUATION.md#环境准备) 安装独立 Harbor 环境并配置模型凭据。验证 Docker 环境后，从仓库根目录运行单题。以下命令使用 macOS / Linux 路径：

~~~sh
.venv-harbor/bin/miniPi-eval --check
.venv-harbor/bin/miniPi-eval --mode native -p miniPi-eval/tasks/native-smoke -m deepseek/deepseek-flash -n 1
~~~

Windows 的入口为 `.venv-harbor/Scripts/miniPi-eval.exe`。将 `-p` 换成已下载的题目或题集目录即可运行其他任务。`--mode host` 选择宿主桥接适配器，`--mode native` 在容器里启动原生 Coding Agent。原生冒烟任务仅用于验证接线。

运行后按 [回归说明](REGRESSION.md#结果文件) 查看评分卡和单次证据。回归输出保存在被 Git 忽略的 `.my_agent_core/`，Harbor 的任务输出默认在 `jobs/`。
