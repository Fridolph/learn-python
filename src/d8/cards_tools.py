"""
用于保存所有名片功能函数
"""
import cards_input

# 所有名片记录的列表
card_list = []

def show_menu():
    """显示菜单"""
    print("*" * 20)
    print("欢迎使用【菜单管理系统】v1.0")
    print("")
    print("1. 新建名片")
    print("2. 显示全部")
    print("3. 查询名片")
    print("")
    print("0. 退出系统")
    print("*" * 20)

def new_card():
    """新建名片"""
    print("-" * 20)
    print("功能：新建名片")

    # 1. 提示用户一次输入名片信息
    name = input("请输入姓名: ")
    phone = input("请输入电话: ")
    email = input("请输入邮箱: ")
    
    # 2. 将名片信息保存到一个字典
    card_dict = {"name": name,
                 "phone": phone,
                 "email": email}
    
    # 3. 将字典添加到名片列表
    card_list.append(card_dict)
    print(card_list)

    # 4. 提示名片添加完成
    # print("成功添加 %s 的名片" % card_dict["name"]) # 建议用下面 f-string 新语法
    print(f"成功添加 {card_dict["name"]} 的名片")

def show_all():
    """显示全部"""
    print("-" * 20)
    print("功能：显示全部")

    # 判断是否有名片记录
    if len(card_list) == 0:
        print("提示：没有任何名片记录\n\n")
        return

    # 打印表头
    for name in ["姓名", "电话", "邮箱"]:
        print(name, end = "\t\t")
    print("")
    
    # 打印分割线
    print("=" * 20)

    for card_dict in card_list:
        print(
            f"{card_dict["name"]}\t"
            f"{card_dict["phone"]}\t"
            f"{card_dict["email"]}"
        )
    print("-" * 20)


def search_card():
    """搜索名片"""
    print("-" * 20)
    print("功能：搜索名片")

    # 1. 提示要搜索的姓名
    find_name = input("请输入要搜索的姓名: ")

    # 2. 遍历字典
    for card_dict in card_list:
        if card_dict["name"] == find_name:
            print("姓名\t\t\t电话\t\t\t邮箱")
            print("-" * 20)

            print(
                f"{card_dict["name"]}\t\t\t"
                f"{card_dict["phone"]}\t\t\t"
                f"{card_dict["email"]}"
            )
            print("-" * 20)
            deal_card(card_dict)
            break
        else:
            print(f"没有找到 {find_name} 的名片信息")

def deal_card(find_dict):
    """操作搜索到的名片字典\n
    find_dict: 名片字典
    """

    action_str = input("请输入对名片的操作: \n1: 修改\n2: 删除\n0: 返回上级菜单")

    if action_str == "1":
        find_dict["name"] = cards_input.input_card_info(find_dict["name"], "请输入姓名[回车不修改]: ")
        find_dict["phone"] = cards_input.input_card_info(find_dict["phone"], "请输入电话[回车不修改]: ")
        find_dict["phone"] = cards_input.input_card_info(find_dict["email"], "请输入邮箱[回车不修改]: ")

        print(f"{find_dict["name"]} 的名片修改成功")

    elif action_str == "2":
        card_list.remove(find_dict)
        print(f"删除 {find_dict["name"]} 的名片成功")
    