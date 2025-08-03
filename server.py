import http.server
import socketserver

# --- Ayarlar ---
PORT = 8000

# --- Sunucu Başlatma ---
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print("\n=============================================")
    print(f" Sunucu http://localhost:{PORT} adresinde başlatıldı")
    print("=============================================\n")
    print("Uygulamayı açmak için yukarıdaki adresi kopyalayıp tarayıcınıza yapıştırın.")
    print("Sunucuyu durdurmak için terminalde Ctrl+C tuşlarına basın.")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nSunucu durduruluyor...")
        httpd.server_close()
