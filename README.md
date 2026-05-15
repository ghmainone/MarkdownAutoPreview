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
