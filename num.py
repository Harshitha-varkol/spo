# a=100
# if a%2==0:
#     print("even_number")
# else:
#     print("odd_numbers")    

# print("even_numbers")
# a=int(input("enter the number"))
# for i in range(1,a+1):
#     if i%2==0:
#         print("the number", i ,"is even number")
    
# print("odd_numbers")
# a=int(input("enter the number"))
# for i in range(1,a+1):
#     if i%2!=0:
#         print("the number", i ,"is odd number")
        


# print("prime_numbers")
# a=100
# for i in range(2,a+1):
#     count=0
#     for j in range(1,i+1):
#         if i%j==0:
#             count+=1
#     if count==2:
#         print(i,"is prime number")            

# a=40
# b=20
# c=input("enter the operator:")
# if c=="+":
#     print("the sum of the two numbers is",a+b)
# elif c=="-":
#     print("the substraction of two numbers is",a-b)    
# elif c=="*":
#     print("the multiplication of two numbers is",a*b)
# elif c=="%":
#     print("the reminder of two numbers is",a%b)
# elif c=="/":
#     print("the divison of two numbers is",a/b)        
# else:
#     print("the opeartor is invalid")    



# a=int(input("enter the number:"))
# for i in range(1,11):
#     print(a,"*",i,"=",a*i)

# a=100
# for i in range(1,a+1):
#     print(i**3)


# a=30
# b=50


# a=a+b
# b=a-b
# a=a-b
# print(b,a)


# a=100
# b=200

# a=a+b
# b=a-b
# a=a-b
# print(a,b)

# a=200
# b=300

# temp=a
# a=b
# b=temp
# print(a,b)


# print("even_numbers in agiven range")
# a=100
# for i in range(1,a+1):
#     if i%2==0:
#         print(i)

# a=int(input("enter the first number"))
# b=int(input("enter the second number"))
# if a>b:
#     print(a,"is the greater than",b)
# else:
#     print(b,"is greater than",a)


# a=66
# count=0
# for i in range(1,a+1):
#     if a%i==0:
#         count+=1
# if count==2:
#     print("prime number")
# else:
#     print("not prime")            



# a=0
# b=1
# for i in range(1,15):
#     a,b=a+b,b
# print(a)

# num=int(input("enter the number"))
# if num%3==0 and num%5==0 and num%10!=0:
#     print("yes")
# else:
#     print("no")    


# a=0
# b=1
# print(a)
# for i in range(1,15):
#     a,b=b,a+b
#     print(a)

# a=5
# fact=1
# for i in range(1,a+1):
#     fact*=i
# print(fact)    

# num=int(input("enter the  number"))
# no=num
# rev=0
# while num>0:
#     rem=num%10
#     rev=rev*10+rem
#     num=num//10
# if no==rev:
#     print("its a palindrome")
# else:
#     print("its not a palindrome")    

# num=int(input("enter the number:"))
# for i in range(1,num+1):
#     rev=0
#     no=i
#     while no>0:
#         rem=no%10
#         rev=rev*10+rem
#         no=no//10
#     if i==rev:
#         print(i,"is a palindrome number")    

# num=int(input("enter the number:"))
# no=str(num)
# count=0
# sum=0
# for i in "no":
#     sum=i*3
#     count+=sum
# print(count)    

# num=153
# no=str(num)
# count=0
# for i in no:
#     sum=int(i)**3
#     count+=(sum)
# if num==count:
#     print("its a amstrong number")
# else:
#     print("its not a amstrong number")
# print(count)

# num=1000
# for i in range(1,num+1):
#     count=0
#     no=i
#     while no>0:
#         rem=no%10
#         sum=rem**3
#         count+=sum
#         no=no//10
#     if count==i:
#         print(i)        


# print("count the number of digits in a given number")

# num=int(input("enter the number"))
# count=0
# while num>0:
#     rem=num%10
#     count+=rem
#     num=num//10
# print(count)    


# num=int(input("enter the number"))
# count=0
# while num>0:
#     rem=num%10
#     count+=1
#     num=num//10
# print(count)    


# print("finding the odd numbers in the given numbers")

# num=85459731
# while num>0:
#     rem=num%10
#     if rem%2!=0:
#         print(rem)
#         num=num//10

# num=8426
# while num>0:
#     rem=num%10
#     if rem%2==0:
#         print(rem)
#         num=num//10        







# l=[3,4,5,67,89,43,56]
# target=89
# for i in range(len(l)+1):
#     if l[i]==target:
#         print("the targeted number is",l[i])
#         break
# else:
#     print("the number not found")    


# numbers = [10, 20, 30, 40, 50, 60]
# target = 40

# for i in range(len(numbers)):
#     if numbers[i] == target:
#         print("Element found at index", i)
#         break
# else:
#     print("Element not found")    



# l=[3,4,5,7,4,9,3,88,65,909090,76,444477777]
# max=l[0]
# for i in range(len(l)):
#     if max<l[i]:
#         max=l[i]
# print(max)        


l=[3,4,5,7,4,9,3,88,65,909090,76,444477777]
min=l[0]
for i in range(len(l)):
    if min>l[i]:
        print(i) 
