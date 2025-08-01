'''
容器：可以称为是数据序列或高级数据类型，也是python中的数据类型
容器中可以存放多个数据。

字符串
字符串是容器，因为字符串中可以包含多个字符
定义：使用引号（单引号，双引号，三引号）引起来的内容就是字符串
'''
# 1.使用单引号定义
str1 = 'hello'
print(str1)
# 2.使用双引号定义
str2 = "world"
print(str2)
# 3.使用三引号定义
str3 = """python"""
print(str3)
str4 = '''pycharm'''
print(str4)
# 4.字符串本身包含引号 I'm xiaomi
# 4.1.字符串本身包含单引号，则在定义时不能使用单引号
# 4.2.字符串本身包含双引号，则在定义时不能使用双引号
str5 = "I'm xiaomi"
print(str5)
# 5.字符串本身包含单引号，在定义的时候，就是想使用单引号
# 5.1.使用转义 \ 字符，将字符串本身的字符进行转义 \ ' --> ' \ " --> "
str6 = 'I\'m xiaomi'
print(str6)
# 5.2.字符串I\'m xiaomi
str7 = 'I\\\'m xiaomi'  #\\ --> \ 双斜杠转义为单斜杠
print(str7)
# 5.3.在字符串前面加上 r"" 原生字符串，字符串中 \ ，不会作为转义字符，在文件操作中较为常用
str8 = r'I\'m xiaomi'
print(str8)
str9 = r'I\\\'m xiaomi'
print(str9)