import http.server
import socketserver
import json
import ssl
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8001

class MockHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"status": "healthy"}
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {
                "service": "mock-service-1",
                "port": PORT,
                "message": "Hello from Mock Service 1 (mTLS)"
            }
            self.wfile.write(json.dumps(response).encode())
    
    def do_POST(self):
        self.do_GET()
    
    def log_message(self, format, *args):
        print(f"[Mock Service 1] {args[0]}")

if __name__ == "__main__":
    httpd = socketserver.TCPServer(("", PORT), MockHandler)
    
    # Wrap with SSL/TLS
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain('/certs/server.crt', '/certs/server.key')
    context.verify_mode = ssl.CERT_REQUIRED
    context.load_verify_locations('/certs/ca.crt')
    
    httpd.socket = context.wrap_socket(httpd.socket, server_side=True)
    print(f"Mock Service 1 running on port {PORT} with mTLS")
    httpd.serve_forever()
