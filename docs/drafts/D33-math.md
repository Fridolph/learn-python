# Python 数学计算：`math` 与 `decimal`

Python 标准库中的 `math` 和 `decimal` 都可以用于数值计算，但侧重点不同：

| 模块      | 主要用途                                             |
| --------- | ---------------------------------------------------- |
| `math`    | 数学常数、取整、开方、阶乘等常见数学运算             |
| `decimal` | 需要精确控制十进制精度和舍入方式的计算，例如金额计算 |

这两个模块都是标准库，**无需额外安装**。

---

# 一、`math` 模块

使用前先导入：

````python
import math
````

## 1. 数学常数

`math` 模块提供了一些常用的数学常数：

````python
import math

print(math.pi)   # 圆周率：3.141592653589793
print(math.e)    # 自然常数：2.718281828459045
print(math.tau)  # 2π：6.283185307179586
print(math.inf)  # 正无穷
print(math.nan)  # NaN，表示“不是一个数字”
````

例如，计算半径为 `3` 的圆面积：

````python
import math

radius = 3
area = math.pi * radius ** 2

print(area)  # 28.274333882308138
````

> `math.pi` 等常数是浮点数近似值，并不是无限精度的精确值。

---

## 2. 常用函数

### 2.1 `math.ceil()`：向上取整

返回**大于或等于**原数的最小整数。

````python
import math

print(math.ceil(3.2))   # 4
print(math.ceil(3.8))   # 4
print(math.ceil(-3.2))  # -3
````

“向上”指向数轴上的更大值，不是简单地让绝对值变大。

---

### 2.2 `math.floor()`：向下取整

返回**小于或等于**原数的最大整数。

````python
import math

print(math.floor(3.2))   # 3
print(math.floor(3.8))   # 3
print(math.floor(-3.2))  # -4
````

与 `ceil()` 对比：

| 数值   | `math.ceil()` | `math.floor()` |
| ------ | ------------: | -------------: |
| `3.2`  |           `4` |            `3` |
| `-3.2` |          `-3` |           `-4` |

---

### 2.3 `round()`：四舍五入？

`round()` 是 Python 的**内置函数**，不属于 `math` 模块。

````python
print(round(3.2))       # 3
print(round(3.8))       # 4
print(round(3.14159, 2))  # 3.14，保留两位小数
````

但需要注意，Python 默认采用的规则不能简单理解为“逢 5 进 1”。当结果**恰好处于两个可选值的中间**时，会选择末位为偶数的结果：

````python
print(round(2.5))  # 2
print(round(3.5))  # 4
````

此外，浮点数本身可能存在表示误差：

````python
print(round(2.675, 2))  # 2.67
````

如果金额计算需要明确采用“逢 5 进 1”等规则，可以使用后面的 `decimal` 模块。

---

### 2.4 `math.fabs()` 和 `abs()`：绝对值

````python
import math

print(math.fabs(-10))   # 10.0
print(abs(-10))         # 10

print(math.fabs(-3.5))  # 3.5
print(abs(-3.5))        # 3.5
````

区别：

- `math.fabs()` 属于 `math` 模块，返回浮点数。
- `abs()` 是内置函数，不需要导入；对于整数，通常返回整数。

日常求绝对值，一般直接使用 `abs()` 即可。

---

### 2.5 `math.fmod(x, y)`：计算浮点数余数

````python
import math

print(math.fmod(7, 3))     # 1.0
print(math.fmod(7.5, 2))   # 1.5
print(math.fmod(-7, 3))    # -1.0
````

它与 `%` 都能计算余数，但**处理负数时结果可能不同**：

````python
import math

print(math.fmod(-7, 3))  # -1.0
print(-7 % 3)            # 2
````

简单记忆：

- `math.fmod(x, y)` 的结果符号跟随 `x`。
- `x % y` 的结果符号跟随 `y`。

> 日常整数运算通常使用 `%`。`fmod()` 是针对浮点数余数的函数，并不能消除浮点数本身的表示误差。

---

### 2.6 `math.pow()`：幂运算

````python
import math

print(math.pow(2, 3))  # 8.0
````

也可以使用 Python 的 `**` 运算符：

````python
print(2 ** 3)  # 8
````

主要区别：

- `math.pow()` 会将参数转换为浮点数，返回浮点数。
- `**` 在整数幂等场景下可以保留整数结果。

````python
import math

print(type(math.pow(2, 3)))  # <class 'float'>
print(type(2 ** 3))          # <class 'int'>
````

