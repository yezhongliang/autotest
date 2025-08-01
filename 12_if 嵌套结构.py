'''
if 嵌套，是指在一个 if 中嵌套另外一个 if
使用场景：
判断条件存在递进关系（只有第一个条件满足，才会判断第二个条件）

if 判断条件1：
    判断条件1成立，执行的代码
    if 判断条件2：
        判断条件2成立，执行的代码
    else：
        判断条件2不成立，执行的代码
else：
    判断条件1不成立，执行的代码
'''

'''
#练习1
# 取款机取钱过程，假定密码是123456，账户余额为10000
pwd = '123456'
money = 10000
# 1.提示用户输入密码
password = input('请输入您的密码：')
# 2.判断密码是否正确
if password == pwd:
    print('密码正确')
    # 3.密码正确后，提示输入取款的金额
    get_money = int(input('请输入您要取款的金额：'))
    # 4.判断取款的金额和余额的关系
    if money >= get_money:
        print('取款成功！')
    else:
        print('余额不足！')
else:
    print('密码输入错误！')
'''

'''
# 练习2
# 假定某网站用户名固定为 'admin'，密码固定为'123456'，验证码固定为'8888'
# 1.获取用户输入的用户名，密码和验证码
username = input('请输入您的用户名：')
pwd = input('请输入您的密码：')
code = input('请输入您的验证码：')
# 2.先判断验证码是否正确，如果正确打印输出验证码正确，
if code == '8888':
    print('验证码正确！')
    # 3.再判断用户名和密码是否正确
    if username == 'admin' and  pwd == '123456':
        print('用户名、密码正确，登录成功！')
    else:
        print('用户名或密码输入错误！')
# 4.如果验证码不正确，直接输出：验证码不正确，请重新输入！
else:
    print('验证码错误，请重新输入!')
'''

'''
练习3：猜拳游戏
随机出拳
案例中需要电脑随机出拳，即随机出 1 2 3
再python中想要获得整数数字可以使用如下方法：
1.导入随机数工具包
import random
2.使用工具包中的工具产生制定范围内的数字
random.random(a,b) #产生[a,b]之间的随机整数，包含a b 的

import random   #这行代码习惯性的放在第一行
num = random.randint(1,3)
print(num)
'''
import random

# 1.自己出拳（石头（1）/剪刀（2）/布（3））input(player)
player = int(input('请出拳（石头（1）/剪刀（2）/布（3））：'))   #类型转换int
# 2.电脑（computer）随机出拳（使用随机数模块完成）
computer = random.randint(1, 3)
# 3.判断输赢
# 3.1.玩家胜利
if player == int(1) or player == int(2) or player == int(3):    #限制只能输入1 2 3
    if (player == 1 and computer == 2) or (player == 2 and computer == 3) or (player == 3 and computer == 1):
        print('恭喜您获得胜利')
    # 3.2.平局 player == computer
    elif player == computer:
        print('平局')
    # 3.3.玩家输了 else
    else:
        print('你输了，不要放弃，再来一局吧')
else:
    print('请不要输入1、2、3以外的数字')