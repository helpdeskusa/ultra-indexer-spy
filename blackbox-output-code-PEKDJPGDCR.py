# downloader.py - Download + Auto Index!
import requests
import os
from urllib.parse import urlparse
import webbrowser
import time

def download_page(url, folder="downloads"):
    if not os.path.exists(folder):
        os.makedirs(folder)
    
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        resp = requests.get(url, headers=headers, stream=True)
        
        # Extract filename
        parsed = urlparse(url)
        filename = os.path.basename(parsed.path) or "index.html"
        if not filename.endswith('.html'):
            filename += '.html'
        
        filepath = os.path.join(folder, filename)
        
        with open(filepath, 'wb') as f:
            for chunk in resp.iter_content(8192):
                f.write(chunk)
        
        print(f"✅ Downloaded: {filepath}")
        return filepath
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def auto_index_local(file_path):
    """Serve locally + Auto-index"""
    import http.server
    import socketserver
    import threading
    
    PORT = 8000
    os.chdir(os.path.dirname(file_path))
    
    def open_browser():
        time.sleep(2)
        webbrowser.open(f'http://localhost:{PORT}')
    
    # Start server
    with socketserver.TCPServer(("", PORT), http.server.SimpleHTTPRequestHandler) as httpd:
        threading.Thread(target=open_browser).start()
        print(f"🌐 Local server: http://localhost:{PORT}")
        print("📱 Auto-indexing started...")
        httpd.serve_forever()

if __name__ == "__main__":
    url = input("Enter URL to download: ")
    file = download_page(url)
    
    if file:
        print("\n🎉 File saved! Starting local server + indexing...")
        auto_index_local(file)