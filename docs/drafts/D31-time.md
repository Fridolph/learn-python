# Python 日期与时间模块

Python 标准库中有几个常用的日期与时间模块：

| 模块       | 主要用途                                 |
| ---------- | ---------------------------------------- |
| `time`     | 时间戳、时间格式转换、程序计时、暂停执行 |
| `datetime` | 创建和处理日期、时间，进行日期计算       |
| `calendar` | 查看日历、判断闰年、获取月份信息         |

这些都是**标准库**，无需额外安装。

---

# 一、`time` 模块

## 1. 时间戳

时间戳通常指从 **1970 年 1 月 1 日 00:00:00 UTC** 开始，到某个时间点经过的秒数。

````python
import time

timestamp = time.time()

print(timestamp)  # 例如：1765353600.123456
````

- 返回值是 `float` 类型。
- 整数部分通常表示秒，小数部分表示不足一秒的部分。
- 同一个时间戳表示的是同一个时刻，在不同的时区中显示的日期和时间可能不同。

用 JavaScript，可以这样对照：

````python
import time

print(time.time())  # Python：单位是秒
````

````javascript
console.log(Date.now()); // JavaScript：单位是毫秒
````

---

## 2. 结构化时间对象

结构化时间对象 `time.struct_time` 可以理解成：把一个时间拆分成**年、月、日、时、分、秒**等字段。

### `time.gmtime()`：转换为 UTC 时间

````python
import time

utc_time = time.gmtime()

print(utc_time)
print(utc_time.tm_year)  # 年
print(utc_time.tm_mon)   # 月
print(utc_time.tm_mday)  # 日
````

不传参数时，使用当前时间；也可以传入时间戳：

````python
timestamp = time.time()
utc_time = time.gmtime(timestamp)

print(utc_time)
````

### `time.localtime()`：转换为本地时间

````python
import time

local_time = time.localtime()

print(local_time)
print(local_time.tm_hour)  # 时
print(local_time.tm_min)   # 分
print(local_time.tm_sec)   # 秒
````

本地时区由运行程序的系统环境决定。例如，系统设置为中国标准时间时，通常显示 UTC+8 的时间。

### 常用字段

| 字段       | 含义           | 取值说明                              |
| ---------- | -------------- | ------------------------------------- |
| `tm_year`  | 年             | 例如 `2026`                           |
| `tm_mon`   | 月             | `1`～`12`                             |
| `tm_mday`  | 日             | `1`～`31`                             |
| `tm_hour`  | 时             | `0`～`23`                             |
| `tm_min`   | 分             | `0`～`59`                             |
| `tm_sec`   | 秒             | 通常为 `0`～`59`                      |
| `tm_wday`  | 星期           | 周一为 `0`，周日为 `6`                |
| `tm_yday`  | 一年中的第几天 | 从 `1` 开始                           |
| `tm_isdst` | 夏令时标记     | `1` 表示是，`0` 表示否，`-1` 表示未知 |

---

## 3. 格式化时间字符串

### `time.ctime()`：将时间戳转为字符串

````python
import time

print(time.ctime())  # 当前时间
````

输出示例：

````text
Thu Dec 10 14:08:00 2026
````

也可以传入时间戳：

````python
timestamp = time.time()

print(time.ctime(timestamp))
````

`ctime()` 使用系统的**本地时间**，输出格式比较固定。

---

### `time.asctime([t])`：将结构化时间转为字符串

````python
import time

local_time = time.localtime()

print(time.asctime(local_time))
````

如果省略参数，默认使用当前本地时间：

````python
print(time.asctime())
````

可以简单对比：

````python
time.ctime(timestamp)       # 接收时间戳
time.asctime(local_time)    # 接收结构化时间
````

---

### `time.strftime()`：按指定格式输出时间

````python
import time

local_time = time.localtime()

result = time.strftime("%Y-%m-%d %H:%M:%S", local_time)

print(result)  # 例如：2026-12-10 14:08:00
````

