def add(num1,num2):
 return num1+num2
def sub(num1,num2):
 return num1-num2
def multipy(num1,num2):
 return num1*num2
def div(num1,num2):
 return num1/num2
def avg(num1,num2):
 return (num1+num2)/2
print("please select a operation:"\
    "1.ADDITION\n"\
     "2.SUBTRACTION\n"\
     "3.MULTIPLICATION\n"\
     "4.DIVISION\n"\
     "5.AVERAGE\n" )
select=int(input("select a operation from 1,2,3,4 5:"))
number1=int(input("Enter first number:"))
number2=int(input("Enter second number:"))
if select==1:
    print(number1,"+",number2,"=",\
          add(number1,number2))
elif select==2:
    print(number1,"-",number2,"=",\
        sub(number1,number2))
elif select==3:
    print(number1,"*",number2,"=",\
        multipy(number1,number2))
elif select==4:
      print(number1,"/",number2,"=",\
        div(number1,number2))
elif select==5:
        print(number1,"+",number2,")","/","2","=",\
        avg(number1,number2))
else:
      print("invalid entry please try again")
