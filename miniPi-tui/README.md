# MiniPi TUI

MiniPi 的 TypeScript 终端界面由 Node.js 启动 Python 内核，通过 stdio JSON-RPC 发送用户请求、接收模型输出和工具事件。

从仓库根目录按 [快速开始](../README.md#从源码启动) 安装依赖并构建，再运行：

~~~sh
node miniPi-tui/bin/miniPi-agent.js --help
~~~

| 操作 | 用途 |
|---|---|
| `--workspace <dir>` | 指定工具操作的工作区 |
| `--python-executable <path>` | 指定 Python 内核的解释器 |
| `--model <provider/model>` | 指定模型路由 |
| `--continue` | 继续最近一次会话 |
| `--resume [id]` | 恢复指定会话或打开选择器 |
| `Esc` | 取消当前执行 |
| `/model` | 查看或切换模型 |

从仓库根目录执行 `npm run build` 编译，并用 `npm test` 运行 TUI 测试。界面与内核的取消链路覆盖在 [Escape 端到端测试](test/escape-e2e.test.js) 中。
