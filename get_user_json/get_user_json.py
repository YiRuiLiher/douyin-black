import os
from dotenv import load_dotenv
from urllib.parse import unquote
load_dotenv()

class GetuserJson:

    @property
    def cookie(self):
        return os.getenv('DOUYIN_COOKIE')


    @property
    def uifid(self):
        return os.getenv('DOUYIN_UIFID')

    @property
    def search(self):
        encoded_str = os.getenv('DOUYIN_SEARCH')

        return os.getenv('DOUYIN_SEARCH')

    def __init__(self):
        self.url = "https://www.douyin.com/aweme/v1/web/discover/search/"
        self.headers = {
            'accept': 'application/json, text/plain, */*',
            'accept-language': 'zh-CN,zh;q=0.9',
            'priority': 'u=1, i',
            'referer': 'https://www.douyin.com/search/%s?type=user' % self.search,
            'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
            'uifid': self.uifid,
            'cookie': self.cookies,
        }


    def get_user_json():
        pass
