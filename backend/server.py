from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from models import *

class Handler(BaseHTTPRequestHandler):

    def do_OPTIONS(self):
          self.send_response(200)
          self.send_header('Access-Control-Allow-Origin', '*')
          self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
          self.send_header('Access-Control-Allow-Headers', 'Content-Type')
          self.end_headers()

    def do_GET(self):
        if self.path == "/students":
            students = get_students()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            self.wfile.write(json.dumps(students).encode())

    def do_POST(self):
        if self.path == "/students":
            length = int(self.headers['Content-Length'])
            body = json.loads(self.rfile.read(length))
            create_student(body['nome'], body['idade'], body['curso'])
            self.send_response(201)
            self.end_headers()

    def do_PUT(self):
        if self.path.startswith("/students/"):
            id = int(self.path.split("/")[-1])
            length = int(self.headers['Content-Length'])
            body = json.loads(self.rfile.read(length))
            update_student(id, body['nome'], body['idade'], body['curso'])
            self.send_response(200)
            self.end_headers()

    def do_DELETE(self):
        if self.path.startswith("/students/"):
            id = int(self.path.split("/")[-1])
            delete_student(id)
            self.send_response(200)
            self.end_headers()


server = HTTPServer(('0.0.0.0', 8000), Handler)
print("Servidor rodando na porta 8000...")
server.serve_forever()