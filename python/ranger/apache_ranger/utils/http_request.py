import requests, json
from conf.logging_config import logger


class HttpRequest(object):
    def __init__(self, url, type, header, data=None, params=None) -> None:
        self.url = url
        self.type = type
        self.header = header
        self.data = data
        self.params = params 

    def request(self):

        logger.info(f"Sending a {self.type} request for {self.url}")
        response = requests.request(
            self.type, self.url, headers=self.header, params=self.params, data=self.data
        )

        return response
