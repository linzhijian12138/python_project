# 二、函数、*args、**kwargs
# 写一个函数 accumulate()，接受任意多个数字参数，返回它们的总和。
# 写一个函数 print_info(**kwargs)，遍历关键字参数，按 key: value 格式逐行打印。
# 写一个函数，参数包含必传字符串 name、可选整数 age（默认 18），返回格式化字符串：姓名：xx，年龄：xx。


def accumulate(*args):
    print("===== 写一个函数 accumulate()，接受任意多个数字参数，返回它们的总和。 =====")
    # 普通写法
    # total = 0
    # for num in args:
    #     total += num
    # sum写法
    total = sum(args)
    return total


def print_info(**kwargs):
    print("===== 写一个函数 print_info(**kwargs)，遍历关键字参数，按 key: value 格式逐行打印。 =====")
    # for写法
    # for item in kwargs:
    #     print(item, ":", kwargs[item])
    for key, value in kwargs.items():
        print(f"{key}:{value}")


def three(name: str, age=18):
    print("===== 写一个函数，参数包含必传字符串 name、可选整数 age（默认 18），返回格式化字符串：姓名：xx，年龄：xx。 =====")
    return f"姓名:{name},年龄:{age}"


if __name__ == '__main__':
    print("===== start =====")
    # 写一个函数 accumulate()，接受任意多个数字参数，返回它们的总和。
    # print(accumulate(1, 2, 3, 5))
    # 写一个函数 print_info(**kwargs)，遍历关键字参数，按 key: value 格式逐行打印。
    # print_info(name="张三", age=23, gender="女")
    # 写一个函数，参数包含必传字符串 name、可选整数 age（默认 18），返回格式化字符串：姓名：xx，年龄：xx。
    # print(three(name="李四", age=23))
    print("===== end =====")



