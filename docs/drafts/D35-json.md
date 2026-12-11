# JSON

全名 Javascript Object Notation 对象表示法：

- json独立于语言
- 具有自我描述性，更易理解
- 小、快，易解析

需要注意的是：

- json的键值对部分，必须用双引号 "" 包裹；
- 值部分不允许出现 function undefined NaN；
- 数据末尾不允许出现无异议的逗号

## json模块

使用 json 字符串生成python 对象(load)；由python对象格式化为json字符串(dump)

使用方法：

- json.dumps(obj) 将数据类型转换为json格式的字符串
- json.dump(obj, fp) 将数据类型转换并保存到json格式的文件中
- json.loads(s) 将json格式字符串转换为python数据类型
- json.load(fp) 将json格式文件中读取数据并转换为python类型

## 数据类型转换

将数据从python转换为json格式在数据类型上变化如下：


| python       | JSON   |
| ------------ | ------ |
| dict         | object |
| list / tuple | array  |
| str          | string |
| int, float   | number |
| True         | true   |
| False        | false  |
| None         | null   |

返过来同样