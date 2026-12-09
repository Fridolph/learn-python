# l1 = [x for x in range(1, 10)]

# l1 =  [x + 1 for x in range(1, 10)]
# print(f"l1 的结果是{l1}")

# 求列表中元素乘10后的值
# l2 = [x * 10 for x in range(1, 10)]
# print(f"l2 的结果是{l2}") # l2 的结果是[10, 20, 30, 40, 50, 60, 70, 80, 90]

"""一般模式：包含判断和筛选"""
# 求整数1-9中的偶数
# l3 = [x for x in range(1, 10) if x % 2 == 0]
# print(f"l3 的结果是{l3}") # l3 的结果是[2, 4, 6, 8]

# 加上运算公式
# 求列表中偶数元素乘10 后的值
# l4 = [x * 10 for x in range(1, 10) if x % 2 == 0]

# 求列表中所有奇数元素的平方
# l5 = [x * x for x in range(1, 10) if x % 2 != 0]
# print(f"l5 的结果是{l5}") # l5 的结果是[1, 9, 25, 49, 81]

"""变态模式：包含循环嵌套和条件筛选"""

# 取出偶数
# list1 = [ [1,2,3], [4,5,6], [7,8,9] ]
# list2 = [x for y in list1 for x in y if x % 2 == 0]
# print(list2) # [2, 4, 6, 8]

# 遍历字符串: 单遍历取单个字符
# l_str1 = [x for x in 'helloworld']
# print(l_str1) # ['h', 'e', 'l', 'l', 'o', 'w', 'o', 'r', 'l', 'd']

# 双遍历字符相加
# l_str2 = [x + y for x in 'hello' for y in 'world']
# l_str2 = [x + y for x in 'yk' for y in 'fys']
# print(l_str2) # ['yf', 'yy', 'ys', 'kf', 'ky', 'ks']