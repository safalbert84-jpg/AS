#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Локальный сервер для открытия плана с телефона в одной Wi-Fi-сети."""
import http.server, socketserver, socket, webbrowser, os, sys

PORT = 8765
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()
    def log_message(self, fmt, *args):
        pass

class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        return s.getsockname()[0]
    except Exception:
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return '127.0.0.1'
    finally:
        s.close()

if __name__ == '__main__':
    ip = lan_ip()
    print('=' * 62)
    print('  ПЛАН 90 ДНЕЙ — сервер для телефона')
    print('=' * 62)
    print('  На этом компьютере:  http://localhost:%d/' % PORT)
    print('  На телефоне (та же Wi-Fi):  http://%s:%d/' % (ip, PORT))
    print('  Если Windows спросит про брандмауэр — разрешите частную сеть.')
    print('  Окно не закрывайте, пока пользуетесь планом на телефоне.')
    print('  Остановить сервер: Ctrl+C в этом окне.')
    print('=' * 62)
    try:
        webbrowser.open('http://localhost:%d/' % PORT)
    except Exception:
        pass
    with Server(('0.0.0.0', PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\nСервер остановлен.')
