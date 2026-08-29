import socket


class TCPConnection:

    def connect(self, host, ip_address, port):

        print("[TCP] Conectando...")
        print(f"[TCP] Host: {host}")
        print(f"[TCP] IP: {ip_address}")
        print(f"[TCP] Puerto: {port}")

        tcp_socket = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        tcp_socket.connect(
            (ip_address, port)
        )

        print("[TCP] Conexión establecida.")

        return tcp_socket