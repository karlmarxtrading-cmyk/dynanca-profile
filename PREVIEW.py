"""Preview the static release on this computer. Requires Python 3.9 or newer."""
from argparse import ArgumentParser
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit
import gzip
import mimetypes
import re

for extension, mime_type in {'.mp4': 'video/mp4', '.vtt': 'text/vtt', '.webp': 'image/webp', '.woff2': 'font/woff2', '.js': 'text/javascript'}.items():
    mimetypes.add_type(mime_type, extension)

ROOT = Path(__file__).resolve().parent


@lru_cache(maxsize=120)
def compress(path, modified):
    return gzip.compress(path.read_bytes(), compresslevel=6, mtime=0)


class Pages(BaseHTTPRequestHandler):
    def do_GET(self):
        self.serve(True)

    def do_HEAD(self):
        self.serve(False)

    def serve(self, body):
        request_path = unquote(urlsplit(self.path).path)
        if request_path in ('/id', '/id/', '/en'):
            self.send_response(301)
            self.send_header('Location', '/en/' if request_path == '/en' else '/')
            self.end_headers()
            return
        root = self.server.document_root.resolve()
        path = (root / request_path.lstrip('/')).resolve()
        if path.is_dir():
            path = path / 'index.html'
        status = 200
        if not path.is_relative_to(root) or not path.is_file() or path.name.startswith(('_', '.')):
            path = root / ('en/404.html' if request_path.startswith('/en/') else '404.html')
            status = 404
        size = path.stat().st_size
        start, end = 0, size - 1
        byte_range = self.headers.get('Range')
        if byte_range and status == 200:
            span = re.fullmatch(r'bytes=([0-9]*)-([0-9]*)', byte_range)
            if span and (span[1] or span[2]):
                if span[1]:
                    start = int(span[1])
                    end = min(end, int(span[2])) if span[2] else end
                else:
                    start = max(0, size - int(span[2]))
                if start > end:
                    self.send_response(416)
                    self.send_header('Content-Range', f'bytes */{size}')
                    self.end_headers()
                    return
                status = 206
        mime = mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
        text_asset = path.suffix in {'.html', '.css', '.js', '.vtt', '.txt', '.svg'}
        accepted = self.headers.get('Accept-Encoding', '')
        gzip_ok = re.search(r'(?:^|,)\s*gzip(?:\s*;\s*q=(?!0(?:\.0*)?(?:\s*,|\s*$))\d(?:\.\d+)?)?\s*(?:,|$)', accepted)
        encoded = compress(path, path.stat().st_mtime_ns) if text_asset and not byte_range and gzip_ok else None
        self.send_response(status)
        self.send_header('Content-Type', mime)
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Length', str(len(encoded) if encoded is not None else end - start + 1))
        if text_asset:
            self.send_header('Vary', 'Accept-Encoding')
        if encoded is not None:
            self.send_header('Content-Encoding', 'gzip')
        if status == 206:
            self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        headers = {}
        active = False
        for line in (root / '_headers').read_text(encoding='utf-8').splitlines():
            if line.startswith('/'):
                active = line == '/*' or (line == '/assets/*' and request_path.startswith('/assets/'))
            elif active and ':' in line:
                key, value = line.strip().split(':', 1)
                headers[key] = value.strip()
        for key, value in headers.items():
            self.send_header(key, value)
        self.end_headers()
        if not body:
            return
        try:
            if encoded is not None:
                self.wfile.write(encoded)
                return
            with path.open('rb') as stream:
                stream.seek(start)
                remaining = end - start + 1
                while remaining:
                    chunk = stream.read(min(65536, remaining))
                    if not chunk:
                        break
                    self.wfile.write(chunk)
                    remaining -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8080)
    parser.add_argument('--baseline', action='store_true', help='Show the original three-product profile')
    args = parser.parse_args()
    with ThreadingHTTPServer(('127.0.0.1', args.port), Pages) as server:
        server.document_root = ROOT / ('source/baseline' if args.baseline else 'dist')
        print(f'Pratinjau: http://127.0.0.1:{server.server_port}/   English: /en/   Ctrl+C untuk keluar.', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
