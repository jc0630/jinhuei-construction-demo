#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""本機預覽伺服器（多執行緒，避免同時載多張圖時斷線）。"""
import functools, os, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8077
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
h = functools.partial(SimpleHTTPRequestHandler, directory=root)
print("Serving %s at http://localhost:%d" % (root, PORT), flush=True)
ThreadingHTTPServer(("127.0.0.1", PORT), h).serve_forever()
