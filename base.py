# 函数
from urllib import response


def def_demo(name: str, num1: int, num2: int):
    print("===== 函数 =====")
    print(f'你好,{name},{num1} x {num2} = {num1 * num2}')


# 字符串
def str_demo(msg: str):
    print("===== 字符串 =====")
    print(msg)
    print(type(msg))


# 字段
def dict_demo():
    print("===== 字典 =====")
    user = {
        "id": 1,
        "name": "张三",
        "age": 24
    }
    print(user)
    print(type(user))


# 列表
def list_demo():
    print("===== 列表 =====")
    user_list = [
        {"id": 1, "name": "张三", "age": 24},
        {"id": 2, "name": "李四", "age": 19},
        {"id": 3, "name": "王五", "age": 38},
    ]
    print(user_list)
    print(type(user_list))


# 判断
def if_demo(score: int):
    print("===== 判断 =====")
    if score > 90:
        print(f"{score}分,可以,牛逼")
    elif score > 75:
        print(f"{score}分,还需努力")
    elif score > 60:
        print(f"{score}分,好歹及格了")
    else:
        print(f"{score}分,回家吧孩子")


# 循环
def loop_demo():
    print("===== 循环 =====")
    user_list = [
        {"id": 1, "name": "张三", "age": 24},
        {"id": 2, "name": "李四", "age": 19},
        {"id": 3, "name": "王五", "age": 38},
    ]
    for user in user_list:
        # print(user.name) 报错
        print(user["name"], user["age"])

    count = 0
    while count < 10:
        print(f"{count}")
        count += 1


# 异常捕获
def try_demo():
    print("===== 异常捕获 =====")
    try:
        result = "OK"
        print(1 / 0)  # 模拟报错
        return result
    except Exception as e:
        print(f"{str(e)}")
        return None
    finally:
        print("最终执行")


# 类
class User:
    print("===== 类 =====")
    def __init__(self, name: str, age: int, gender: str):
        self.name = name
        self.age = age
        self.gener = gender

    def sayHello(self):
        print(self.name)


if __name__ == '__main__':
    # 函数
    def_demo("彪哥", 2, 3)
    # 字符串
    str_demo(msg="这是一个字符串")
    # 字典
    dict_demo()
    # 列表
    list_demo()
    # 判断
    if_demo(39)
    # 循环
    loop_demo()
    # 异常捕获
    print(try_demo())
    # 类
    user = User("张三", 24, "男")
    print(user.name)
