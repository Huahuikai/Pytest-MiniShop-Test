# utils/yaml_util.py (回顾一下，不用重写)
import yaml

def read_yaml(yaml_path):
    with open(yaml_path, mode='r', encoding='utf-8') as f:
        value = yaml.load(f, Loader=yaml.FullLoader)
        return value
    

if __name__ == "__main__":
    target_yaml = r"F:\Learn\python_projects\Pytest_Mini_Shop\config\config.yaml"
    # print(target_yaml)
    res = read_yaml(target_yaml)
    print(f"传入yaml文件解析后的结果是：{res}")