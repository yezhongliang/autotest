'''
基本语法
if 判断条件：
    书写条件成立（真），执行的代码
else:
    书写条件不成立（假），执行的代码
1.else 是关键字，后边需要冒号
2.冒号之后回车，需要缩进
3.处于 else 代码下方缩进中的内容，属于 else 的代码块
4.if 和 else 的代码块，只会执行其中的一个
5.else 需要结合 if 使用
'''
#1.使用 input 获取用户的年龄
age = input('请输入您的年龄：')
#2.判断年龄是否满足18岁
if int(age) >= 18:  #字符串和int类型不能比大小，先类型转换，再比大小
    #3.如果年龄大于等于18岁，输出：满18岁啦，可以进入网吧为所欲为咯
    print('满18岁啦，可以进入网吧为所欲为咯')
#4.如果不满足，输出：您还未满18周岁喔，不能进入网吧！
else:
    print('您还未满18周岁喔，不能进入网吧！')


'''
练习1
1.获取用户输入的用户名信息
2.如果用户名信息是admin，在控制台输出
3.如果用户名信息不是admin，在控制台输出：用户名错误
'''
username = input('请输入您的用户名：')
if str(username) == 'admin':
    print(username)
else:
    print('用户名错误！')

'''
练习2
1.获取用户输入的用户名和密码
2.判断用户名是 admin 并且密码是 123456 时，在控制台输出：登录成功
3.否则在控制台输出：登录信息错误！
'''
username = input('请输入您的用户名：')
password = input('请输入您的密码：')
if username == 'admin' and password == '123456':
    print('登录成功！')
else:
    print('登录信息错误！')

'''
练习3
1.获取用户输入的用户名
2.判断用户名是 admin 时，在控制台输出：欢迎 admin 登录！
3.用户名是 root 时，在控制台输出：欢迎 root 登录！
4.如果是其他信息，在控制台输出：查无此人！
'''
#方法1
username = input('请输入您的用户名：')
if username == 'admin' or username == 'root':
    print(f'欢迎{username}！')     #格式化输出，使用f字符串的格式化方法，见07_print函数.py
else:
    print('查无此人!')


#方法2：
username = input('请输入您的用户名：')
if str(username) == 'admin':
    print('欢迎admin！')
elif username == 'root':
    print('欢迎root！')
else:
    print('查无此人!')