'''
    核心测试用例
'''

import pytest,requests


class TestShopFlow:

    order_id = None

    # def setup_class(self):
        # self.api = OrderApi()

    # XXX fixture 只能注入测试函数 / fixture，不能注入 pytest 生命周期钩子
    # xxx teardown_class只允许一个参数 那就是类本身
    # def teardown_class(self,db):
        # 所有用例跑完 关闭数据库连接
        # db.close()
    
    def test_create_order(self,get_global_token,order_api,db):
        print('\n正在创建订单')
        order_data = {
            'goods_name': 'MEIZU20',
            'price': 2999,
            'count': 2
        }
        # 调用已封装好的接口层的pai 直接发送请求
        res = order_api.create_order(order_data,get_global_token)

        # 打印查看回声数据
        print(f"服务器响应：{res.json()['json']}")

        # 进行断言 判断订单是否创建成功
        assert res.status_code == 200
        # assert res.json()['json']['goods_name'] == 'MEIZU20'

        # 关键步骤】提取订单号 (这里我们假设 httpbin 返回的 origin 字段就是订单号，mock一下)
        # 实际工作中，应该提取 res.json()['id']        
        TestShopFlow.order_id = res.json()['origin']
        print(f">>[Step 1] 订单创建成功 订单ID为: {TestShopFlow.order_id}")

        # tag 数据库调用 订单写入
        # info 模拟服务器写入数据库 因为httpbin不会写入 手动插入
        print(">>[Step 2］（模拟）服务器正在处理..．写入数据库...")
        create_order_sql = "INSERT INTO t_order(order_id,goods_name,price,count,status) VALUES (%s,%s,%s,%s,%s) "
        db.execute(create_order_sql,(TestShopFlow.order_id,order_data['goods_name'],order_data['price'],order_data['count'],0))

        # info 数据库断言 判断是否成功将数据写入数据库 测试的目的
        print(">>[Step 3] 正在查询数据库进行校验")
        # xxx pymysql数据传参 通过%s占位 一般通过元组传参 （x,） 多参数且复杂场景可以用字典 下面进行简单演示
        query_sql = "SELECT * from t_order WHERE order_id = %(id)s"
        query_res = db.select(query_sql,{"id":TestShopFlow.order_id})
        assert query_res is not None
        print('校验完成 订单创建成功')

        print(">>[Step 4] 测试完成 清理测试产生的垃圾数据")
        delete_test_data_sql = "delete from t_order where order_id = %s"
        db.execute(delete_test_data_sql,(TestShopFlow.order_id,))

        # info 验证是否清理干净
        check_sql = "SELECT * from t_order WHERE order_id = %s"
        check_delete = db.select(check_sql,(TestShopFlow.order_id,))
        assert check_delete is None
        print("数据清理完成 测试结束！")


    @pytest.mark.skip
    def test_query_order(self,order_api,get_global_token):
        print('\n正在进行订单查询')

        target_order_id = TestShopFlow.order_id
        res = order_api.query_order(target_order_id,get_global_token)

        print(f"查询结果是{res.json()['args']}")

        assert res.status_code == 200
        assert res.json()['args']['order_id'] == target_order_id
