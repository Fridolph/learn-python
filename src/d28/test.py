import os
import re

def sort_key(name):
    """提取 D 后面的数字，作为排序依据"""
    match = re.match(r"^D([0-9]+)(?:-|$)", name, re.IGNORECASE)
    if match:
        # 匹配到 D数字-... 或 D数字，例如 D3-运算符.md、d28
        return (0, int(match.group(1)), name.casefold())
    # 其他名称排在后面，并按名称排序
    return (1, 0, name.casefold())

def recursion_file_catalogue(path, indent=0, maxi=-1):
    """按字典序递归输出目录结构。

    :param path: str 文件路径
    :param indent: int 首次缩进空格（默认为 0，一般不用改变）
    :param maxi: int 最大展开层数（默认为 -1，表示全部展开）
    :return: 文件目录
    """
    if maxi != 0:
        try:
            lsdir = os.listdir(path)
        except PermissionError:
            # 对于权限不够的目录不作处理
            pass
        else:
            for item in sorted(lsdir, key = sort_key):
                full_path = os.path.join(path, item)

                if os.path.isdir(full_path):
                    print(" " * indent, "+", item)
                    recursion_file_catalogue(full_path, indent + 4, maxi - 1)

                if os.path.isfile(full_path):
                    print(" " * indent, "-", item)


if __name__ == "__main__":
    file_path = r"/Users/fri/Desktop/github/learn-python/docs/drafts"

    print("---按字典序递归输出目录结构---")
    recursion_file_catalogue(file_path, 0, 2)
