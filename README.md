# MarkdownAutoPreview for Sublime Text 4

A blazing-fast, 100% offline, zero-configuration Markdown live preview plugin for Sublime Text 4. 

This plugin leverages a silent, zero-CPU background architecture combined with the speed of browser-based rendering (`marked.js` + V8 Engine) to provide a silky-smooth, perfectly synced Markdown preview experience.

## ✨ Features

- **Extreme Performance:** Employs Server-Sent Events (SSE) and Python `threading.Condition` limits. The plugin uses strictly **0% CPU** while you are not typing. 
- **100% Offline & Local:** No external CDNs are required. The HTML, CSS, and JS (Marked.js, Highlight.js, GitHub Markdown styles) are completely bundled within the plugin for instant, robust access even on airplanes.
- **Zero Configuration:** No Node.js, no Python `pip` installs, no terminal commands. It just works right out of the box using Sublime Text's embedded Python.
- **Silky Smooth Typing Sync:** Replaces the rigid "page refresh" mechanism with DOM-diffing style updates. Your preview updates in milliseconds without resetting the browser scrollbar or flashing a white screen.
- **GitHub Flavored:** Your documents are styled automatically using `github-markdown-css` with complete syntax highlighting for code blocks.

## 🚀 Installation

1. Open Sublime Text.
2. Click on **Preferences > Browse Packages...** (macOS: **Sublime Text > Settings... > Browse Packages...**)
3. Copy the `sublimePackages/MarkdownAutoPreview` folder from this repository directly into the opened `Packages` directory.
4. Restart Sublime Text (optional, ST usually detects it automatically).

## 🛠️ Usage

1. Open any `.md` file in Sublime Text.
2. Trigger the preview using one of the following methods:
   - **Keyboard Shortcut:** Press `Ctrl+Alt+P` (Windows/Linux) or `Cmd+Option+P` (macOS).
   - **Context Menu:** Right-click inside the editor and select **Markdown Auto Preview**.
   - **Command Palette:** Open the Command Palette and type `Live in Browser`.
3. Your default browser will instantly open to a local URL (e.g., `http://127.0.0.1:54321`).
4. **Start typing!** Put Sublime Text and your browser side-by-side. The moment you type, delete, or switch tabs in Sublime, the browser updates instantly.

## 🧠 How it Works (Under the Hood)

When Sublime Text loads the plugin, it silently binds a daemon TCP server to an arbitrary available port. When you execute the command, it opens your browser to that local address. 

As you type, an asynchronous debounce listener captures the document's state and uses a `Condition.notify_all()` push mechanism. This streams the pure Markdown text across a persistent SSE (`text/event-stream`) connection to the browser. The browser's V8 engine takes the rendering burden completely off Sublime Text, parsing the Markdown natively using `marked.js` and injecting it into the DOM.

This ensures Sublime Text never experiences a single frame drop, regardless of how massive your Markdown file is.

---

# 🇨🇳 中文说明 (Chinese Readme)

MarkdownAutoPreview 是一款为 Sublime Text 4 打造的快速、完全离线、零配置的 Markdown 实时预览插件。

本插件采用了后台零 CPU 占用的静默架构，结合了浏览器端的极速渲染（`marked.js` + V8 引擎），提供流畅、同步的 Markdown 预览体验。

## ✨ 特性

- **极致性能**：采用 Server-Sent Events (SSE) 和 Python `threading.Condition` 线程限制。在您不打字时，插件的 CPU 占用严格保持为 **0%**。
- **100% 离线和本地**：无需依赖外部 CDN。HTML、CSS 和 JS（Marked.js、Highlight.js、GitHub Markdown 样式）完全打包在插件内部，在无网络环境下也能正常使用。
- **零配置**：不需要安装 Node.js、无需 Python `pip` 依赖、无需终端命令。仅依赖 Sublime Text 内置 Python，开箱即用。
- **丝滑的打字同步**：抛弃了僵硬的“全页面刷新”机制，采用了类似 DOM Diff 的局部更新。毫秒级同步，浏览器不会出现白屏闪烁或滚动条跳动。
- **GitHub 风格**：文档默认采用 `github-markdown-css` 样式，并支持代码块语法高亮。

## 🚀 安装

1. 打开 Sublime Text。
2. 点击菜单 **Preferences > Browse Packages...**（macOS 系统下为：**Sublime Text > Settings... > Browse Packages...**）。
3. 将本仓库中的 `sublimePackages/MarkdownAutoPreview` 文件夹直接复制到打开的 `Packages` 目录中。
4. 重启 Sublime Text（可选，Sublime 通常会自动检测并加载）。

## 🛠️ 使用

1. 在 Sublime Text 中打开任意一个 `.md` 文件。
2. 通过以下任一方式启动预览：
   - **快捷键**：按下 `Ctrl+Alt+P`（Windows/Linux）或 `Cmd+Option+P`（macOS）。
   - **右键菜单**：在编辑器内点击鼠标右键，选择 **Markdown Auto Preview**。
   - **命令面板**：打开命令面板搜索并执行 `Live in Browser`。
3. 系统默认浏览器会自动打开一个本地网页（例如：`http://127.0.0.1:54321`）。
4. **开始打字！** 将 Sublime Text 和浏览器并排放置。打字、删除或是切换不同的 Markdown 标签页，浏览器均会实时同步更新。

## 🧠 原理 (底层机制)

当 Sublime Text 加载此插件时，它会在后台静默启动一个分配了随机端口的 TCP 守护进程。执行预览命令时，将自动使用浏览器打开此本地地址。

在您保存编辑时，异步监听器会捕获文档的状态，并使用 `Condition.notify_all()` 推送机制唤醒服务。文本会通过 Server-Sent Events (`text/event-stream`) 协议流式推送到浏览器。浏览器的 V8 引擎接管渲染工作，使用 `marked.js` 解析 Markdown 并将其注入到 DOM 中。这保证了即使是非常庞大的 Markdown 文件，也不会影响编辑器的性能。�会影响编辑器的性能。��的 Markdown 文件，也不会影响编辑器的性能。