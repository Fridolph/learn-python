tup1 = (x for x in range(1, 10))
print(tup1) 
# <generator object <genexpr> at 0x103b59a80>
# 推导式前不加 tuple 返回的是生成器对象

tup2 = tuple(x for x in range(1, 10))
print(tup2)
# 使用 tuple() 函数，可以直接将生成器对象转换为元组
# (1, 2, 3, 4, 5, 6, 7, 8, 9)