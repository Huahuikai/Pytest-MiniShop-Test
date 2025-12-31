import pymysql
import yaml,os
from utils.yaml_util import read_yaml

class DBUtil:
    def __init__(self,db_confg):
        #TODO 实现配置文件或环境变量读取

        self.host = db_confg['host']
        self.user = db_confg['user']
        self.password = db_confg['password']
        self.db_name = db_confg['db_name']
        self.port = db_confg['port']
        self.charset = db_confg['charset']

        try:
            self.connect = pymysql.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.db_name, 
                port=self.port, # port在pymysql中被定义接受int值
                charset=self.charset,
                # 关键：让返回结果变成字典，而不是元组
                cursorclass=pymysql.cursors.DictCursor
            )
            self.cursor = self.connect.cursor()
            print('\n 数据库连接成功！！！')
        except Exception as e:
            print(f"连接失败：{e}")
    
    def select(self,sql,args=None):
        '''
        通用查询模块：用于验证数据是否存在
        '''
        self.cursor.execute(sql,args)
        res = self.cursor.fetchone()
        return res
    
    def execute(self,sql,args=None):
        '''
        通用执行方法：用于增删改（主要是用于 Setup 造数据 或 Teardown 删数据）
        '''
        try:
            self.cursor.execute(sql,args)
            # 增删改操作必须通过commit进行提交 否则数据库不会发生变化
            self.connect.commit()
            print(f">>> SQL执行成功: {sql} | 参数: {args}")
        except Exception as e:
            # 出错就回滚
            self.connect.rollback()
            print(f"发生错误了：{e}")

    def close(self):
        self.cursor.close()
        self.connect.close()
        print("\n\n >>> 数据库连接已关闭")



if __name__ == "__main__":
    db = DBUtil()
    print(db.select("select 1"))
    db.close()