# 回放与回归

回归用例由脱敏后的题面、初始工作区和判分条件组成。重跑会复制初始文件，执行真实工具并生成新的事件记录，验证器检查本次实际输出与文件。离线模式固定模型动作，真实模型模式让模型自行选择步骤。

## 离线回放

从仓库根目录执行。Windows 需要 Git Bash。每次运行使用新的输出路径。

~~~sh
uv run --locked python miniPi-eval/scripts/run_regression.py run --case miniPi-eval/cases/bash-timeout-output --output .my_agent_core/regression/timeout-current
~~~

对照历史实现时，使用 `--baseline-bash timeout-output-pre-fix` 和另一个输出目录。该选项只替换 Bash 工具实现并校验历史快照的哈希。

~~~sh
uv run --locked python miniPi-eval/scripts/run_regression.py run --case miniPi-eval/cases/bash-timeout-output --baseline-bash timeout-output-pre-fix --output .my_agent_core/regression/timeout-baseline
uv run --locked python miniPi-eval/scripts/run_regression.py compare .my_agent_core/regression/timeout-baseline/scorecard.json .my_agent_core/regression/timeout-current/scorecard.json
~~~

旧版预期退出码为 `1`，因为同一次 Bash 调用报告超时却缺少超时前的诊断。当前版应通过，两次评分卡可以直接比较。工具返回超时是题目要求的一部分。

| 用例 | 判定目标 |
|---|---|
| `bash-timeout-output` | Bash 返回超时并保留此前打印的诊断 |
| `bash-pipefail` | 管道上游的失败退出码和诊断能传给 Agent |
| `fresh-verification` | 修改文件后旧验证变为过期，重新验证的产物与最终字节对应 |
| `bash-cancellation` | 测量 Bash 取消返回时长，并确认子进程没有写出自然完成标记 |

## 真实模型回放

安装独立的 [Harbor 环境](NATIVE_EVALUATION.md#环境准备)，启动 Linux Docker 引擎，在进程环境中配置评测模型凭据。以下命令使用 macOS / Linux 路径，Windows 的 Harbor 路径为 `.venv-harbor/Scripts/harbor.exe`。

~~~sh
uv run --locked python miniPi-eval/scripts/run_regression.py run --mode live --case miniPi-eval/cases/bash-pipefail --model deepseek/deepseek-flash --harbor .venv-harbor/bin/harbor --trials 3 --output .my_agent_core/regression/pipefail-live
~~~

使用 `--baseline-bash pipefail-pre-fix` 在新目录跑旧版对照。每次尝试启动独立任务容器，Harbor 在执行后运行验证器。保留所有尝试的结果，小样本分数用于诊断具体用例。

## 新增用例

1. 在本地审阅会话与工具事件，挑出最小故障路径并编写脱敏题面。
2. 用 `capture --session <session.jsonl> --user-message <序号> --instruction-file <脱敏题面> --output <草稿目录>` 建草稿。也可用 `--evidence <evidence.json>` 指向一次已记录的回放。序号从 1 开始，表示用户消息序号。
3. 在 `workspace/` 放初始文件，在 `case.json` 配置验收条件和离线动作。用 `expected_files` 写产物字节断言，用 `preserve_files` 指定应保留的输入，按需检查指定 Bash 调用的结果。
4. 审查题面、初始文件和断言后，将 `draft` 设为 `false`，确认旧实现按预期失败、修复实现通过，再归档到 [cases](cases/)。

`capture` 记录原会话哈希和消息序号，题面由调用者审核提供。评测运行时会执行用例中的检查器。仅使用已审查的初始文件和检查脚本。原始会话、运行轨迹和密钥存放在本地。

## 结果文件

- `manifest.json` 记录用例、模式、模型和运行时指纹。
- `scorecard.json` 汇总各场景的 `pass`、`fail` 和 `blocked`。退出码依次是 `0`、`1` 和 `2`。无法取得有效判定的环境或运行错误记为 `blocked`。
- `attempts/.../result.json` 记录单次判定和逐项断言。`evidence.json` 索引本轮会话、工具事件和用例声明的产物。

[离线 GitHub Actions 工作流](../.github/workflows/regression-ci.yml) 在 PR 和推送到 `main` 时运行。它上传清单、评分卡和单次判定。[手动工作流](../.github/workflows/regression-manual.yml) 另提供 Windows 取消诊断和真实模型对照，后者使用 `regression-live` 环境中的专用密钥。
