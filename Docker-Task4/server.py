from http.server import SimpleHTTPRequestHandler, HTTPServer

PORT = 8000
print(f"Server is running on port {PORT}...")

server = HTTPServer(("", PORT), SimpleHTTPRequestHandler)
server.serve_forever()
