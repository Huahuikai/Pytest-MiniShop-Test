# run.py
import pytest
import os
import time

if __name__ == '__main__':
    # 1. 运行测试，并将原始数据存入 ./temp 文件夹
    # --clean-alluredir 会在每次运行前清空旧数据
    pytest.main(['-vs', './case', '--alluredir=./temp', '--clean-alluredir'])

    # 2. 只有在测试运行结束后，才生成报告
    # 这里的 time.sleep 不是必须的，但为了防止文件读写冲突，稍微等一下更稳
    time.sleep(1)
    
    # 3. 执行命令行命令：根据 temp 生成 HTML 报告到 report 文件夹
    os.system("allure generate ./temp -o ./report --clean")
    
    print("\n----------------------------------------------------")
    print("报告已生成！通过allure open $path report 查看报告")
    print("----------------------------------------------------")