#checking if the number entered by the user is an armstrong number
num=int(input("please eneter the no. u want to find:"))
temp=num
sum=0
#finding the cube of each number
while temp>0:
    remainder=temp%10
    sum+=remainder**3
    temp=temp//10
#checking if the number is armstrong 
if sum==num:
    print("the number you have chosen is an armstrong number")
else:
    print("the number is not armstrong")