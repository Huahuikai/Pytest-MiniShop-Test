"""
【配置层】全局登录 保存token
"""

import pytest, requests,os
from api.order_api import OrderApi
from utils.db_util import DBUtil
from utils.yaml_util import read_yaml

# 没有通过auto=true 需要在用例使用时指定方法名 因为需要得到返回值 headers
@pytest.fixture(scope="session")
def get_global_token(global_yaml):

    target_url = global_yaml['host']
    print(f"\n\nurl:{target_url}")

    print("\n\n====== [安全中心] 正在连接服务器进行身份认证 ======")
    url = f"{target_url}/uuid"
    res = requests.get(url=url)
    token = res.json()["uuid"]
    print(f"====== [安全中心] 认证通过，颁发令牌: {token} ======")

    # 获取token后组装headers
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    return headers

# xxx 在conftest中定义 如果在api层直接定义会导致依赖问题
@pytest.fixture(scope="class")
def order_api(global_yaml):
    # 通过夹具 直接返回api层类的实例对象 用来调用类的api方法实现用例的测试
    return OrderApi(global_yaml)

@pytest.fixture(scope='class')
def db(global_yaml):
    db_confg = global_yaml["db"]
    db = DBUtil(db_confg)
    yield db
    db.close()

# Todo 将host和db的获取通过夹具实现 当作参数给用例使用 不需要每次都通过os.path...调用read_yaml方法
@pytest.fixture(scope='session')
def global_yaml():
    root_path = os.path.dirname(os.path.abspath(__file__))
    target_path = os.path.join(root_path, "config", "config.yaml")
    load_yaml = read_yaml(target_path)

    return load_yaml

if __name__ == "__main__":
    pass
    # print(global_yaml())