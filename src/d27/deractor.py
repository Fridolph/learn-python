def w1(fn):
    """装饰器函数"""
    print("---正在装饰1---")

    def inner():
        print("---w1验证通过---")
        result = fn()
        result["w1"] = True
        return result
    return inner


def w2(fn):
    """装饰器函数"""
    print("---正在装饰2---")

    def inner():
        print("---w2验证通过---")
        return { "data": fn(), 'w2': True }
    return inner

@w1
@w2
def f1():
    """业务函数"""
    print("---3---")
    return "hello python"

print(f1())