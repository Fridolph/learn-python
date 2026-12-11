# Python 正则表达式与 `re` 模块

正则表达式（Regular Expression，简称 **regex**）用于描述字符串的匹配规则。常见用途包括：

- 判断字符串是否符合某种格式。
- 从文本中提取邮箱、数字等信息。
- 批量替换文本内容。
- 按多个分隔符切分字符串。

Python 通过标准库 `re` 支持正则表达式，无需额外安装：

````python
import re
````

> 本节代码基于 Python 3.13。你提供的图片中有些规则适用于其他正则引擎，不完全适用于 Python；下文会以 **Python `re` 的实际行为**为准。

---

# 一、正则表达式概述

## 1. 从一个简单例子开始

假设需要判断一个字符串是否由数字组成：

````python
import re

text = "12345"

result = re.fullmatch(r"\d+", text)

print(result)               # <re.Match object; ...>
print(result is not None)   # True
````

这里：

- `r"\d+"` 是正则表达式。
- `\d` 匹配一个数字字符。
- `+` 表示前面的规则出现一次或多次。
- `re.fullmatch()` 要求**整个字符串**都符合规则。

可以把它理解为：这个字符串是否从头到尾都由一个或多个数字组成。

````python
print(re.fullmatch(r"\d+", "12345") is not None)  # True
print(re.fullmatch(r"\d+", "123a") is not None)   # False
````

---

## 2. 常用语法

### 2.1 匹配单个字符

| 语法     | 含义                         | 示例                                |
| -------- | ---------------------------- | ----------------------------------- |
| 普通字符 | 匹配字符本身                 | `a` 匹配 `a`                        |
| `.`      | 匹配除换行符外的任意单个字符 | `a.c` 可匹配 `abc`                  |
| `[abc]`  | 匹配方括号中的任意一个字符   | 匹配 `a`、`b` 或 `c`                |
| `[a-z]`  | 匹配指定范围内的一个字符     | 匹配小写英文字母                    |
| `[^abc]` | 匹配不在方括号中的一个字符   | 匹配除 `a`、`b`、`c` 外的字符       |
| `\d`     | 匹配一个数字字符             | 默认也包括部分 Unicode 数字         |
| `\D`     | 匹配一个非数字字符           | 与 `\d` 相反                        |
| `\w`     | 匹配一个单词字符             | 默认包括 Unicode 字母、数字和下划线 |
| `\W`     | 匹配一个非单词字符           | 与 `\w` 相反                        |
| `\s`     | 匹配一个空白字符             | 如空格、制表符、换行符              |
| `\S`     | 匹配一个非空白字符           | 与 `\s` 相反                        |

例如：

````python
import re

print(re.findall(r"a.c", "abc a1c a-c ac"))
# ['abc', 'a1c', 'a-c']

print(re.findall(r"[abc]", "apple"))
# ['a', 'p' 不匹配, 'p' 不匹配, 'l' 不匹配, 'e' 不匹配]
# 实际结果：['a']

print(re.findall(r"[^abc]", "abc123"))
# ['1', '2', '3']
````

> `[]` 里的规则每次只匹配**一个字符**。例如 `[abc]` 不表示依次匹配 `abc`，而是匹配其中任意一个字符。

#### 关于 `\d` 和 `\w`

对于 Python 的普通字符串正则，`\d`、`\w` 等默认按 Unicode 规则匹配，并不只限于英文和 ASCII 数字：

````python
import re

print(re.findall(r"\w+", "hello 你好"))
# ['hello', '你好']
````

如果业务明确要求**英文字母和数字**，可以直接写 `[a-zA-Z0-9]`；如果明确要求 ASCII 数字，可以写 `[0-9]`。

---

### 2.2 匹配多个字符

下面这些符号称为**量词**，用于控制前面的规则出现多少次：