不传结构化时间时，默认使用当前本地时间：

````python
print(time.strftime("%Y-%m-%d %H:%M:%S"))
````

#### 常用格式符

| 格式符 | 含义            | 示例       |
| ------ | --------------- | ---------- |
| `%Y`   | 四位数年份      | `2026`     |
| `%m`   | 月份            | `12`       |
| `%d`   | 日期            | `10`       |
| `%H`   | 小时，24 小时制 | `14`       |
| `%M`   | 分钟            | `08`       |
| `%S`   | 秒              | `05`       |
| `%A`   | 完整星期名称    | `Thursday` |
| `%B`   | 完整月份名称    | `December` |

> 星期和月份名称等输出会受到系统区域设置影响。

---

## 4. 三种格式之间的转换

三种格式可以先记成：

````text
时间戳
  ↕
结构化时间
  ↕
格式化时间字符串
````

### 时间戳 → 结构化时间

````python
import time

timestamp = time.time()

local_time = time.localtime(timestamp)  # 本地时间
utc_time = time.gmtime(timestamp)       # UTC 时间

print(local_time)
print(utc_time)
````

### 结构化时间 → 时间戳

使用 `time.mktime()`：

````python
import time

local_time = time.localtime()
timestamp = time.mktime(local_time)

print(timestamp)
````

> **注意：**`mktime()` 会把传入的结构化时间当作**本地时间**处理，因此适合与 `localtime()` 配合。不要直接拿 `gmtime()` 的结果调用它，否则在非 UTC 时区可能得到错误的时间戳。

### 结构化时间 → 格式化字符串

使用 `time.strftime()`：

````python
import time

local_time = time.localtime()
time_string = time.strftime("%Y-%m-%d %H:%M:%S", local_time)

print(time_string)
````

### 格式化字符串 → 结构化时间

使用 `time.strptime()`：

````python
import time

time_string = "2026-12-10 14:08:00"

result = time.strptime(time_string, "%Y-%m-%d %H:%M:%S")

print(result)
print(result.tm_year)  # 2026
````

`strptime()` 中的格式必须和输入字符串对应，否则会抛出 `ValueError`。

#### 记忆方法

````text
strftime：结构化时间 → 字符串
strptime：字符串 → 结构化时间
````

可以把 `f` 理解为 **format**，把 `p` 理解为 **parse**。

---

## 5. 暂停与计时函数

### `time.sleep(num)`：暂停执行

````python
import time

print("开始")

time.sleep(2)  # 暂停约 2 秒

print("结束")
````

也可以传入小数：

````python
time.sleep(0.5)  # 暂停约 0.5 秒
````

实际暂停时间可能稍长，具体取决于系统调度。

> 在 `async def` 异步函数中，一般使用 `await asyncio.sleep(2)`；直接使用 `time.sleep()` 会阻塞当前线程。

---

### `time.perf_counter()`：计算经过的时间

适合测量一段代码的运行耗时：

````python
import time

start = time.perf_counter()

time.sleep(1)

end = time.perf_counter()

print(f"耗时：{end - start:.4f} 秒")
````

`perf_counter()` 的单次返回值通常没有直接意义，重点是计算**两次调用的差值**。它统计经过的实际时间，包括 `sleep()` 的等待时间。

---

### `time.process_time()`：计算进程 CPU 时间

````python
import time

start = time.process_time()

total = 0
for number in range(1_000_000):
    total += number

end = time.process_time()

print(f"CPU 耗时：{end - start:.4f} 秒")
````

它主要统计当前进程使用 CPU 的时间，**不包含 `sleep()` 的等待时间**。

| 函数                  | 主要用途                | 是否包含 `sleep()` 等待 |
| --------------------- | ----------------------- | ----------------------- |
| `time.perf_counter()` | 测量实际经过的时间      | 是                      |
| `time.process_time()` | 测量进程使用 CPU 的时间 | 否                      |

日常测量接口或代码执行耗时，通常优先使用 `perf_counter()`。

