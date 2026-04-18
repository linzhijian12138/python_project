# 三、lambda、map、filter、sorted
# 使用 lambda 和 sorted，对列表 persons = [{"name":"Tom","age":23},{"name":"Jerry","age":19}] 按年龄从小到大排序。
# 使用 filter 和 lambda，筛选出列表中大于 10 的数字。
# 使用 map 和 lambda，将列表中所有字符串转为大写。
# 使用 sorted 和 lambda，对列表 nums = [5, 2, 9, 1, 7, 3] 按从大到小排序。
# 使用 filter 和 lambda，筛选出列表 nums = [1,2,3,4,5,6,7,8,9,10] 中所有偶数。
# 使用 map 和 lambda，将列表 nums = [1,2,3,4,5] 中每个数字都乘以 2。
# 使用 sorted 和 lambda，对列表 words = ["apple", "banana", "kiwi", "grape", "watermelon"] 按字符串长度从小到大排序。
# 使用 filter 和 lambda，筛选出列表 words = ["hi", "hello", "a", "python", "ok", "world"] 中长度大于 3 的字符串。


def one():
    print(
        "===== 使用 lambda 和 sorted，对列表 persons = [{\"name\":\"Tom\",\"age\":23},{\"name\":\"Jerry\",\"age\":19}] 按年龄从小到大排序。 =====")
    persons = [
        {"name": "Tom", "age": 23},
        {"name": "Jerry", "age": 19},
        {"name": "Alice", "age": 25},
        {"name": "Bob", "age": 18},
        {"name": "David", "age": 21},
        {"name": "Lucy", "age": 20}
    ]

    new_persons = sorted(persons, key=lambda person: person["age"], reverse=False)
    print(new_persons)


def two():
    print("===== 使用 filter 和 lambda，筛选出列表中大于 10 的数字。 =====")
    nums = [3, 12, 7, 25, 9, 18, 1, 30, 14, 6]
    new_nums = list(filter(lambda num: num > 10, nums))
    # 复习:推导式写法
    # new_nums = [num for num in nums if num > 10]
    print(new_nums)


def three():
    print("===== 使用 map 和 lambda，将列表中所有字符串转为大写。 =====")
    words = ["hello", "world", "python", "java", "ai", "chatgpt", "code", "lambda"]
    new_words = list(map(lambda word: word.upper(), words))
    # 复习:推导式写法
    # new_words = [word.upper() for word in words]
    print(new_words)


def four():
    print("===== 使用 sorted 和 lambda，对列表 nums = [5, 2, 9, 1, 7, 3] 按从大到小排序。 =====")
    nums = [5, 2, 9, 1, 7, 3]
    new_nums = sorted(nums, key=lambda num: num, reverse=True)
    print(new_nums)


def five():
    print("===== 使用 filter 和 lambda，筛选出列表 nums = [1,2,3,4,5,6,7,8,9,10] 中所有偶数。 =====")
    nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    new_nums = list(filter(lambda num: num % 2 == 0, nums))
    print(new_nums)


def six():
    print("===== 使用 map 和 lambda，将列表 nums = [1,2,3,4,5] 中每个数字都乘以 2。 =====")
    nums = [1, 2, 3, 4, 5]
    new_nums = list(map(lambda num: num * 2, nums))
    print(new_nums)


def seven():
    print(
        "===== 使用 sorted 和 lambda，对列表 words = [\"apple\", \"banana\", \"kiwi\", \"grape\", \"watermelon\"] 按字符串长度从小到大排序。 =====")
    words = ["apple", "banana", "kiwi", "grape", "watermelon"]
    new_words = sorted(words, key=lambda word: len(word))
    print(new_words)


def eight():
    print(
        "===== 使用 filter 和 lambda，筛选出列表 words = [\"hi\", \"hello\", \"a\", \"python\", \"ok\", \"world\"] 中长度大于 3 的字符串。 =====")
    words = ["hi", "hello", "a", "python", "ok", "world"]
    new_words = list(filter(lambda word: len(word) > 3, words))
    print(new_words)


if __name__ == '__main__':
    print("===== start =====")
    # 使用 lambda 和 sorted，对列表 persons = [{"name":"Tom","age":23},{"name":"Jerry","age":19}] 按年龄从小到大排序。
    # one()
    # 使用 filter 和 lambda，筛选出列表中大于 10 的数字。
    # two()
    # 使用 map 和 lambda，将列表中所有字符串转为大写。
    # three()
    # 使用 sorted 和 lambda，对列表 nums = [5, 2, 9, 1, 7, 3] 按从大到小排序。
    # four()
    # 使用 filter 和 lambda，筛选出列表 nums = [1,2,3,4,5,6,7,8,9,10] 中所有偶数。
    # five()
    # 使用 map 和 lambda，将列表 nums = [1,2,3,4,5] 中每个数字都乘以 2。
    # six()
    # 使用 sorted 和 lambda，对列表 words = ["apple", "banana", "kiwi", "grape", "watermelon"] 按字符串长度从小到大排序。
    # seven()
    # 使用 filter 和 lambda，筛选出列表 words = ["hi", "hello", "a", "python", "ok", "world"] 中长度大于 3 的字符串。
    eight()
    print("===== end =====")