日常幂运算通常直接使用 `**`，更简洁。

---

### 2.7 `math.sqrt()`：平方根

````python
import math

print(math.sqrt(9))   # 3.0
print(math.sqrt(2))   # 1.4142135623730951
````

`math.sqrt()` 接收的实数不能小于 `0`，否则会抛出 `ValueError`：

````python
import math

# math.sqrt(-1)  # ValueError
````

如果需要计算负数的平方根，可以了解专门处理复数的 `cmath` 模块。

---

### 2.8 `math.fsum()` 和 `sum()`：求和

````python
import math

numbers = [1, 2, 3, 4]

print(sum(numbers))        # 10
print(math.fsum(numbers))  # 10.0
````

区别：

- `sum()` 是内置函数，日常求和通常使用它。
- `math.fsum()` 属于 `math` 模块，会更仔细地处理浮点数求和中的精度损失，返回浮点数。

例如：

````python
import math

numbers = [1e16, 1, -1e16]

print(sum(numbers))        # 0.0
print(math.fsum(numbers))  # 1.0
````

其中 `1e16` 表示 `10` 的 `16` 次方。由于浮点数精度有限，普通求和过程中可能丢失较小的数值。

> `fsum()` 能改善浮点数求和的精度，但它仍然返回浮点数；金额计算通常应考虑 `Decimal`。

---

### 2.9 `math.modf()`：拆分小数部分和整数部分

````python
import math

fraction, integer = math.modf(3.75)

print(fraction)  # 0.75
print(integer)   # 3.0
````

它返回一个元组：

````text
(小数部分, 整数部分)
````

负数也保留符号：

````python
print(math.modf(-3.75))  # (-0.75, -3.0)
````

---

### 2.10 `math.trunc()`：截去小数部分

````python
import math

print(math.trunc(3.9))   # 3
print(math.trunc(-3.9))  # -3
````

`trunc()` 是**向零的方向截断**，不是向下取整。

与 `floor()` 对比：

````python
import math

print(math.trunc(-3.9))  # -3
print(math.floor(-3.9))  # -4
````

---

### 2.11 `math.copysign(x, y)`：复制符号

返回一个浮点数：数值大小来自 `x`，符号来自 `y`。

````python
import math

print(math.copysign(5, -1))   # -5.0
print(math.copysign(-5, 1))   # 5.0
print(math.copysign(3.2, -8)) # -3.2
````

---

### 2.12 `math.factorial(x)`：阶乘

阶乘是从 `1` 到指定正整数的连续乘积。

例如，`5` 的阶乘是 `5 × 4 × 3 × 2 × 1`：

````python
import math

print(math.factorial(5))  # 120
print(math.factorial(0))  # 1
````

参数需要是**非负整数**：

````python
# math.factorial(-1)  # ValueError
# math.factorial(3.0) # TypeError，即使 3.0 的值看起来是整数
````

---

### 2.13 `math.gcd(x, y)`：最大公约数

最大公约数是能够同时整除多个整数的最大正整数。

````python
import math

print(math.gcd(12, 18))     # 6
print(math.gcd(24, 36))     # 12
print(math.gcd(12, 18, 30)) # 6
````

例如，`12` 和 `18` 都能被 `6` 整除，而且不存在更大的公约数，所以结果是 `6`。

---

## 3. 常用函数小结

| 函数          | 作用                   | 是否属于 `math` |
| ------------- | ---------------------- | --------------- |
| `ceil()`      | 向上取整               | 是              |
| `floor()`     | 向下取整               | 是              |
| `trunc()`     | 截去小数部分，向零取整 | 是              |
| `round()`     | 按指定精度舍入         | 否，内置函数    |
| `fabs()`      | 求绝对值，返回浮点数   | 是              |
| `abs()`       | 求绝对值               | 否，内置函数    |
| `fmod()`      | 计算浮点数余数         | 是              |
| `pow()`       | 幂运算，返回浮点数     | 是              |
| `sqrt()`      | 平方根                 | 是              |
| `fsum()`      | 更精确地进行浮点数求和 | 是              |
| `sum()`       | 求和                   | 否，内置函数    |
| `modf()`      | 拆分小数部分和整数部分 | 是              |
| `copysign()`  | 复制符号               | 是              |
| `factorial()` | 阶乘                   | 是              |
| `gcd()`       | 最大公约数             | 是              |

---

# 二、`decimal` 模块

