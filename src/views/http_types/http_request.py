
class HttpRequest:

    def __init__(self, body: dict = None, headers: dict = None, param: dict = None, token_infos: dict = None) -> None:
        self.body = body
        self.headers = headers
        self.params =param
        self.token_infos = token_infos

http_request = HttpRequest(body={ "ola": "Mundo" })
