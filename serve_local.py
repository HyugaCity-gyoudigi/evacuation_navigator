from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import sys

BASE_DIR = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = 8000

if __name__ == "__main__":
    os.chdir(BASE_DIR)
    try:
        server = ThreadingHTTPServer((HOST, PORT), SimpleHTTPRequestHandler)
    except OSError as exc:
        print(f"ローカルサーバーを起動できませんでした: {exc}", file=sys.stderr)
        print("ポート8000が使用中の場合は、serve_local.py の PORT を変更してください。", file=sys.stderr)
        raise SystemExit(1)

    print(f"避難先ナビを起動しました: http://localhost:{PORT}/")
    print("終了するには Ctrl+C を押してください。")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nサーバーを終了します。")
    finally:
        server.server_close()
