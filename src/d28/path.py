import os 

# # 返回指定目录下的所有文件和目录名
# # pathdir = os.listdir('/Users/fri/Desktop/github/learn-python/src')
# # print(pathdir)

# # 创建一个目录，只创建一个目录文件
# # os.mkdir("/Users/fri/Desktop/github/learn-python/src/d29")
# # ['d10', 'd13', 'd14', 'd16', 'd21', 'd25', 'd27', 'd28', 'd29', 'd8', 'd9']

# path = "/Users/fri/Desktop/github/learn-python/src"
# my_dirs = os.listdir(path)
# ret_list = sorted(my_dirs, key = lambda name: int(name[1:]))

# print(ret_list)
# # 用我们之前学过的重新写下这个排序逻辑
# # ['d8', 'd9', 'd10', 'd13', 'd14', 'd16', 'd21', 'd25', 'd27', 'd28', 'd29']

# 删除空目录，若目录中有文件则无法删除
# rm_dir = "/Users/fri/Desktop/github/learn-python/src/d29"
# os.rmdir(rm_dir)

# 删除 path 指定的文件，不能删除文件夹
# rm_file_name = "/Users/fri/Desktop/github/learn-python/src/d28/test.md"
# os.remove(rm_file_name)

# 可以生成多层递归目录，如果目录全部存在，则创建目录失败
# os.makedirs(r"/Users/fri/Desktop/github/learn-python/src/d28/test/a/b/c")

# 可以删除多层递归的空目录，若目录有文件则无法删除
# os.removedirs(r"/Users/fri/Desktop/github/learn-python/src/d")

# 切换当前的工作路径
print(os.getcwd())
os.chdir(r"/Users/fri/Desktop/github/learn-python/src/d28")

print(os.getcwd())