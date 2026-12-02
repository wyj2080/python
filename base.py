#变量区别大小写，字母或下划线开头
name = "root"
print(name)
w1 = "h" + "a"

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

#整除向下取整
print(-10//3)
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
for t in tuTmp:
    print(t)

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

