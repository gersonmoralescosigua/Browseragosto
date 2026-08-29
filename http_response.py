class HTTPResponse:

    def __init__(
        self,
        version,
        status,
        reason,
        headers,
        body
    ):
        self.version = version
        self.status = status
        self.reason = reason
        self.headers = headers
        self.body = body