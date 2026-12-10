# 日志

日志 logging 是一种可追踪 track 软件运行时所发生事件的方法。
在代码中调用日志记录相关的方法来表明发生了某些事件。通过一个描述性的消息来描述整个事件，该消息能够可选地包含可变数据。
而事件有重要性的概念，重要性被称为 严重级别 Level

## 日志的作用

通过记录和分析日志可以了解一个系统或某些程序运行是否正常，也可以在应用程序出现故障时快速定位问题。

- 用于程序调试
- 了解程序运行情况
- 运行故障分析与问题定位

## 日志级别 Level

一般有以下四个，由低到高分别是：

- DEBUG 开发调试日志，用于开发环境，好理解业务逻辑走向等等
- INFO 通知日志，用于记录系统运行等关联信息，常用于反馈系统状态给用户
- WARN 警告日志，用于表示系统模块发生问题，但不影响系统运行的日志等
- ERROR 错误日志，用于上报主体核心模块异常，需要修复后才能正常工作

## 日志内容

一条日志信息对应的是 一个事件的发生，通常需要包含以下内容：

1. 问题出现时间
2. 问题出现位置，对应源码代码行数，及相关上下文信息
3. 严重程度，对应日志级别
4. 错误信息

## logging 库

工作流程：

- Logger 日志，暴露函数给应用程序，基于日志记录器和过滤器级别决定哪些日志有效
- LogRecord 日志记录器，将日志传到相应的处理器处理
- Handler 处理器，将日志记录器产生的日志记录发送到合适的目的地
- Filter 过滤器，提供了更好的粒度控制，它可以决定输出哪些日志记录
- Formatter 格式化器，指明了最终输出日志记录的布局格式等

相关流程的具体描述如下，便于理解吃透原理：

1. 判断日志等级是否大于 Logger 对象等级，若是，则往下执行，否则流程结束；
2. 产生日志：先判断是否有异常，若有添加异常信息；然后处理日志记录方法中的占位符，如 debug info 等进行字符串格式化处理
3. 使用注册到Logger对象宏的Filters进行过滤。若有多个，依次执行过滤。若有一个过滤器为False则过滤结束，并丢掉日志信息，不处理； 否则，继续后续的日志流程；
4. 在当前Logger对象中查找Handlers，若找不到，则往上到该Logger对象的父Logger中查找，若有一个或多个Handler则依次调用处理日志信息。 在Handler处理日志信息过程中，会先判断日志信息等级 见1，然后继续；
5. 执行Handler对象中的Filter方法，该方法依次执行到该Handler对象中的Filter，若有假则停止并丢弃该条信息，流程结束；
6. 使用Formatter类格式化并输出结果；（Formatter与上述字符串格式化不同，会额外添加信息）
7. 真正地输出日志信息（到网络，文件，终端，邮箱）输出目的地，由handler的种类决定

---


# logging 高级用法实战：记录器与异常日志

`logging` 是 Python 的标准日志库，可以用来记录程序运行时的信息、警告和错误。相比直接使用 `print()`，它支持**日志级别**、**输出格式**以及**将日志写入文件**等功能。

---

## 一、记录器和日志级别

记录器（`Logger`）负责接收日志信息。记录日志时，可以根据情况选择不同的级别：

| 级别       | 常用方法            | 用途               |
| ---------- | ------------------- | ------------------ |
| `DEBUG`    | `logger.debug()`    | 调试信息           |
| `INFO`     | `logger.info()`     | 程序正常运行的信息 |
| `WARNING`  | `logger.warning()`  | 警告信息           |
| `ERROR`    | `logger.error()`    | 错误信息           |
| `CRITICAL` | `logger.critical()` | 严重错误信息       |

级别从上到下逐渐提高。设置某个级别后，通常只会记录**该级别及以上**的日志。

---

## 二、默认情况下的日志输出

````python
import logging

logging.debug("这是一条调试日志")
logging.info("这是一条普通信息")
logging.warning("这是一条警告日志")
logging.error("这是一条错误日志")
logging.critical("这是一条严重错误日志")
````

输出结果：

````text
WARNING:root:这是一条警告日志
ERROR:root:这是一条错误日志
CRITICAL:root:这是一条严重错误日志
````

默认情况下，日志级别是 `WARNING`，所以 `DEBUG` 和 `INFO` 不会显示。

这里直接使用 `logging.warning()` 等方法，实际使用的是默认的**根记录器**（`root logger`）。

---

## 三、修改日志级别

可以使用 `logging.basicConfig()` 进行基础配置，例如将级别设置为 `DEBUG`：

````python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s - %(message)s",
)

logging.debug("这是一条调试日志")
logging.info("这是一条普通信息")
logging.warning("这是一条警告日志")
logging.error("这是一条错误日志")
````

输出结果：