`decimal` 模块提供 `Decimal` 类型，用于进行**十进制计算**，并支持控制精度和舍入方式。

````python
from decimal import Decimal
````

---

## 1. 什么时候使用 `decimal`？

Python 的 `float` 使用二进制表示小数，有些十进制小数无法被精确表示：

````python
print(0.1 + 0.2)  # 0.30000000000000004
````

如果需要按十进制规则进行计算，例如：

- 商品价格。
- 订单金额。
- 账单和余额。
- 需要明确舍入规则的计算。

就可以考虑使用 `Decimal`：

````python
from decimal import Decimal

price = Decimal("0.1") + Decimal("0.2")

print(price)  # 0.3
````

> `Decimal` 适合十进制计算，但不代表所有运算都能无限精确：例如除以 `3` 时，结果仍受当前精度设置影响。

---

## 2. 创建 `Decimal` 对象

### 推荐：使用字符串创建

````python
from decimal import Decimal

price = Decimal("19.99")
count = Decimal("2")

print(price)  # 19.99
print(count)  # 2
````

整数也可以直接传入：

````python
amount = Decimal(10)

print(amount)  # 10
````

### 注意：避免直接传入浮点数

````python
from decimal import Decimal

print(Decimal("0.1"))
# 0.1

print(Decimal(0.1))
# 0.1000000000000000055511151231257827021181583404541015625
````

原因是：`0.1` 作为 `float` 时已经带有二进制表示误差，`Decimal(0.1)` 会把这个浮点数的实际值转换过来。

因此，处理金额时通常使用：

````python
Decimal("0.1")
````

而不是：

````python
Decimal(0.1)
````

---

## 3. 基本运算

````python
from decimal import Decimal

price = Decimal("19.99")
quantity = 3

total = price * quantity

print(total)  # 59.97
````

`Decimal` 可以和整数进行常见算术运算，但一般不能直接和 `float` 相加：

````python
from decimal import Decimal

price = Decimal("19.99")

# price + 0.1  # TypeError
print(price + Decimal("0.1"))  # 20.09
````

---

## 4. 保留小数位：`quantize()`

金额展示或结算时，经常需要保留两位小数。可以使用 `quantize()` 并明确指定舍入规则。

````python
from decimal import Decimal, ROUND_HALF_UP

price = Decimal("19.995")

result = price.quantize(
    Decimal("0.01"),
    rounding=ROUND_HALF_UP,
)

print(result)  # 20.00
````

这里：

- `Decimal("0.01")` 表示结果保留到小数点后两位。
- `ROUND_HALF_UP` 表示这里采用常见的“逢 5 进 1”舍入规则。

与前面 `round()` 的默认规则对比：

````python
from decimal import Decimal, ROUND_HALF_UP

print(round(2.5))  # 2

print(
    Decimal("2.5").quantize(
        Decimal("1"),
        rounding=ROUND_HALF_UP,
    )
)  # 3
````

> 实际金额计算应以业务规则为准：何时舍入、保留几位、采用哪种规则，都可能影响最终结果。

---

## 5. 精度设置

`Decimal` 的运算精度可以通过上下文控制。例如：

````python
from decimal import Decimal, localcontext

with localcontext() as ctx:
    ctx.prec = 6

    result = Decimal("1") / Decimal("3")
    print(result)  # 0.333333
````

这里的 `prec = 6` 表示运算结果使用 **6 位有效数字**，不是固定保留 6 位小数。

`localcontext()` 的设置只在 `with` 代码块内生效，离开后会恢复原来的上下文。

> 日常金额处理时，可以先重点掌握：**使用字符串创建 `Decimal`，并用 `quantize()` 明确舍入规则**。

---

# 三、综合案例：计算订单金额

假设商品单价为 `19.99` 元，购买 `3` 件，享受 `95` 折，最后保留两位小数。

````python
from decimal import Decimal, ROUND_HALF_UP


def calculate_total(price, quantity, discount):
    """计算折扣后的订单金额，并保留两位小数。"""
    total = price * quantity * discount

    return total.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )


price = Decimal("19.99")
quantity = 3
discount = Decimal("0.95")

total = calculate_total(price, quantity, discount)

print(f"订单金额：{total} 元")  # 订单金额：56.97 元
````

计算过程：

````text
19.99 × 3 × 0.95 = 56.9715
保留两位小数后：56.97
````

> 这个例子选择在**计算出总金额后再舍入**。实际业务也可能要求逐项舍入，两种方式的结果不一定相同。