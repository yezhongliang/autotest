'''
 for循环可以让指定的代码重复执行
 for循环可以遍历容器中的数据(
    遍历：从容器中吧数据一个一个取出来
    容器：可以简单理解为盒子，盒子中可以存放很多数据（字符串str，列表list，元组tuple，字典dict）
)
语法：
for 变量名 in 容器:
    重复执行的代码
1.for 和 in 都是关键字
2.容器中有多少个数据，循环就会执行多少次
3.每次循环。会将容器中的数据取出一个保存到 in 关键字前面的变量中
 '''
# 定义字符串
my_str = 'hello'
# 遍历字符串  字符串中有5个字符，循环就会执行5次
for i in my_str:  # 每次循环 i 的值为 字符串中的字符
    # 重复执行的代码
    print('hello,world')
print('---' * 10)

'''
for 做指定次数的循环
    for 变量 in range(n):
        重复执行的代码
1.range()是 python 中的函数，作用可以使用 [0,n)之间的整数，不包含 n 的，一共有 n 个数字，所以这个循环 循环 n 次
2.想让 for 循环多少次， n 就写几
3.变量的值 也是每次循环从[0,n）取出一个值，第一次取的是 0，最后一次取的是 n-1
'''
for i in range(5):
    print(i)
print('---' * 10)

'''
range()变形
需求：使用 for 循环获取 5 到 10 之间的数字
for 变量 in range(a,b):
    重复执行的代码
# range(a,b)    生成从[a,b)之间的整数数字，不包含 b
'''
for i in range(5, 11):
    print(i)
print('---' * 10)

'''
break 和 continue
break 和 continue 是 python 中的两个关键字，只能在循环中使用
break：终止循环，代码执行遇到break，循环不再执行，立即结束
continue：跳过本次循环，代码遇到continue，本次循环剩下的代码不再执行，继续下一次循环
'''
# 1.获取输入的字符串
result = input('请输入一个字符串：')
# 2.遍历打印字符串
for i in result:
    # 3.在遍历时，如果这个字符是 e,不打印
    if i == 'e':
        continue
    print(i)
