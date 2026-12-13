# print : الطباعة
print("Hello")
print("Iam Eng")
print("*")
print("**")
print("***")
print("****")
print("*****")
print("******")
#variabls(int,float,str)
age=18
print(age)
gpa=4.0
print(gpa)
College="Computers and Information Technology"
print(College)
name="Mohamed Saleh"
print(name)
grade_of_student="A+"
print(grade_of_student)
#concatenation (str+str)=correct /(str+int)=Error /(str+float)=Error
name="mohamed saleh"
print("Hello "+name)
gpa=4.0
print("my gpa is "+str(gpa))
print(type(gpa))
#qoute
qoute="\"Ahmed\""
print(qoute)
#\n (newline escape character)
print("Hello\n my name is mohamed")
#operations mathematical (+,-,/,*,%)
x=20
y=10
print(x+y)
print(x-y)
print(x*y)
print(x/y)
print(1000%1000)
print(100%101)
print(30%6)
#capital and small
name="Moha saleh ali ahmed"
print(name.lower())
print(name.upper())
print(name.capitalize())
print(name.title())
#boolean=True/False
print(10==11)
print(10>=11)
print(10<=11)
print(10>11)
print(10<11)
print(10!=11)
result=(10>5)
print(result)
#logical operators
# and/or/not
x=5
y=10
print(y>x and y>=x)
print(y>x or y<x)
print(not x>y)
# input data from user
print("enter your name")
name=input()
print("your name is "+(name))
age=int(input("enter your age :"))
print("your age is "+str((age)))
gpa=float(input("enter your gpa :"))
print("your gpa is "+str((gpa)))
#calculator app
print("| Welcome To Calculator App |")
num1 =float(input("enter your first number :"))
num2 = float(input("enter your second number :"))
print("| ---------------------------- |")
print("adding + :"+ str(num1+num2))
print("subtract - :"+ str(num1-num2))
print("multiply * :"+ str(num1*num2))
print("divide / :"+ str(num1/num2))
print("modulus % :"+ str(num1%num2))
#variable oberations math
x=10
x+=10
x+=20
print(x)
#if,elif,else (Conditions)
num1=float(input("enter first namber : "))
oper=input("inter your operation(+,-,*,/,%) : ")
num2=float(input("enter second number : "))
if oper=="+":
  result=num1+num2
  print(num1,"+", num2,"=",result)
elif oper=="-":
  result=num1-num2
  print(num1,"-", num2,"=",result)
elif oper=="*":
  result=num1*num2
  print(num1,"*", num2,"=",result)
elif oper=="/":
  if num2 != 0:
     result=num1/num2
     print(num1,"/", num2,"=",result)
  else:
    print("cant division by zero")
elif oper=="%":
  if num2 != 0:
    result=num1%num2
    print(num1,"%", num2,"=",result)
  else:
    print("cant division by zero")
else:
  print("invalid operation", oper)
#nested if
gender="female"
age=14
if gender=="male":
  print("gender : male")
  if age<=21:
    print("he is young boy")
elif gender=="female":
  print("gender : female")
  if age<=21:
    print("she is young girl")
# if with and , or
username=input("enter your user name: ")
pasword=input("enter your pasword: ")
if username=="Mohamed" and pasword=="1234":
  print("login succesful")
elif username=="Mohamed" or pasword=="1234":
  print("almost correct but one of the details is wrong")
else:
  print("Invalid input data")
has_invitation=input("Do you have an invitation?(yes/no): ")
is_formal=input("are wearing formal?(yes/no): ")
if has_invitation=='yes' and is_formal=="yes":
  print("you can enter")
elif has_invitation=='yes' or is_formal=="yes":
  print("Sorry, a condition was not met")
else:
  print("sorry you can not enter")
#lists
students=["mohamed","ali","ahmed","saleh"]
print(students)
print(students[0])
print(students[1])
print(students[2])
print(students[3])
fruits=["apple","banana","orange","grape"]
print("before ", fruits)
fruits[0]="mango"
print("after ", fruits)
#list (tool"append")
fruits2=["apple","banana","orange"]
print("before ", fruits2)
fruits2.append("kiwi")
print("after ", fruits2)
#list (tool"insert")
fruits2.insert(1,"mango")
print("after ", fruits2)
#list (tool"remove")
fruits2.remove("banana")
print("after ", fruits2)
#list (tool"delete\index")
del fruits2[0]
print("after ", fruits2)
#list (tool"pop"(delete))number or empty(index)
fruits2.pop()
print("after ", fruits2)
#loop : الحلقات التكرارية
#for in
for num in range(5):
  print(num)
for i in range(5):
  print("Hello, world!")
for nums in range(1,11):
  print(nums)
programming_language=("java")
for letter in programming_language:
  print(letter)
#جمع الارقام من 1 لحد 10
#1+2+3+4+5+6+7+8+9+10
total=0
for num in range(1,11):
  total+=num
  print("total =", total)
#loops : while
i=1
while i<=5:
  print(i)
  i+=1
print("end of loop")
i=0
while i<=10:
  print(i)
  i+=2
print("end of loop")
i=0
while i<3:
  print(i)
  i+=1
print("end of loop")
#for loop with list
numbers=[1,2,3,4,5]
for num in numbers:
  print(num)
grades=[75,82,60,49,90,28]
passed_students=0
for gra in grades:
  if gra>=50:
    passed_students+=1
print("number of students who passed " ,passed_students)
grades=[40,50,60,70,80,90]
new_grades=[]
for grade in grades:
  bouns=grade+10
  new_grades.append(bouns)
print("original grades : " ,grades)
print("grade after bouns : " ,new_grades)
#break and continue with (for / while) (loops)
names=["mohamed","ali","ahmed","saleh"]
for name in names:
  if name=="ahmed":
    print("break the loop")
    break
  print(name)
for i in range(1,6):
  if i==3:
    continue
  print(i)
i=0
while i<10:
  i+=1
  if i==3:
    continue
  if i==7:
    break
  print("i =",i)
#functions
def greet():
  print("Hello, world!")
greet()
#function with parameters
def say_hello(name,age,id):
  print("hello,your name is "+name)
  print("your age is "+str(age))
  print("your id is "+str(id))
say_hello("mohamed",18,12345)
def add_num(x,y):
  print("result = ",x+y)
add_num(5,15)
add_num(4,6)
def average(x,y,z):
  total=x+y+z
  avg=total/3
  print("average = ",avg)
average(15,12,30)
#function with return
def display():
  return "mohamed saleh"
name= display()
print(name)
def add(x,y):
  return x+y
result=add(10,20)
print("result = ", result)
def get_discount(price):
  return price*0.1
final_dis=get_discount(100)
print("final discount = ", final_dis)