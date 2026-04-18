# 四、生成器、迭代器、可迭代对象
# 写一个生成器函数，每次返回一个斐波那契数列项，无限生成（不要求退出，能用 next 取即可）。
# 写一个简单生成器，依次返回 1 到 10，但只返回奇数。
# 自己实现一个可迭代类，遍历 [10,20,30,40] 这四个数字。
# 写一个生成器，依次返回列表 [2,4,6,8,10] 中的每个元素。
# 写一个生成器表达式，生成 1 到 20 中所有偶数。
# 自己实现一个迭代器类，遍历字符串 "python" 中的每个字符。
# 写一个生成器函数，依次返回 1 到 5 的平方。
# 写一个可迭代类，遍历字典 {"name":"Tom","age":23} 的 key。


def one():
    print("===== 写一个生成器函数，每次返回一个斐波那契数列项，无限生成（不要求退出，能用 next 取即可）。 =====")
    x, y = 0, 1
    while True:
        yield x
        x, y = y, x + y


def two():
    print("===== 写一个简单生成器，依次返回 1 到 10，但只返回奇数。 =====")
    for i in range(1, 11):
        if i % 2 != 0:
            yield i


class MyIterable:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        result = self.data[self.index]
        self.index += 1
        return result


def three():
    print("===== 自己实现一个可迭代类，遍历 [10,20,30,40] 这四个数字。 =====")
    my_list = MyIterable([10, 20, 30, 40])
    for num in my_list:
        print(num)


def four():
    print("===== 写一个生成器，依次返回列表 [2,4,6,8,10] 中的每个元素。 =====")
    yield from [2, 4, 6, 8, 10]


def five():
    print("===== 写一个生成器表达式，生成 1 到 20 中所有偶数。 =====")
    yield from [num for num in range(1, 21) if num % 2 == 0]


class StrIterable:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        value = self.data[self.index]
        self.index += 1
        return value


def six():
    print("===== 自己实现一个迭代器类，遍历字符串 \"python\" 中的每个字符。 =====")
    data = StrIterable("python")
    for item in data:
        print(item)


def seven():
    print("===== 写一个生成器函数，依次返回 1 到 5 的平方。 =====")
    for num in range(1, 6):
        yield num ** 2


class DicIterable:
    def __init__(self, data):
        self.data = list(data)
        self.index = 0

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        value = self.data[self.index]
        self.index += 1
        return value


def eight():
    print("===== 写一个可迭代类，遍历字典 {\"name\":\"Tom\",\"age\":23} 的 key。 =====")
    user = {"name": "Tom", "age": 23}
    user_iterable = DicIterable(user)
    for item in user_iterable:
        print(item)
    return None

if __name__ == '__main__':
    print("===== start =====")
    # 写一个生成器函数，每次返回一个斐波那契数列项，无限生成（不要求退出，能用 next 取即可）。
    # gen = one()
    # for _ in range(10):
    #     print(next(gen))

    # 写一个简单生成器，依次返回 1 到 10，但只返回奇数。
    # gen = two()
    # while True:
    #     try:
    #         print(next(gen))
    #     except StopIteration:
    #         break

    # 自己实现一个可迭代类，遍历 [10,20,30,40] 这四个数字。
    # three()

    # 写一个生成器，依次返回列表 [2,4,6,8,10] 中的每个元素。
    # gen = four()
    # while True:
    #     try:
    #         print(next(gen))
    #     except StopIteration:
    #         break

    # 写一个生成器表达式，生成 1 到 20 中所有偶数。
    # gen = five()
    # while True:
    #     try:
    #         print(next(gen))
    #     except StopIteration:
    #         break

    # 自己实现一个迭代器类，遍历字符串 "python" 中的每个字符。
    # six()

    # 写一个生成器函数，依次返回 1 到 5 的平方。
    # gen = seven()
    # while True:
    #     try:
    #         print(next(gen))
    #     except StopIteration:
    #         break

    # 写一个可迭代类，遍历字典 {"name":"Tom","age":23} 的 key。
    # eight()

    print("===== end =====")
