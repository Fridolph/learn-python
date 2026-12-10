def test(num): 
    print("---- 1 ----")

    def test_in(number):
        print("---- 2 -----")
        print(num + number)

    print("---- 3 ----")
    return test_in

ret = test(100)
print("-" * 30)
ret(1)
ret(100)
ret(200)