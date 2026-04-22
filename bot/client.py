import hashlib
import hmac
import time
import urllib.parse

import requests

from .logging_config import logger

BASE_URL = "https://testnet.binancefuture.com"


class BinanceAPIError(Exception):
    def __init__(self, code, message):
        self.code = code
        self.message = message
        super().__init__(f"[{code}] {message}")


class BinanceClient:
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret

        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def get_timestamp(self):
        response = self.session.get("https://testnet.binancefuture.com/fapi/v1/time")
        server_time = response.json()["serverTime"]
        return server_time

    def sign(self, params):
        query_string = urllib.parse.urlencode(params)
        signature = hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()
        return signature

    def add_signature(self, params):
        params["timestamp"] = self.get_timestamp()
        params["recvWindow"] = 5000
        params["signature"] = self.sign(params)
        return params

    def send_request(self, method, path, params):
        url = BASE_URL + path
        params = self.add_signature(params)

        logger.debug(f"Request: {method} {path} | params: {params}")

        try:
            response = self.session.request(method, url, params=params, timeout=10)
        except requests.exceptions.ConnectionError:
            raise ConnectionError("Could not connect to Binance. Check your internet.")
        except requests.exceptions.Timeout:
            raise TimeoutError("Request timed out. Try again.")

        logger.debug(f"Response: {response.status_code} | {response.text[:500]}")

        data = response.json()

        if not response.ok:
            code = data.get("code", -1)
            message = data.get("msg", "Unknown error")
            raise BinanceAPIError(code, message)

        return data

    def place_order(self, params):
        return self.send_request("POST", "/fapi/v1/order", params)
