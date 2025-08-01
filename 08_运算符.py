'''
逻辑运算符
可以连接多个条件，在判断和循环中使用
and 与   and连接两个条件，都必须为True，整体结果才为True，即一假为假（当一个条件为False时，第二个条件不再判断）
or  或   or连接的两个条件，只要有一个条件为True，整体结果就是True，即一真为真（当第一个条件为True，第二个条件不再判断）
not 非   not后面的条件，如果本来是True，变为False，本来是False，变为True
'''
a = 5
b = 3
print(a > b and a == 5)    # True and True → 输出 True
print(a > b and b >= 3)    # True and True → 输出 True
print(a != b and b != 3)   # True and False → 输出 False
print(not a > b)           # not True → 输出 False

'''
赋值运算符
=   作用：将等号右边的值保存到左边的变量中
复合赋值运算符（将算数运算符和赋值运算符进行结合）
+= -= *= /= //= %=
例：a += b --> a = a + b
'''
c = 2
d = 1
# 方法1：直接计算表达式
print(c + d)  # 输出：3
# 方法2：使用复合赋值运算符
c += d  # 等价于 c = c + d
print(c)  # 输出：3
# 方法3：格式化字符串输出
print(f"{c} + {d} = {c+d}")  # 输出：2 + 1 = 3

'''
运算符的优先级
可以使用()改变优先级
'''