def demo_one():
    print("===== 列表推导式 =====")
    nums = [1, 3, 5, 7, 9]
    print(f"原值:{nums}")
    new_nums = []
    for num in nums:
        new_nums.append(num * 2)
    print(f"普通写法:{new_nums}")

    new_nums2 = [num * 3 for num in nums]
    print(f"列表推导式写法:{new_nums2}")

    new_nums3 = [num * 5 for num in nums if num > 5]
    print(f"列表推导式带条件写法,原值大于5的才加入:{new_nums3}")

    new_nums4 = {num: num ** 2 for num in nums}
    print(f"字典推导式带条件写法,可以把列表转为字典:{new_nums4}")


def demo_two(*args, **kwargs):
    print(args) # (1, 2, 3, '张三')
    print(kwargs) # {'age': 24, 'gender': '男'}


if __name__ == '__main__':
    # 列表推导式
    demo_one()
    # 函数进阶
    demo_two(1, 2, 3, "张三", age=24, gender="男")
