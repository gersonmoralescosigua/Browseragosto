import http.server
import ssl
import os


HOST = "localhost"
PORT = 8443

SERVER_DIRECTORY = "test_server"


os.chdir(SERVER_DIRECTORY)


server = http.server.HTTPServer(
    (HOST, PORT),
    http.server.SimpleHTTPRequestHandler
)


context = ssl.SSLContext(
    ssl.PROTOCOL_TLS_SERVER
)

context.load_cert_chain(
    certfile="cert.pem",
    keyfile="key.pem"
)


server.socket = context.wrap_socket(
    server.socket,
    server_side=True
)


print(
    f"[HTTPS SERVER] Servidor iniciado en "
    f"https://{HOST}:{PORT}/"
)

print(
    "[HTTPS SERVER] Esperando conexiones..."
)


server.serve_forever()