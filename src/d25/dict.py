dict1 = { x: x * x for x in range(1, 10)}
print(dict1) 
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81}

# 将列表中各字符串值为键，各字符串长度为值，组成键值对
# list2 = ['hello', 'world', 'vue', 'react']
# dict2 = { key: len(key) for key in list2 }
# print(dict2)

list3_1 = ['hello', 'frontend', 'backend']
list3_2 = ['world', 'react', 'python', 'mysql', 'docker']
dict3 = { key: value for key, value in zip(list3_1, list3_2) }
print(dict3)

# zip() 会依次将两个列表中相同位置的元素配对

set1 = { x for x in 'sidjfksdjf'} 
print(set1)