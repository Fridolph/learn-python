# eval 函数

将字符串str当成有效表达式求职并返回计算结果。

`eval(expression[, globals[, locals]])` globals 和 locals 参数是可选，若提供了globals参数，那么必须是 dictionary 类型；如果提供了 locals参数，那么可以是任意map对象。

- expression 表达式
- globals 变量作用域，全句命名空间，如果被提供，则必须是一个字典对象
- locals 变量作用域，局部命名空间，若被提供，可以是任意映射对象
- 返回值：返回表达式的结果结果

