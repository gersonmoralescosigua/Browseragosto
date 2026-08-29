from urllib.parse import urlparse


class ParsedURL:

    def __init__(
        self,
        scheme,
        host,
        port,
        path,
        query
    ):
        self.scheme = scheme
        self.host = host
        self.port = port
        self.path = path
        self.query = query


    @property
    def resource(self):

        if self.query:
            return self.path + "?" + self.query

        return self.path


class URLParser:

    def parse(self, url):

        parsed = urlparse(url)

        scheme = parsed.scheme
        host = parsed.hostname

        port = parsed.port

        if port is None:

            if scheme == "https":
                port = 443

            elif scheme == "http":
                port = 80

        path = parsed.path

        if not path:
            path = "/"

        query = parsed.query

        return ParsedURL(
            scheme,
            host,
            port,
            path,
            query
        )