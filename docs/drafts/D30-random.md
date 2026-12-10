# random 库

## 一、random 库介绍

`random` 是 Python 标准库中的随机数模块，无需额外安装，可以直接使用：

````python
import random
````

它可以用来生成随机数、随机选择元素、打乱列表等。

需要注意：`random` 生成的是**伪随机数**，适合学习、模拟和普通随机选择；如果涉及密码、验证码等安全场景，应使用 `secrets` 模块。

---

## 二、常用函数

### 1. `random.seed(a)`：设置随机种子

设置种子后，只要随机调用的顺序一致，通常就可以得到相同的结果，方便测试和复现。

````python
import random

random.seed(10)

print(random.randint(1, 100))
print(random.randint(1, 100))
````

多次运行这段代码，输出结果相同。

不手动设置种子时，Python 会自动初始化随机数生成器。

> **注意：**设置固定种子适合测试，但不适合生成安全密码。

---

### 2. `random.random()`：生成随机小数

生成一个范围为 **`0.0 <= 结果 < 1.0`** 的随机小数。

````python
import random

print(random.random())  # 例如：0.5482...
````

包含 `0.0`，不包含 `1.0`。

---

### 3. `random.uniform(a, b)`：生成指定范围的随机小数

````python
import random

price = random.uniform(10, 20)

print(price)           # 例如：15.6328...
print(round(price, 2)) # 保留两位小数
````

`uniform(a, b)` 生成指定范围内的随机浮点数。由于浮点数舍入的原因，结果是否能取到终点 `b` 不能简单地一概而论。

---

### 4. `random.randint(a, b)`：生成指定范围的随机整数

````python
import random

number = random.randint(1, 10)
print(number)  # 可能是 1、2、3……10
````

**两端都包含**，即可以取到 `1`，也可以取到 `10`。

---

### 5. `random.randrange(start, stop, step)`：从指定范围随机取整数

可以把它理解成：从 `range()` 产生的整数范围中，随机选择一个。

````python
import random

print(random.randrange(1, 10))     # 1 到 9 中的随机整数
print(random.randrange(0, 10, 2))  # 0、2、4、6、8 中随机选一个
````

与 `range()` 一样：

- 包含 `start`。
- 不包含 `stop`。
- `step` 可省略，默认是 `1`。

也可以只传一个参数：

````python
print(random.randrange(10))  # 0 到 9
````

---

### 6. `random.getrandbits(k)`：生成指定位数的随机整数

生成一个非负整数，其值可以用最多 `k` 个二进制位表示。

````python
import random

number = random.getrandbits(4)

print(number)       # 0 到 15 之间的随机整数
print(bin(number))  # 例如：0b1010
````

4 个二进制位可以表示 `0` 到 `15`，所以这里的结果在这个范围内。

> 日常业务中不一定常用，先知道它是用来生成随机整数即可。

---

### 7. `random.choice(seq)`：随机选择一个元素

````python
import random

names = ["小明", "小红", "小李"]

winner = random.choice(names)
print(winner)
````

也可以从字符串中选择一个字符：

````python
print(random.choice("Python"))
````

> 传入的序列不能为空，否则会抛出 `IndexError`。

---

### 8. `random.shuffle(seq)`：原地打乱列表

````python
import random

cards = ["A", "2", "3", "4"]

random.shuffle(cards)

print(cards)  # 例如：['3', 'A', '4', '2']
````

**重点：**它直接修改原列表，返回值是 `None`。

````python
result = random.shuffle(cards)

print(result)  # None
print(cards)   # 打乱后的列表
````

因此一般直接调用 `random.shuffle(cards)`，不需要接收返回值。

---

### 9. `random.sample(population, k)`：随机抽取多个元素

从给定序列中随机抽取 `k` 个元素，**不会重复抽取同一个位置的元素**，返回一个新列表。

````python
import random

names = ["小明", "小红", "小李", "小王"]

winners = random.sample(names, 2)

print(winners)  # 例如：['小红', '小王']
print(names)    # 原列表不变
````

如果原列表本身有重复值，结果中的值也可能重复：

````python
numbers = [1, 1, 2]

print(random.sample(numbers, 2))  # 有可能是 [1, 1]
````

`k` 不能大于序列长度，否则会抛出 `ValueError`。

### `choice`、`shuffle`、`sample` 对比