| 语法    | 含义               | 示例     |
| ------- | ------------------ | -------- |
| `*`     | 出现 0 次或多次    | `a*`     |
| `+`     | 出现 1 次或多次    | `a+`     |
| `?`     | 出现 0 次或 1 次   | `a?`     |
| `{n}`   | 恰好出现 `n` 次    | `a{3}`   |
| `{n,}`  | 至少出现 `n` 次    | `a{2,}`  |
| `{n,m}` | 出现 `n` 到 `m` 次 | `a{2,4}` |

````python
import re

print(re.findall(r"a+", "a aa aaa b"))
# ['a', 'aa', 'aaa']

print(re.findall(r"a{2,3}", "a aa aaa"))
# ['aa', 'aaa']
````

> 量词作用于它**前面的一个字符、字符类或分组**。例如，`ab+` 表示一个 `a` 后面跟着一个或多个 `b`；`(ab)+` 才表示 `ab` 整体重复。

---

### 2.3 匹配位置

| 语法 | 含义                                                   |
| ---- | ------------------------------------------------------ |
| `^`  | 匹配字符串开头；启用多行模式后也匹配每行开头           |
| `$`  | 匹配字符串末尾，或末尾换行符之前；多行模式下也匹配行尾 |
| `\A` | 匹配整个字符串的开头                                   |
| `\Z` | 在 Python 3.13 中匹配整个字符串的末尾                  |
| `\b` | 匹配单词边界                                           |
| `\B` | 匹配非单词边界                                         |

````python
import re

print(re.search(r"^hello", "hello python") is not None)
# True

print(re.search(r"python$", "hello python") is not None)
# True

print(re.findall(r"\bcat\b", "cat scatter cat!"))
# ['cat', 'cat']
````

`\b` 是 `\w` 和 `\W` 之间的位置，也包括字符串开头或结尾与 `\w` 相接的位置，并不只是“单词和空格之间”。

> **图片中的兼容性提醒：**
>
> - Python 3.13 的 `re` 中，`\Z` 匹配字符串的实际末尾；不要把它和 `$` 匹配末尾换行符之前的行为混淆。
> - Python 3.13 的 `re` **不支持**图片中的 `\z` 和 `\G`。Python 3.14 新增了 `\z`，但你目前使用 3.13，可先使用 `\Z` 或 `re.fullmatch()`。

---

### 2.4 分组与其他常用语法

