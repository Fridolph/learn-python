import math

# print(math.round(3.14159, 2))

# print(math.fmod(2012, 12)) 
num = 2012.233
xiaoshu, zhengshu = math.modf(num)
print(f"{num} 的小数部分是: {xiaoshu:.4f}, 整数部分是: {zhengshu:.0f}") 