# MarkdownAutoPreview 使用说明

欢迎安装 MarkdownAutoPreview 插件。本插件为 Sublime Text 提供轻量的 Markdown 实时预览功能。

## 核心功能

1. **启动预览**：
   - **快捷键触发**：按下 `Cmd+Option+P` (macOS) 或 `Ctrl+Alt+P` (Windows/Linux)。
   - **右键菜单触发**：在编辑器中点击鼠标右键，选择 **Markdown Auto Preview**。
   - **命令面板触发**：打开命令面板搜索并执行 `Live in Browser`。

2. **标签页切换联动**：
   - 启动预览后，当您在 Sublime Text 中切换到其他的 `.md` 文件标签页时，浏览器端的预览画面会实时同步为您当前正在编辑的文档，无需重复开启预览。

3. **自定义快捷键**：
   - 如果您需要更改快捷键，请通过菜单 `Preferences -> Key Bindings` 打开配置，在用户侧配置文件中添加以下规则进行覆盖：
     ```json
     { "keys": ["ctrl+shift+m"], "command": "markdown_auto_preview" }
     ```

## 运行机制与性能考量

关于用户可能关心的后台监听与性能问题，本插件的设计参数如下：

- **零闲置资源占用**：通信服务基于 Python 标准库构建，使用线程阻塞条件（Condition）处理事件。当编辑器没有发生内容变更时，后台监听逻辑处于完全挂起状态，占用 0% 的 CPU 周期。
- **自动生命周期管理**：后台的本地微型服务与 Sublime Text 主程序的生命周期强绑定。该服务仅在插件加载时分配随机本地端口，并在您完全退出 Sublime Text 编辑器时自动安全销毁，不会在系统后台驻留孤立进程。
- **长时间运行稳定性**：数据同步采用单向服务端推送（Server-Sent Events）技术，依靠局部 DOM 替换刷新内容。避免了传统方案中全页面刷新造成的内存积累和磁盘 I/O 负担，即使长时间保持预览状态也不会导致编辑器或浏览器变卡。

*(您可以安全地关闭此文档，该说明仅在初次安装时显示一次。)*

---

# MarkdownAutoPreview Usage Guide

Welcome to the MarkdownAutoPreview plugin. This plugin provides a lightweight, real-time Markdown preview feature for Sublime Text.

## Core Features

1. **Start Preview**:
   - **Keyboard Shortcut**: Press `Cmd+Option+P` (macOS) or `Ctrl+Alt+P` (Windows/Linux).
   - **Context Menu**: Right-click in the editor and select **Markdown Auto Preview**.
   - **Command Palette**: Open the command palette, search for and execute `Live in Browser`.

2. **Tab Switching Synchronization**:
   - Once the preview is started, switching to other `.md` file tabs in Sublime Text will automatically and instantly update the browser preview to match the currently active document. No need to restart the preview.

3. **Custom Shortcuts**:
   - If you need to change the shortcut, open `Preferences -> Key Bindings` and add the following rule to your user configuration to override it:
     ```json
     { "keys": ["ctrl+shift+m"], "command": "markdown_auto_preview" }
     ```

## Runtime Mechanism & Performance

Regarding the background listener and performance, the plugin is designed with the following parameters:

- **Zero Idle Resource Usage**: The communication service is built on the Python standard library using a thread blocking condition. When you are not saving the editor content, the background listening logic is completely suspended, consuming 0% CPU cycles.
- **Automatic Lifecycle Management**: The background local microservice is tightly bound to the Sublime Text main program's lifecycle. It only allocates a random local port upon plugin load and safely destroys itself when you fully exit Sublime Text, leaving no orphan processes.
- **Long-Term Stability**: Data synchronization uses one-way Server-Sent Events (SSE) with partial DOM replacement for content updates. This avoids the memory accumulation and disk I/O burdens caused by full-page reloads in traditional solutions, ensuring neither the editor nor the browser lags even after long preview sessions.

*(You can safely close this document; this guide is only shown once upon initial installation.)*owser lags even after long preview sessions.

*(You can safely close this document; this guide is only shown once upon initial installation.)*on initial installation.)*