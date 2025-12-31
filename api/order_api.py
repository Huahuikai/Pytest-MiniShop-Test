"""
封装订单相关的接口
"""

import os
import requests
from utils.yaml_util import read_yaml


class OrderApi:
    """
    订单业务的接口封装类
    """

    # def __init__(self, host="https://httpbin.org"):
    #     self.host = host
    def __init__(self,global_yaml):

        self.target_url = global_yaml["host"]

        print(f"\n__init__url为：{self.target_url}")

    def create_order(self, order_data, headers):
        url = f"{self.target_url}/post"
        # 模拟创建订单 具体数据通过post发送请求 以json格式封装进行body传参
        return requests.post(url=url, json=order_data, headers=headers)

    def query_order(self, order_id, headers):
        url = f"{self.target_url}/get"
        # 模拟查询 将参数通过params传入url路径当中
        params = {"order_id": order_id}
        return requests.get(url=url, params=params, headers=headers)


if __name__ == "__main__":
    order_api = OrderApi()