| 函数             | 作用             | 是否修改原列表 |
| ---------------- | ---------------- | -------------- |
| `choice(seq)`    | 随机选择一个元素 | 否             |
| `shuffle(seq)`   | 打乱列表顺序     | 是             |
| `sample(seq, k)` | 随机抽取多个元素 | 否             |

---

## 三、不常用函数

这部分先了解用途即可，日常开发中通常不需要记住所有参数。

### 1. `random.getstate()` 和 `random.setstate(state)`

用于保存和恢复随机数生成器的内部状态。

````python
import random

# 保存当前状态
state = random.getstate()

first = random.randint(1, 100)
print("第一次：", first)

# 恢复到之前保存的状态
random.setstate(state)

second = random.randint(1, 100)
print("恢复后：", second)

print(first == second)  # True
````

恢复状态后，再执行相同的随机调用，可以重新得到相同结果。

---

### 2. 随机分布函数

下面这些函数常用于**统计、数据模拟、科学计算**等场景。它们生成的不只是“指定范围内的随机数”，还会遵循对应的概率分布。

| 函数                                 | 用途                           | 参数简单说明                          |
| ------------------------------------ | ------------------------------ | ------------------------------------- |
| `random.betavariate(alpha, beta)`    | 生成 Beta 分布随机数           | `alpha` 和 `beta` 都必须大于 0        |
| `random.expovariate(lambd)`          | 生成指数分布随机数             | `lambd` 是分布的速率参数              |
| `random.gammavariate(alpha, beta)`   | 生成 Gamma 分布随机数          | `alpha` 和 `beta` 都必须大于 0        |
| `random.gauss(mu, sigma)`            | 生成高斯分布（正态分布）随机数 | `mu` 是均值，`sigma` 是标准差         |
| `random.normalvariate(mu, sigma)`    | 生成正态分布随机数             | 参数含义与 `gauss` 相同               |
| `random.paretovariate(alpha)`        | 生成帕累托分布随机数           | `alpha` 是形状参数                    |
| `random.weibullvariate(alpha, beta)` | 生成 Weibull 分布随机数        | `alpha` 是尺度参数，`beta` 是形状参数 |

例如，模拟一组大致围绕 `170` 波动的数据：

````python
import random

for _ in range(5):
    height = random.gauss(170, 10)
    print(round(height, 2))
````

这里的 `170` 是均值，`10` 是标准差。结果通常靠近 `170`，但并没有被限制在某个固定范围内。

---

## 四、真实案例

### 案例一：生成随机密码字符串

真实密码应使用 `secrets` 模块，而不是 `random`。

````python
import secrets
import string


def generate_password(length=12):
    """生成指定长度的随机密码。"""
    characters = string.ascii_letters + string.digits + "!@#$%"

    return "".join(secrets.choice(characters) for _ in range(length))


password = generate_password(16)
print(password)
````

#### 代码拆解

````python
characters = string.ascii_letters + string.digits + "!@#$%"
````

这里将大小写字母、数字和部分特殊字符组合成一个字符串，作为可选字符。

````python
secrets.choice(characters)
````

从可选字符中安全地随机选择一个字符。

````python
"".join(secrets.choice(characters) for _ in range(length))
````

重复选择 `length` 次，再把结果拼接成字符串。

> `_` 表示这里不需要使用循环变量。
>
> 此示例不保证密码一定同时包含字母、数字和特殊字符；如果有这些规则，需要额外检查或调整生成逻辑。

---

### 案例二：用随机数估算圆周率

可以通过随机撒点的方式估算圆周率，这种方法叫**蒙特卡洛方法**。

思路：

1. 在边长为 `1` 的正方形中随机生成点。
2. 统计落在其中四分之一圆内的点。
3. 用点的比例估算圆周率。

````python
import random


def estimate_pi(count):
    """通过随机撒点估算圆周率。"""
    inside = 0

    for _ in range(count):
        # 随机生成一个点 (x, y)
        x = random.random()
        y = random.random()

        # 判断点是否在四分之一圆内
        if x * x + y * y <= 1:
            inside += 1

    return 4 * inside / count


pi = estimate_pi(100_000)

print("估算的圆周率：", pi)
````

每次运行的结果可能略有不同，例如：

````text
估算的圆周率： 3.1432
````

`100_000` 和 `100000` 是同一个整数，下划线只是为了方便阅读。一般来说，点数越多，估算结果**通常**越接近真实值，但不会保证每次都更准确。

> **小结：**日常优先掌握 `randint()`、`choice()`、`shuffle()` 和 `sample()`；安全随机值使用 `secrets`。