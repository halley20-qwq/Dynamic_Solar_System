import http.server
import socketserver

PORT = 8000

# 这个脚本强制为 .js 文件设置正确的 "application/javascript" 类型
class MyHandler(http.server.SimpleHTTPRequestHandler):
    # 创建一个自定义的映射表
    custom_types = {
        '.html': 'text/html',
        '.css': 'text/css',
        '.js': 'application/javascript', # <-- 这是使本地 import 工作的关键
        '.json': 'application/json',
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
    }

    def guess_type(self, path):
        ext = '.' + path.split('.')[-1] if '.' in path else ''
        if ext in self.custom_types:
            return self.custom_types[ext]
        return super().guess_type(path)

# --- 运行服务器 ---
with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
    print(f"服务器已启动 (强制MIME类型) 位于: http://localhost:{PORT}")
    httpd.serve_forever()