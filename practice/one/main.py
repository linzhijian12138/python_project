# 一、列表 / 字典推导式
# 生成一个列表，包含 1～20 中所有偶数的平方。
# 给定列表 words = ['hello', 'world', 'python', 'ai']，生成一个新列表，只保留长度大于 3 的字符串。
# 给定 nums = [1,2,3,4,5]，用推导式生成字典：key 是数字，value 是该数字的立方。
# 写一个推导式，把嵌套列表 [[1,2],[3,4],[5,6]] 展平成一维列表。

def one():
    print("===== 生成一个列表，包含 1～20 中所有偶数的平方。 =====")
    # 可以用推导式,更加简洁
    # nums = []
    # num = 1
    # while num <= 20:
    #     nums.append(num)
    #     num += 1
    # new_nums = [num ** 2 for num in nums if num % 2 == 0]
    # print(new_nums)

    nums = [num ** 2 for num in range(1, 21) if num % 2 == 0]
    print(nums)


def two():
    print("===== 给定列表 words = ['hello', 'world', 'python', 'ai']，生成一个新列表，只保留长度大于 3 的字符串。 =====")
    words = ['hello', 'world', 'python', 'ai']
    new_words = [word for word in words if len(word) > 3]
    print(new_words)


def three():
    print("===== 给定 nums = [1,2,3,4,5]，用推导式生成字典：key 是数字，value 是该数字的立方。 =====")
    nums = [1, 2, 3, 4, 5]
    new_dict = {num: num ** 3 for num in nums}
    print(new_dict)


def four():
    print("===== 写一个推导式，把嵌套列表 [[1,2],[3,4],[5,6]] 展平成一维列表。 =====")
    num_list = [[1, 2], [3, 4], [5, 6]]
    new_num_list = []
    # 原始方法
    # for item in num_list:
    #     for num in item:
    #         new_num_list.append(num)
    # 推导式
    new_num_list = [num for item in num_list for num in item]

    print(new_num_list)


if __name__ == '__main__':
    print("===== start =====")
    # 生成一个列表，包含 1～20 中所有偶数的平方。
    # one()
    # 给定列表 words = ['hello', 'world', 'python', 'ai']，生成一个新列表，只保留长度大于 3 的字符串。
    # two()
    # 给定 nums = [1,2,3,4,5]，用推导式生成字典：key 是数字，value 是该数字的立方。
    # three()
    # # 写一个推导式，把嵌套列表 [[1,2],[3,4],[5,6]] 展平成一维列表。
    four()

    print("===== end =====")
