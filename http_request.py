class HTTPRequestBuilder:

    def build(self, host, resource):

        request = (
            f"GET {resource} HTTP/1.1\r\n"
            f"Host: {host}\r\n"
            f"User-Agent: MiniBrowser-EDU/1.0\r\n"
            f"Accept: text/html,*/*\r\n"
            f"Connection: close\r\n"
            f"\r\n"
        )

        return request