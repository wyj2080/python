#变量区别大小写，字母或下划线开头
name = "root"
print(name)
w1 = "h" + "a"
# 6种标准数据类型，Number，String，bool，List，Tuple，Set，Dictionary


# 单行注释，多行三个"""，或'''

# 字符串
ss = """第一行
第二行
第三行"""
print(ss)
ss = r"aaa/na\aa"
print(ss)

#一行多个
s=1;ss=2;sss=3
s, ss, sss = 1, 2, 3

# 导入整个模块用.调用
import logging
logging.exception("eeee")

# 从datetime模块导入后面两个
from datetime import datetime, date

#替换换行符
print(w1, end = "\n")
#password = input()
print("a"+"b")
print("a","b")
print("2*4=", 2*4, sep = "")

#数字太长方便看
baiyi = 100_0000_0000
print(baiyi)
if True:
    print("true")
else:
    print("false")

print(-10//3) #整除向下取整
print(2**10) # 2的10次方

#变量替换
print("用户%s在%s买了%s件衣服" % ("A", "商店", "3"))

#list
arr = ["A", "B", 3, "D"]
print(len(arr))
print(arr[-1]) #-1倒数第一个，-2以此类推
arr.insert(0, "a")
arr.pop(1) #不写就是最后一个
print(arr)
#tuple 不可变数组
tuList = (1, 2, 3)
tuTmp = ["A", "B"]
tuList2 = (1, 2, tuTmp)
tuTmp.append("C")
print(tuList2)
print("list包含", 1 in [1,2,3])

#for
intArr = [1,2,3]
intSum = 0
for t in intArr:
    intSum += t
print("合计", intSum)
for t in range(3):
    print("循环3次")
#range()得到range对象，遍历时逐个计算，想得到数组list(range(3))
print(list(range(3)))

intSum = 6
while intSum > 0:
    if intSum < 5: break
    intSum -= 5
print("while:", intSum)

#dict也就是map
m = {"key1": "value1", "key2": "value2"}
m['key1'] = "vvv"
print("key1:", m.get("key1", "defaultValue"))
m.pop("key2")#删除key
print(m)
for k, v in m.items():
    print(k, v)
#默认值dict， 3.7起key有顺序，比较dict用==，和OrderedDict区别是==时dict顺序不一样也能等上
from collections import defaultdict, OrderedDict
m = defaultdict(lambda: "defaultDict")
#set 就是没有值的dict {1,2,3}
print("set包含", 1 in {1,2,3})
setTmp = set([3, 3, 2, 2, 0, 1])
print(list(setTmp))

#if else
age = "20"
age = int(age)
if age > 10:
    print(">10")
elif age < 10:
    print("<10")
else:
    print("10")
#match
match age:
    case x if x < 10: print("x < 10")
    case 10 | 20: print("or 20")
    case 20: print("20")
    case _:  print("default")

#自带函数
print("abs", abs(-20.2))
print("max", max(-20.2, 2))
print("int", int(-20.2))
print("str", str(-20.2))

#定义方法
def func(x):
    print(x)
    print("func")
    return
func("")
if 2 > 1:
    pass

#过滤
def filterAge(x):
    return x > 10
print(list(filter(filterAge, range(20))))

#类
class Item:
    name = None
    age = None
    # __slots__ = ('name', 'age')  # 用tuple定义允许绑定的属性名称，仅本类
    # def __init__(self, name, age, idCode): # 初始化对象
    #     self.name = name
    #     self.age = age
    #     self.__idCode = idCode #私有变量
    def exec(self):
        print("exec", self.name)

i = Item()
i.name = "ddd"
i.age=20
i.exec()
print(i.name)

# try catch
try:
    tArr = [1, 2]
    print(tArr[3])
except Exception as e:
    print("出现异常")
    # import logging
    # logging.exception(e)
finally:
    pass

#文件操作
try:
    # with自带关闭，'rb' 二进制文件
    with open('./test.txt', 'r') as file:
        print(file.read())
    with open('./test.txt', 'w') as file:
        file.write("aaa")
except Exception as e:
    print(e)

#日期时间
from datetime import datetime, date, timedelta
print(datetime.now())
print(date.today())
print(datetime.now().timestamp())
dt = datetime(2025, 5, 1, 10, 20, 30)
print(dt)
#字符串转日期
strDay = datetime.strptime('2025-6-1 16:20:02', '%Y-%m-%d %H:%M:%S')
print(strDay)
#日期转字符串
dayStr = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
print(dayStr)
now = datetime.now()
print(now + timedelta(hours=1))
print(now + timedelta(days=1))
print(now + timedelta(days=1, hours=1))