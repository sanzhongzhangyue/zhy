#py 中变量本身没有固定的数据类型，变量的指向对象有类型，变量的类型由他所指向的对象决定。
x=123  #变量x 指向对象123  也就是给对象123起了一个名字  x ,变量就是对象的标识，不是对象本身，如：姓名   和  具体的人 。
str=x.__str__() # 返回  字符串对象。
123  #会在内存中存在，py 会在内存创建-5---256 的小整数数据区 常驻。 如：123456 没有变量指向，会被当垃圾回收。
's'  #这样展现的，一眼就能识别出值和类型的数据叫字面量
print(type(str))
d=123
print(id(x)==id(d))
123
'a'
True
False
3.14
(1,3,)
(2)  #是 int 2  而 （2，） 2，是元组。py 中没有逗号表达式  2，3，5，  是元组
[1,3,45]
{'q':2,'e':"234k"}
lambda a:2*a
id(x)
{2,3,4}
a=d=123  #赋值表达式
ob={"a":"","b":""}  #空字典对象
ob["a"]="34"
set() #空集合  如： list() []  tuple() ()  dict()  {}
print(tuple()==())  
tt=3,5,6
t1=(1,2,3).__add__(tt) # 元组拼接 
t2=(1,2)+(4,) #生产新列表
t3=[2,4].extend([3])  #t3 是none  改变的是原列表
print(isinstance(t3,list))# 先扩展  之后再追加
print(type(t3))
print(t3)
#[2,4].extend([3]).append(4) #error
l=[2,3,4]
l.append(3)  #l 追加 3 但返回是none.  不生产新的列表。
l.reverse()  #返回 none
print(t1+t2)
class student:
    school="第三中学"
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def introduce(self):
        print(f'"我叫："{self.name},"今年："{self.age}')
s1=student("lisi",24)
s2=student("张三",23)
s1.introduce()
def another():
    print (s1.name)
s1.introduce=another
s1.introduce()
print(type(student))
print(type(s1))
a=object()
def  aaa():
  pass

aaa.a=100
print(aaa.a)
student.gender=False
s1.bc=""
print(s1.bc)
def intr():
    pass