````text
DEBUG - 这是一条调试日志
INFO - 这是一条普通信息
WARNING - 这是一条警告日志
ERROR - 这是一条错误日志
````

这里的格式参数表示：

- `%(levelname)s`：日志级别。
- `%(message)s`：日志内容。

> **注意：**`basicConfig()` 通常应在首次输出日志之前调用。根记录器已有处理器时，再次调用 `basicConfig()` 默认不会重新配置。学习时，建议将本节示例作为**独立脚本**运行。

---

## 四、创建自己的记录器

除了直接使用根记录器，也可以通过 `logging.getLogger()` 创建或获取一个有名称的记录器：

````python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger("my_app")

logger.debug("调试信息")
logger.info("程序启动")
logger.warning("这是一条警告")
````

输出结果：

````text
my_app - INFO - 程序启动
my_app - WARNING - 这是一条警告
````

由于配置的级别是 `INFO`，所以 `DEBUG` 日志不会显示。

`getLogger("my_app")` 获取的是名为 `my_app` 的记录器；多次使用相同名称调用时，获取的是同一个记录器。

---

## 五、同时输出到控制台和日志文件

如果希望日志既显示在控制台，又保存到文件中，可以给记录器添加两个**处理器**（`Handler`）：

- `StreamHandler`：输出到控制台。
- `FileHandler`：输出到文件。

下面的代码可以作为一个完整脚本单独运行：

````python
import logging

# 1. 获取记录器，并设置最低日志级别
logger = logging.getLogger("my_app")
logger.setLevel(logging.INFO)

# 不把日志继续传给上层记录器，避免与其他配置重复输出
logger.propagate = False

# 2. 设置日志格式
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

# 3. 创建控制台处理器
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# 4. 创建文件处理器
file_handler = logging.FileHandler("app.log", encoding="utf-8")
file_handler.setFormatter(formatter)

# 5. 将处理器添加到记录器
logger.addHandler(console_handler)
logger.addHandler(file_handler)

# 6. 记录日志
logger.info("程序启动")
logger.warning("这是一条警告")
logger.error("这是一条错误")
````

控制台输出类似：

````text
2026-12-10 14:30:00,123 - my_app - INFO - 程序启动
2026-12-10 14:30:00,124 - my_app - WARNING - 这是一条警告
2026-12-10 14:30:00,125 - my_app - ERROR - 这是一条错误
````

日志文件 `app.log` 中也会记录这些内容。

> `app.log` 默认生成在程序运行时的**当前工作目录**下，不一定与 Python 文件在同一目录。`FileHandler` 默认以追加模式写入，不会每次运行都清空已有日志。

### 处理器级别

处理器也可以设置自己的级别。例如：

````python
console_handler.setLevel(logging.INFO)
file_handler.setLevel(logging.ERROR)
````

这样：

- 控制台记录 `INFO` 及以上级别。
- 文件只记录 `ERROR` 及以上级别。

日志还需要先通过记录器自身的级别筛选。比如记录器设置为 `WARNING` 时，即使处理器设置为 `INFO`，`INFO` 日志仍然不会输出。

---

## 六、使用 `logger.exception()` 记录异常

假设程序中有这样的代码：

````python
a = "abc"

int(a)  # ValueError：无法将 "abc" 转换为整数
````

这段代码会产生异常。如果没有捕获，Python 会在终端显示异常回溯，并通常终止程序；但**异常不会因为配置了 `logging` 就自动写入日志文件**。

可以使用 Python 的 `try...except` 捕获异常，再通过 `logger.exception()` 记录：

````python
a = "abc"

try:
    number = int(a)
except ValueError:
    logger.exception("转换整数失败，输入值为：%r", a)
````

将这段代码接在上一节的日志配置之后，控制台和 `app.log` 中都能看到类似内容：

````text
2026-12-10 14:30:00,126 - my_app - ERROR - 转换整数失败，输入值为：'abc'
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: 'abc'
````

### `logger.exception()` 做了什么？

- 以 `ERROR` 级别记录日志。
- 自动附带当前异常的**回溯信息**，方便排查问题。
- 通常在 `except` 代码块中使用。

这里的 `%r` 会使用类似 `repr()` 的方式展示变量，因此字符串会带引号。

> 你原文中的 `try...catch` 是 JavaScript 等语言常见的写法；Python 中对应的是 **`try...except`**。这里已经知道转换失败会产生 `ValueError`，所以优先捕获它，而不是笼统地捕获所有 `Exception`。

---

## 七、小结

- 默认日志级别为 `WARNING`。
- 使用 `setLevel()` 或 `basicConfig()` 可以调整日志级别。
- 使用 `FileHandler` 可以把日志写入文件。
- 使用多个处理器，可以让日志同时输出到控制台和文件。
- 在 `except` 中使用 `logger.exception()`，可以记录错误消息和异常回溯。