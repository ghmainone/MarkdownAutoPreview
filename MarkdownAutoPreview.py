import sublime
import sublime_plugin
import threading
import http.server
import socketserver
import webbrowser
import json
import os
import time

# --- Global State & Configuration ---
PLUGIN_DIR = os.path.dirname(os.path.realpath(__file__))
WEB_DIR = os.path.join(PLUGIN_DIR, "web")

server_port = None
server_thread = None
httpd = None

latest_content = ""
# Using a Condition to achieve 0-CPU-usage waiting instead of polling loops
update_condition = threading.Condition()
clients_connected = set()

class SSEHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Disable default logging to keep the Sublime console completely clean
        pass

    def do_GET(self):
        # 1. Server-Sent Events Endpoint (Live Updates)
        if self.path == '/events':
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream')
            self.send_header('Cache-Control', 'no-cache')
            self.send_header('Connection', 'keep-alive')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()

            clients_connected.add(self)
            
            try:
                # Push the immediate state on first connect
                initial_data = json.dumps({"content": latest_content})
                self.wfile.write("data: {}\n\n".format(initial_data).encode('utf-8'))
                self.wfile.flush()

                # Event loop
                while True:
                    with update_condition:
                        # Will wait idly with 0% CPU until notify_all() is called by the typing listener
                        update_condition.wait()
                        
                        data = json.dumps({"content": latest_content})
                        self.wfile.write("data: {}\n\n".format(data).encode('utf-8'))
                        self.wfile.flush()
            except Exception:
                # Client disconnected (browser tab closed)
                pass
            finally:
                if self in clients_connected:
                    clients_connected.remove(self)
            return

        # 2. Static File Routing (Offline CSS/JS and index.html)
        filepath = self.path
        if filepath == '/':
            filepath = '/index.html'

        # Ensure the path strictly resolves within WEB_DIR to prevent directory traversal
        full_path = os.path.abspath(os.path.join(WEB_DIR, filepath.lstrip('/')))
        if full_path.startswith(os.path.abspath(WEB_DIR)) and os.path.exists(full_path) and os.path.isfile(full_path):
            self.send_response(200)
            
            # Basic MIME types
            if full_path.endswith('.html'):
                self.send_header('Content-Type', 'text/html; charset=utf-8')
            elif full_path.endswith('.js'):
                self.send_header('Content-Type', 'application/javascript; charset=utf-8')
            elif full_path.endswith('.css'):
                self.send_header('Content-Type', 'text/css; charset=utf-8')
                
            self.end_headers()
            
            with open(full_path, 'rb') as f:
                self.wfile.write(f.read())
        else:
            self.send_error(404, "File not found")

def start_server():
    global httpd, server_port, server_thread
    if httpd:
        return
        
    class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
        daemon_threads = True

    # Bind to port 0 to let the OS assign an available random port (avoids port collisions)
    httpd = ThreadedTCPServer(("127.0.0.1", 0), SSEHandler)
    server_port = httpd.server_address[1]
    
    server_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    server_thread.start()
    print("MarkdownAutoPreview: Silent background server started on port {}".format(server_port))

def show_usage_if_first_run():
    settings = sublime.load_settings("MarkdownAutoPreview.sublime-settings")
    if settings.get("show_usage_on_install", True):
        usage_file = os.path.join(PLUGIN_DIR, "Usage.md")
        if os.path.exists(usage_file):
            window = sublime.active_window()
            if window:
                window.open_file(usage_file)
        
        # Disable future popups
        settings.set("show_usage_on_install", False)
        sublime.save_settings("MarkdownAutoPreview.sublime-settings")

def plugin_loaded():
    # Start the server silently when Sublime Text loads the plugin
    start_server()
    # Check and display the usage document if this is the first run
    sublime.set_timeout(show_usage_if_first_run, 1000)

def plugin_unloaded():
    # Gracefully shut down the server when plugin unloads or Sublime exits
    global httpd
    if httpd:
        httpd.shutdown()
        httpd.server_close()
        httpd = None

# --- Sublime Text Event Listeners & Commands ---

class MarkdownAutoPreviewListener(sublime_plugin.EventListener):
    def __init__(self):
        self._timer = None

    def on_modified_async(self, view):
        # Only trigger for Markdown files
        if not self.is_markdown(view):
            return

        # Simple Debouncer: waits 100ms after the last keystroke before pushing to browser
        if self._timer:
            self._timer.cancel()
            
        self._timer = threading.Timer(0.1, self.push_update, args=(view,))
        self._timer.start()

    def on_activated_async(self, view):
        # Instantly update preview when switching between different .md tabs
        if self.is_markdown(view):
            self.push_update(view)

    def is_markdown(self, view):
        if not view.file_name():
            # Support unsaved buffers with markdown syntax
            syntax = view.settings().get('syntax')
            return syntax and 'Markdown' in syntax
        return view.file_name().lower().endswith(('.md', '.markdown', '.mdown'))

    def push_update(self, view):
        global latest_content
        # Get full document content
        latest_content = view.substr(sublime.Region(0, view.size()))
        
        # Wake up all waiting SSE connections immediately
        with update_condition:
            update_condition.notify_all()

class MarkdownAutoPreviewCommand(sublime_plugin.TextCommand):
    def run(self, edit):
        global server_port, latest_content
        if not server_port:
            sublime.error_message("MarkdownAutoPreview: The background server failed to start.")
            return

        # Update latest content immediately before opening the browser
        latest_content = self.view.substr(sublime.Region(0, self.view.size()))
        
        url = "http://127.0.0.1:{}/".format(server_port)
        
        # Open in default system browser
        webbrowser.open(url)
