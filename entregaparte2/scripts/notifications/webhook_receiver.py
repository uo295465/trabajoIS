from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from datetime import datetime


class WebhookHandler(BaseHTTPRequestHandler):

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length)

        try:
            notification = json.loads(data.decode("utf-8"))

            print("\n===== NOTIFICACIÓN RECIBIDA =====")
            print("Fecha:", datetime.now().isoformat())
            print("Estado:", notification.get("status"))

            for alert in notification.get("alerts", []):
                print("Alerta:", alert.get("labels", {}).get("alertname"))
                print("Descripción:", alert.get("annotations", {}).get("description"))

            print("=================================\n")

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")

        except Exception as error:
            print("Error procesando notificación:", error)
            self.send_response(400)
            self.end_headers()


server = HTTPServer(("127.0.0.1", 5001), WebhookHandler)

print("Webhook escuchando en http://127.0.0.1:5001/alerts")

server.serve_forever()