| 语法          | 含义                                   |
| ------------- | -------------------------------------- |
| `a\|b`        | 匹配左边或右边的表达式                 |
| `(pattern)`   | 捕获分组                               |
| `(?:pattern)` | 非捕获分组                             |
| `(?=pattern)` | 正向先行断言                           |
| `(?!pattern)` | 负向先行断言                           |
| `\`           | 转义特殊字符，例如 `\.` 匹配普通的点号 |

例如，匹配普通点号：

````python
import re

print(re.findall(r"\.", "a.b.c"))
# ['.', '.']
````

如果写成 `.`，则表示匹配任意单个非换行字符，而不是只匹配点号。

---

## 3. 修饰符：可选标志

正则标志用于改变匹配行为，可以通过 `flags` 参数传入。

| 标志            | 简写   | 作用                                   |
| --------------- | ------ | -------------------------------------- |
| `re.IGNORECASE` | `re.I` | 忽略大小写                             |
| `re.MULTILINE`  | `re.M` | 让 `^` 和 `$` 也匹配每一行的开头和结尾 |
| `re.DOTALL`     | `re.S` | 让 `.` 也能匹配换行符                  |
| `re.VERBOSE`    | `re.X` | 支持用多行和注释编写更易读的正则       |
| `re.ASCII`      | `re.A` | 让 `\d`、`\w` 等按 ASCII 规则匹配      |

### 忽略大小写

````python
import re

text = "Python python PYTHON"

print(re.findall(r"python", text, flags=re.IGNORECASE))
# ['Python', 'python', 'PYTHON']
````

### 多行模式

````python
import re

text = "apple\nbanana\napricot"

print(re.findall(r"^a\w+", text))
# ['apple']

print(re.findall(r"^a\w+", text, flags=re.MULTILINE))
# ['apple', 'apricot']
````

### 让 `.` 匹配换行符

````python
import re

text = "a\nb"

print(re.search(r"a.b", text))
# None

print(re.search(r"a.b", text, flags=re.DOTALL))
# <re.Match object; ...>
````

多个标志可以使用 `|` 组合：

````python
result = re.findall(
    r"^python",
    "Python\nPYTHON",
    flags=re.IGNORECASE | re.MULTILINE,
)

print(result)  # ['Python', 'PYTHON']
````

> 也可以在表达式中使用 `(?i)` 等内联标志。例如 `r"(?i)python"`。Python 3.13 中，这种全局内联标志需要放在表达式开头；局部标志写法会在后面介绍。

---

## 4. 运算符优先级

正则表达式不必急着背完整的优先级表。当前阶段，记住以下几点就足够了：

1. **括号**可以把多个字符组合起来。
2. **量词**作用于前面的一个表达式。
3. `|` 用于在左右两边的完整表达式之间选择。

例如：

````python
import re

print(re.findall(r"ab+", "ab abb abbb"))
# ['ab', 'abb', 'abbb']

print(re.findall(r"(?:ab)+", "ab abab ababab"))
# ['ab', 'abab', 'ababab']
````

再看 `|`：

````python
print(re.findall(r"cat|dog", "cat dog bird"))
# ['cat', 'dog']
````

当表达式变复杂时，**使用括号明确范围**通常比依赖优先级更容易阅读。

---

## 5. 简单字符匹配实例

从一段文本中提取数字：

````python
import re

text = "苹果 12 元，香蕉 8 元，西瓜 25 元"

numbers = re.findall(r"[0-9]+", text)

print(numbers)  # ['12', '8', '25']
````

注意 `findall()` 返回的是字符串列表。如果需要数字，可以转换：

````python
prices = [int(number) for number in numbers]

print(prices)       # [12, 8, 25]
print(sum(prices))  # 45
````

---

# 二、`re` 模块

## 1. 常见操作

| 函数             | 作用                               |
| ---------------- | ---------------------------------- |
| `re.match()`     | 从字符串开头尝试匹配               |
| `re.fullmatch()` | 要求整个字符串匹配                 |
| `re.search()`    | 从字符串中查找第一个匹配           |
| `re.findall()`   | 查找所有匹配，返回列表             |
| `re.finditer()`  | 查找所有匹配，返回匹配对象的迭代器 |
| `re.sub()`       | 替换匹配内容                       |
| `re.split()`     | 按正则匹配的内容切分字符串         |
| `re.compile()`   | 编译正则表达式，便于重复使用       |

### `match`、`search` 和 `fullmatch` 的区别

````python
import re

text = "abc123"

print(re.match(r"\d+", text))   # None：开头不是数字
print(re.search(r"\d+", text))  # 找到中间的 '123'
print(re.fullmatch(r"\d+", text))  # None：整个字符串不全是数字
````

> **判断整个字符串是否符合规则时，优先考虑 `fullmatch()`**，通常比手写 `^...$` 更直观。

---

## 2. 匹配单个字符

````python
import re

text = "a1 中_!"

print(re.findall(r"\d", text))  # ['1']
print(re.findall(r"\w", text))  # ['a', '1', '中', '_']
print(re.findall(r"\s", text))  # [' ']
````

匹配指定范围：

````python
print(re.findall(r"[a-z]", "aB3cd"))
# ['a', 'c', 'd']

print(re.findall(r"[0-9]", "aB3cd"))
# ['3']
````

---

## 3. 匹配多个字符

````python
import re

text = "订单号：A12345"

print(re.search(r"[0-9]+", text).group())
# 12345
````

如果数字位数固定：

````python
import re

print(re.fullmatch(r"[0-9]{4}", "2026") is not None)
# True

print(re.fullmatch(r"[0-9]{4}", "26") is not None)
# False
````

---

## 4. 匹配开头和结尾

````python
import re

print(re.search(r"^Hello", "Hello Python") is not None)
# True

print(re.search(r"Python$", "Hello Python") is not None)
# True
````

使用 `fullmatch()` 检查完整内容：

````python
import re

pattern = r"[a-zA-Z0-9_]{4,12}"

print(re.fullmatch(pattern, "user_01") is not None)  # True
print(re.fullmatch(pattern, "a!") is not None)       # False
````

这条规则表示：只能由英文字母、数字和下划线组成，长度为 4 到 12 个字符。

---

## 5. 匹配分组

括号 `()` 可以把匹配内容分组，并在匹配成功后单独取出。

````python
import re

text = "2026-12-10"

match = re.fullmatch(r"([0-9]{4})-([0-9]{2})-([0-9]{2})", text)

if match:
    print(match.group())   # 2026-12-10：完整匹配
    print(match.group(1))  # 2026：第 1 组
    print(match.group(2))  # 12：第 2 组
    print(match.group(3))  # 10：第 3 组
    print(match.groups())  # ('2026', '12', '10')
````

> 这个例子只检查字符串的**格式**，不会验证日期是否真实存在。例如 `2026-99-99` 也符合这条正则。

### 命名分组

分组较多时，可以为每组起名字：

````python
import re

pattern = r"(?P<year>[0-9]{4})-(?P<month>[0-9]{2})-(?P<day>[0-9]{2})"

match = re.fullmatch(pattern, "2026-12-10")

if match:
    print(match.group("year"))   # 2026
    print(match.group("month"))  # 12
    print(match.groupdict())
    # {'year': '2026', 'month': '12', 'day': '10'}
````

---

## 6. 常用函数详解

### 6.1 `re.search()`：查找第一个匹配

````python
import re

text = "订单 A123，订单 B456"

match = re.search(r"[A-Z][0-9]+", text)

if match:
    print(match.group())  # A123
    print(match.start())  # 3：匹配开始位置
    print(match.end())    # 7：匹配结束位置，不包含该位置
    print(match.span())   # (3, 7)
````

找不到时返回 `None`：

````python
match = re.search(r"[0-9]+", "没有数字")

if match:
    print(match.group())
else:
    print("未找到")
````

> 不要在未确认匹配成功时直接调用 `match.group()`，因为 `None` 没有 `group()` 方法。

---

### 6.2 `re.findall()`：查找所有匹配

````python
import re

text = "订单 A123，订单 B456"

results = re.findall(r"[A-Z][0-9]+", text)

print(results)  # ['A123', 'B456']
````

如果没有找到，返回空列表：

````python
print(re.findall(r"[0-9]+", "没有数字"))
# []
````

#### 注意：捕获分组会影响返回结果

````python
import re

text = "A123 B456"

print(re.findall(r"[A-Z][0-9]+", text))
# ['A123', 'B456']

print(re.findall(r"[A-Z]([0-9]+)", text))
# ['123', '456']
````

有一个捕获分组时，`findall()` 返回的是**分组内容**，而不是完整匹配。若有多个捕获分组，返回值通常是元组列表。

如果只是为了组合规则，不需要单独获取分组，可以使用 `(?:...)`：

````python
print(re.findall(r"(?:A|B)[0-9]+", text))
# ['A123', 'B456']
````

---

### 6.3 `re.sub()`：替换匹配内容

````python
import re

text = "手机号：13812345678"

result = re.sub(r"[0-9]", "*", text)

print(result)
# 手机号：***********
````

还可以用函数动态生成替换内容：

````python
import re


def double_number(match):
    number = int(match.group())
    return str(number * 2)


text = "苹果 12 元，香蕉 8 元"

result = re.sub(r"[0-9]+", double_number, text)

print(result)  # 苹果 24 元，香蕉 16 元
````

---

### 6.4 `re.split()`：按规则切分

````python
import re

text = "apple,banana;orange grape"

result = re.split(r"[,; ]+", text)

print(result)
# ['apple', 'banana', 'orange', 'grape']
````

这里的 `[,; ]+` 表示：一个或多个逗号、分号或空格。

> 如果切分规则中使用了**捕获分组**，分隔符的分组内容也会出现在结果中；不需要保留时，可以使用 `(?:...)` 或字符类。

---

### 6.5 `re.compile()`：编译正则

当同一条规则需要重复使用时，可以先编译：

````python
import re

pattern = re.compile(r"[0-9]+")

print(pattern.findall("价格：12 元"))  # ['12']
print(pattern.findall("数量：3 个"))  # ['3']
````

也可以在编译时指定标志：

````python
pattern = re.compile(r"python", flags=re.IGNORECASE)

print(pattern.findall("Python PYTHON"))
# ['Python', 'PYTHON']
````

它的主要价值是把规则保存下来，便于复用和阅读，不必把它理解成每次都必须手动使用的性能优化。

---

## 7. 特殊语法

### 7.1 `(?:pattern)`：非捕获分组

用于把多个字符当成一个整体，但不单独保存分组内容。

````python
import re

text = "ab abab ababab"

print(re.findall(r"(ab)+", text))
# ['ab', 'ab', 'ab']

print(re.findall(r"(?:ab)+", text))
# ['ab', 'abab', 'ababab']
````

第一种写法中，`findall()` 返回捕获组内容；第二种写法中，没有捕获组，因此返回完整匹配。

---

### 7.2 `(?=pattern)`：正向先行断言

要求**当前位置后面**能匹配指定规则，但断言本身不消耗字符。

例如，提取后面紧跟 `元` 的数字：

````python
import re

text = "苹果 12元，香蕉 8元，数量 3个"

result = re.findall(r"[0-9]+(?=元)", text)

print(result)  # ['12', '8']
````

`元` 用于判断数字后面是否符合要求，但不会包含在返回结果中。

---

### 7.3 `(?!pattern)`：负向先行断言

要求**当前位置后面**不能匹配指定规则。

例如，匹配不是 `bat` 后缀的文件名：

````python
import re

pattern = r"[^.]+\.(?!bat$)[a-z]+"

print(re.fullmatch(pattern, "report.txt") is not None)  # True
print(re.fullmatch(pattern, "start.bat") is not None)   # False
````

这里 `(?!bat$)` 检查当前位置之后不能是以 `bat` 结尾的内容。

> 先行断言不消耗字符。可以先把它理解为“检查当前位置后面是否满足条件”，不必急着编写复杂表达式。

### 其他图片中的高级语法

| 语法            | 说明                                               |
| --------------- | -------------------------------------------------- |
| `(?i:pattern)`  | 仅在该分组内忽略大小写                             |
| `(?-i:pattern)` | 仅在该分组内关闭忽略大小写                         |
| `(?#注释)`      | 在正则中添加注释                                   |
| `(?>pattern)`   | 原子分组：成功匹配后，不会回到组内尝试其他匹配方式 |

Python 3.13 支持原子分组，但当前阶段不需要重点掌握。图片中单独写的 `(?-imx)` 不是 Python 中常用的合法关闭方式；局部关闭应使用带冒号的形式，如 `(?-i:pattern)`。

---

## 8. 贪婪与非贪婪

### 贪婪匹配

默认情况下，`*`、`+` 等量词会在允许的范围内**尽可能多地匹配**：

````python
import re

text = "<b>hello</b><b>python</b>"

result = re.findall(r"<b>.*</b>", text)

print(result)
# ['<b>hello</b><b>python</b>']
````

`.*` 一直匹配到最后一个能让整个表达式成功的 `</b>`。

### 非贪婪匹配

在量词后再加一个 `?`，表示在允许的范围内**尽可能少地匹配**：

````python
import re

text = "<b>hello</b><b>python</b>"

result = re.findall(r"<b>.*?</b>", text)

print(result)
# ['<b>hello</b>', '<b>python</b>']
````

常见形式：

| 贪婪    | 非贪婪   |
| ------- | -------- |
| `*`     | `*?`     |
| `+`     | `+?`     |
| `?`     | `??`     |
| `{n,m}` | `{n,m}?` |

注意：单独的 `a?` 表示匹配 0 个或 1 个 `a`，**本身不是非贪婪写法**；`a??` 才是对应的非贪婪形式。

> 上面的 HTML 只是方便理解的简化例子。实际解析复杂 HTML 时，应优先使用 HTML 解析工具，而不是依赖正则。

---

## 9. 字符串前面 `r` 的作用

正则表达式通常包含反斜杠，因此经常写成原始字符串：

````python
pattern = r"\d+"
````

这里的 `r` 表示 **raw string**。它让 Python 在创建字符串时，通常不把反斜杠当作字符串转义符处理。

````python
print("\n")   # 换行
print(r"\n")  # 输出两个字符：\n
````

使用普通字符串写正则时，常常需要多写一个反斜杠：

````python
import re

print(re.findall("\\d+", "a123"))
print(re.findall(r"\d+", "a123"))
# 两者结果都是 ['123']
````

**注意区分两层：**

1. `r"..."` 影响的是 **Python 如何生成字符串**。
2. 正则引擎拿到字符串后，仍然会把 `\d`、`\n` 等解释为正则语法。

例如，`r"\n"` 传给正则引擎后，仍然可以匹配换行符。

> 原始字符串也不是“完全不处理反斜杠”：例如，它不能以奇数个反斜杠结尾。

---

## 10. 实战案例

### 案例一：验证用户名

要求：

- 只能包含英文字母、数字、下划线。
- 长度为 4 到 12 个字符。

````python
import re


def is_valid_username(username):
    pattern = r"[a-zA-Z0-9_]{4,12}"
    return re.fullmatch(pattern, username) is not None


print(is_valid_username("user_01"))  # True
print(is_valid_username("abc"))      # False：长度不足
print(is_valid_username("张三1234"))  # False：包含中文
print(is_valid_username("user-01"))  # False：包含连字符
````

---

### 案例二：提取日志中的日期和级别

````python
import re

log = "2026-12-10 14:30:00 - ERROR - 数据库连接失败"

pattern = (
    r"(?P<date>[0-9]{4}-[0-9]{2}-[0-9]{2}) "
    r"(?P<time>[0-9]{2}:[0-9]{2}:[0-9]{2}) - "
    r"(?P<level>[A-Z]+) - "
    r"(?P<message>.+)"
)

match = re.fullmatch(pattern, log)

if match:
    print(match.groupdict())
````

输出：

````python
{
    "date": "2026-12-10",
    "time": "14:30:00",
    "level": "ERROR",
    "message": "数据库连接失败",
}
````

> 这里只提取文本并检查基本格式，不验证日期和时间是否真实有效。

---

### 案例三：手机号简单脱敏

保留前 3 位和后 4 位，中间替换为 `****`：

````python
import re


def mask_phone(phone):
    pattern = r"([0-9]{3})[0-9]{4}([0-9]{4})"

    if not re.fullmatch(pattern, phone):
        return None

    return re.sub(pattern, r"\1****\2", phone)


print(mask_phone("13812345678"))  # 138****5678
print(mask_phone("12345"))        # None
````

这里：

- `([0-9]{3})`：捕获前 3 位。
- `[0-9]{4}`：匹配中间 4 位。
- `([0-9]{4})`：捕获后 4 位。
- 替换字符串中的 `\1`、`\2`：引用第 1、2 个捕获分组。

> 此处只检查是否为 11 位 ASCII 数字，**不验证手机号号段是否有效**。

---

# 三、学习重点小结

当前阶段建议优先掌握：

1. **字符规则**：`\d`、`\w`、`\s`、`[]`、`.`。
2. **数量规则**：`*`、`+`、`?`、`{n,m}`。
3. **常用函数**：`search()`、`fullmatch()`、`findall()`、`sub()`、`split()`。
4. **分组**：使用 `()` 提取内容，使用 `(?:...)` 只分组不捕获。
5. **原始字符串**：正则通常写成 `r"..."`。
6. **匹配范围**：验证完整输入优先用 `fullmatch()`；提取内容常用 `search()` 或 `findall()`。

先行断言、原子分组和复杂正则可以先了解用途，等实际用到时再深入。