---

# 二、`datetime` 模块

`datetime` 模块提供了更方便的日期和时间对象，适合处理：

- 当前日期和时间。
- 指定日期。
- 日期加减。
- 日期格式化和解析。

导入方式：

````python
from datetime import date, time, datetime, timedelta
````

> 这里的 `time` 是 `datetime` 模块中的**类**，不是上面的 `time` 模块。为了避免名称混淆，也可以使用 `import datetime`，然后写 `datetime.time`。

---

## 1. `datetime.date` 类：处理日期

`date` 只包含**年、月、日**。

````python
from datetime import date

today = date.today()

print(today)        # 例如：2026-12-10
print(today.year)   # 年
print(today.month)  # 月
print(today.day)    # 日
````

创建指定日期：

````python
from datetime import date

birthday = date(2000, 5, 20)

print(birthday)  # 2000-05-20
````

获取星期：

````python
print(birthday.weekday())     # 周一为 0，周日为 6
print(birthday.isoweekday())  # 周一为 1，周日为 7
````

---

## 2. `datetime.time` 类：处理时间

`time` 只包含**时、分、秒、微秒**等信息，不包含日期。

````python
from datetime import time

meeting_time = time(14, 30, 0)

print(meeting_time)         # 14:30:00
print(meeting_time.hour)    # 14
print(meeting_time.minute)  # 30
print(meeting_time.second)  # 0
````

它适合表示“每天 14:30 开会”这样的时间，但单独的 `time` 对象并不表示某一天。

---

## 3. `datetime.datetime` 类：处理日期和时间

这是日常开发中较常用的类，同时包含日期和时间。

### 获取当前本地时间

````python
from datetime import datetime

now = datetime.now()

print(now)         # 例如：2026-12-10 14:08:00.123456
print(now.year)    # 年
print(now.month)   # 月
print(now.day)     # 日
print(now.hour)    # 时
````

这里没有传入时区，得到的是**不带时区信息**的对象，也叫 *naive datetime*。

### 创建指定时间

````python
from datetime import datetime

meeting = datetime(2026, 12, 10, 14, 30, 0)

print(meeting)  # 2026-12-10 14:30:00
````

### 格式化和解析

````python
from datetime import datetime

now = datetime.now()

# datetime 对象 → 字符串
time_string = now.strftime("%Y-%m-%d %H:%M:%S")
print(time_string)

# 字符串 → datetime 对象
parsed = datetime.strptime("2026-12-10 14:30:00", "%Y-%m-%d %H:%M:%S")
print(parsed)
````

### 获取带时区的当前时间

后端处理跨时区数据时，应注意时区。下面的写法获取**带 UTC 时区信息**的当前时间：

````python
from datetime import datetime, timezone

now_utc = datetime.now(timezone.utc)

print(now_utc)  # 例如：2026-12-10 06:08:00.123456+00:00
````

带时区的 `datetime` 也叫 *aware datetime*。开发中保存和传递时间时，需要明确采用什么时区，避免不同环境产生理解偏差。

---

## 4. `datetime.timedelta` 类：表示时间间隔

> 你原文中写的是 `timedalta`，正确拼写是 **`timedelta`**。

### 日期加减

````python
from datetime import datetime, timedelta

now = datetime.now()

tomorrow = now + timedelta(days=1)
yesterday = now - timedelta(days=1)
two_hours_later = now + timedelta(hours=2)

print("现在：", now)
print("明天：", tomorrow)
print("昨天：", yesterday)
print("两小时后：", two_hours_later)
````

### 计算两个时间的差值

````python
from datetime import datetime

start = datetime(2026, 12, 1, 9, 0)
end = datetime(2026, 12, 10, 15, 30)

difference = end - start

print(difference)                  # 9 days, 6:30:00
print(difference.days)             # 9
print(difference.total_seconds()) # 间隔的总秒数
````

注意：

- `difference.days` 是间隔中表示“天”的部分。
- `difference.total_seconds()` 返回整个间隔的总秒数。

