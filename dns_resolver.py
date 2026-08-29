import socket


class DNSResolver:

    def resolve(self, host):

        print(
            f"[DNS] Resolviendo {host}..."
        )

        ip_address = socket.gethostbyname(
            host
        )

        print(
            f"[DNS] Dirección encontrada: {ip_address}"
        )

        return ip_address