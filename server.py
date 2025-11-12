# server.py
from http.server import HTTPServer, SimpleHTTPRequestHandler
import socket
import sys

PORT = 8000

# Cari alamat IP lokal otomatis
def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))  # hubungi Google DNS (gak kirim data beneran)
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "localhost"

local_ip = get_local_ip()
HOST = "0.0.0.0"  # biar bisa diakses dari HP di jaringan sama

try:
    server = HTTPServer((HOST, PORT), SimpleHTTPRequestHandler)
    print("💞 Server cinta aktif!\n")
    print(f"➡ Buka di laptop: http://localhost:{PORT}")
    print(f"➡ Buka di HP (bisa di akses semua jenis network: http://{local_ip}:{PORT}\n")
    print("Tekan Ctrl+C untuk menghentikan server 💗")
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer dihentikan, sampai jumpa cinta 💔")
    sys.exit(0)