---

# 三、`calendar` 模块

`calendar` 模块用于生成日历，以及查询月份、星期和闰年等信息。

````python
import calendar
````

默认情况下，日历以**星期一**为一周的第一天。

---

## 1. 常用方法

### 查看某个月的日历

````python
import calendar

print(calendar.month(2026, 12))
````

输出示例：

````text
   December 2026
Mo Tu We Th Fr Sa Su
    1  2  3  4  5  6
 7  8  9 10 11 12 13
14 15 16 17 18 19 20
21 22 23 24 25 26 27
28 29 30 31
````

### 判断是否为闰年

````python
import calendar

print(calendar.isleap(2024))  # True
print(calendar.isleap(2025))  # False
````

### 获取月份信息

````python
import calendar

first_weekday, days = calendar.monthrange(2026, 12)

print(first_weekday)  # 1：该月 1 日是星期二
print(days)           # 31：该月有 31 天
````

这里星期的编号是：

````text
星期一 → 0
星期二 → 1
...
星期日 → 6
````

### 查询某一天是星期几

````python
import calendar

weekday = calendar.weekday(2026, 12, 10)

print(weekday)  # 3，表示星期四
````

---

## 2. `Calendar` 类

`Calendar` 类提供生成日历数据的方法，适合自己处理或展示日历。

````python
import calendar

cal = calendar.Calendar()

weeks = cal.monthdayscalendar(2026, 12)

for week in weeks:
    print(week)
````

输出示例：

````text
[0, 1, 2, 3, 4, 5, 6]
[7, 8, 9, 10, 11, 12, 13]
[14, 15, 16, 17, 18, 19, 20]
[21, 22, 23, 24, 25, 26, 27]
[28, 29, 30, 31, 0, 0, 0]
````

- 每个列表代表一周。
- `0` 表示该位置不属于当前月份。

可以指定每周的第一天：

````python
cal = calendar.Calendar(firstweekday=calendar.SUNDAY)
````

---

## 3. `TextCalendar` 类

`TextCalendar` 用于生成**文本形式**的日历。

````python
import calendar

cal = calendar.TextCalendar()

# 生成字符串
month_text = cal.formatmonth(2026, 12)

print(month_text)
````

也可以直接打印：

````python
cal.prmonth(2026, 12)
````

简单理解：

- `formatmonth()`：返回字符串。
- `prmonth()`：直接打印。

---

## 4. `HTMLCalendar` 类

`HTMLCalendar` 用于生成 **HTML 格式**的日历，适合在网页中展示。

````python
import calendar

cal = calendar.HTMLCalendar()

html = cal.formatmonth(2026, 12)

print(html)
````

输出是一段 HTML 表格代码，内容大致如下：

````html
<table border="0" cellpadding="0" cellspacing="0" class="month">
  <!-- 表头和日期行 -->
</table>
````

如果需要保存为 HTML 文件：

````python
import calendar

cal = calendar.HTMLCalendar()
html = cal.formatmonth(2026, 12)

with open("calendar.html", "w", encoding="utf-8") as file:
    file.write(html)
````

运行后，可以在脚本运行时的**当前工作目录**中找到 `calendar.html`，并用浏览器打开。

---

# 四、学习重点小结

当前阶段建议优先掌握以下内容：

1. **`time.time()`**：获取当前时间戳，注意单位是秒。
2. **`time.sleep()`**：暂停执行。
3. **`time.perf_counter()`**：计算代码实际耗时。
4. **`datetime.now()`**：获取当前日期和时间。
5. **`strftime()` / `strptime()`**：日期时间对象与字符串互相转换。
6. **`timedelta`**：处理日期和时间的加减。
7. **`calendar.monthrange()` / `isleap()`**：查询月份天数和闰年。

其中，`datetime` 和 `timedelta` 在日常业务开发中尤其常用；`calendar` 的各个类先了解用途即可，用到时再查阅。