import http.server
import socketserver
import threading
import webbrowser
import os
import sys

# PWA Web Manifest Content
MANIFEST_CONTENT = """{
  "name": "Dark Flip Clock | 暗黑翻頁鐘",
  "short_name": "Flip Clock",
  "description": "A sleek dark mode online flip clock with upward physics, multi-language support, timer, and stopwatch.",
  "start_url": "./",
  "display": "standalone",
  "orientation": "any",
  "background_color": "#09090b",
  "theme_color": "#09090b",
  "categories": ["utilities", "productivity"],
  "icons": [
    {
      "src": "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512' fill='%2309090b'><rect width='512' height='512' rx='100' fill='%2318181b'/><text x='50%' y='55%' dominant-baseline='middle' text-anchor='middle' fill='%23e4e4e7' font-family='sans-serif' font-weight='bold' font-size='220'>12</text></svg>",
      "sizes": "192x192 512x512",
      "type": "image/svg+xml",
      "purpose": "any maskable"
    }
  ]
}"""

# Service Worker Script Content
SW_CONTENT = """const CACHE_NAME = 'flip-clock-v1';
const ASSETS_TO_CACHE = [
  './',
  './index.html',
  './manifest.json',
  'https://cdn.tailwindcss.com',
  'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css',
  'https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@600;700;800&display=swap'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS_TO_CACHE)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) => Promise.all(keys.map((k) => k !== CACHE_NAME && caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  event.respondWith(
    fetch(event.request)
      .then((res) => {
        if (res.status === 200) {
          const clone = res.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone));
        }
        return res;
      })
      .catch(() => caches.match(event.request))
  );
});
"""

# Read index.html from directory if exists, otherwise fallback
def get_html_content():
    if os.path.exists("index.html"):
        with open("index.html", "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>Dark Flip Clock Index File Not Found</h1>"

# Custom Local Server Route Handler to prevent MIME-type mismatch
class ClockHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split('?')[0]
        if path in ['/', '/index.html']:
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(get_html_content().encode('utf-8'))
        elif path == '/manifest.json':
            self.send_response(200)
            self.send_header("Content-Type", "application/manifest+json; charset=utf-8")
            self.end_headers()
            self.wfile.write(MANIFEST_CONTENT.encode('utf-8'))
        elif path == '/sw.js':
            self.send_response(200)
            self.send_header("Content-Type", "application/javascript; charset=utf-8")
            self.end_headers()
            self.wfile.write(SW_CONTENT.encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        return

def launch_browser(url):
    chrome_paths = [
        "C:/Program Files/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
        os.path.expanduser("~") + "/AppData/Local/Google/Chrome/Application/chrome.exe"
    ]
    edge_paths = [
        "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
        "C:/Program Files/Microsoft/Edge/Application/msedge.exe"
    ]
    
    # Attempt Standalone App Window
    for path in chrome_paths + edge_paths:
        if os.path.exists(path):
            try:
                import subprocess
                subprocess.Popen([path, f"--app={url}", "--window-size=1150,780"])
                return
            except Exception:
                pass
    
    webbrowser.open(url)

def main():
    PORT = 8080
    socketserver.TCPServer.allow_reuse_address = True
    
    try:
        with socketserver.TCPServer(("127.0.0.1", PORT), ClockHandler) as httpd:
            url = f"http://127.0.0.1:{PORT}"
            print("==================================================")
            print(f" Dark Flip Clock Running at: {url}")
            print(" Close terminal / command prompt window to stop.")
            print("==================================================")
            
            threading.Thread(target=launch_browser, args=(url,), daemon=True).start()
            httpd.serve_forever()
    except Exception as e:
        print(f"Error starting server: {e}")

if __name__ == "__main__":
    main()