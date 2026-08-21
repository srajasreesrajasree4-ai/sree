# numbers=[10,2,4,5,87]
# smallest = numbers[0]
# for n in numbers:
#     if n < smallest:
#         smallest = n
#         print(smallest)
        
# stack = []
# stack.append(90)
# stack.append(78)
# stack.append(21)
# print(stack)
# item = stack.pop()
# print(item)
# print

# queue = []
# queue.append("harsh")
# queue.append("arav")
# queue.append("anjali")
# person = queue.pop(1)
# print(person)
# print(queue)

# a = int(input("enter number a:")) 
# b = int(input("enter number b:"))
# operator =input("enter operator: ")
# if operator == "+" :
#     print(a + b) 
# elif operator == "-":
#     print(a - b)
# elif operator == "*":
#     print(a * b)
# elif operator == "/":
#     print(a / b)  

# year =int(input("enter year:"))
# if year % 4 == 0:
#     print("this is a leap year")
# else:
#     print("not a leap year")

# a = int(input("enter number a :"))
# b = int(input("enter number b :"))
# a,b == b,a
# print(b)
# print(a)

# num = [12,43,55,10]
# largest = num[0]
# second_largest = num[1]
# for n in num:
#     if n > largest:
#         second_largest = largest
#         largest = n
# print(second_largest)

# text = input ("enter string:")
# d={}
# for  ch in text:
#     d[ch] = 0
# for ch in text:
#     d[ch] = d[ch] + 1
# print(d)    

# n = 5
# for i in range(1, n+1):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()
# linked list
# even = []
# for n in range(1,21):
#     if n % 2 == 0:
#         even.append(n)
# print("even numbers:",even)
# print("count:",len(even))

# numbers=[10,2,4,5,87]
# smallest = numbers[0]
# for n in numbers:
#     if n < smallest:
#         smallest = n
#         print(smallest)
# num = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]        
# num.reverse()
# print(num)

# num = list(range(1,21))
# num.reverse()
# print(num)


# n=int(input('enter  number:'))
# i = 2
# for i in range(2,n):
#     if n % i == 0:
#         print("not prime")
#         break
# else:
#     print("prime")

# n=int(input("enter number:"))
# divisor =int(input("enter divisor:"))
# if n % divisor == 0:
#     print("divisible")
# else:
#     print("not divisible")


# list = [10,-5,3,-1,7,0,-2,8]
# for i in list :
#     if i > 0 :
#         print(i)
    
# list = [100,-5,32,-100,750,0,-2,81]
# count = 0
# for i in list:
#     if i > 10:
#         count += 1 
# print("count = ",count)

# list =[1,-2,4,5,2]
# sum = 0
# for i in list:
#     if i > 0:
#         sum += i
# print("sum of positive numbers:",sum)
        
# n = [1,2,3,4,5,6,7,8,9,10]
# count = 0
# for i in n:
#     count += i
#     avg=count/len(n)
# print("avg of num:",avg)

# n = [1,2,3,4,5,6,7,8,9,10]
# print(sum(n) / (len(n)))

# #replacing
# list = [10,23,33,40,58,67,72,81,90,100]
# list[6]=75
# print(list)
# #even numbers
# list = [1,2,3,4,5,6,7,8,9,10]
# even = []
# odd = []
# for i in list:
#     if i % 2 == 0:
#         even = even+[i]
#         count += even
#     else:
#         odd = odd+[i]
# print("even numbers",even)
# print("odd numbers",odd)

# length of list
# list = [21,3,45]
# print(len(list))
# # #sum
# a = [1,2,3,4,5,6,7,8,9,0]
# b = [9,8,7,6,5,4,3,2,1,2]
# addn = a + b

# print(addn)
  
# #index
# list=[10,-5,3,-1,7,0,-2,8]
# print("index:",list.index(0)) 

# dictionary

# dic ={
#     "name":"harsh",
#     "age" : 25,
#     "profession":"chef",
#     "gender":"male"
# }
# dic["masters"] = ["chennai university"]
# dic["age"] = 28
# del dic["gender"]  
# print(dic)

# list = ["canvas","sketchs","acrylic paints","paint brush"]
# list.insert(1,"paper")
# list.append("pencil")
# list.remove("canvas")
# print(list)

# a = int(input("enter number:"))

# b = int(input("enter number:"))
# sum = a+b
# print("the sum of two numbers a and b:",sum)

# text = ("artificial intelligence")
# print("the number of characters in text",len(text))

# text = "hello, world!"
# def reverse_string(s):
#     return s[::-1]
# print(reverse_string(text))

# text1 = "hello,world!"
# text2 = "how are you"
# result = text1 + text2
# print(result)

# a = int(input("enter number:"))
# b = int(input("enter number:"))
# opt = input("enter operator:")
# if opt == '+':
#     print(a+b)
# elif opt == '-':
#     print(a-b)
# elif opt == '*':
#     print(a*b)
# elif opt == '/':
#     print(a/b)

# list1 = [10,30,48,876,86,88]
# list2 = [48,86,78,45,885]
# duplicates = []
# for n in list1:
#      if n in list2 and n not in duplicates:
#          duplicates.append(n)
# print(duplicates)
          
# list = [1,2,3,4,5,6,7,8,9,2,1,2,3,4,5,6,7,8,9,1]
# even = []
# count += even
# odd = []
# count
# for i in list:
#     if i % 2 == 0:
#         even = even +[i]
#     else:
#         odd = odd +[i]
# print("even numbers:")
# print("odd numbers:")

# list = [1,0,5,0,8,3,0]
# non_zero_elements = [x for x in list if  x != 0]
# print(non_zero_elements)


# num = [10,3,43,23]
# num.sort()
# print(num)

# list = [-1,5,-7,8,3,-2,0]
# even = []
# odd = []
# for i in list:
#     if i % 2 == 0:
#         even = even + [i]
#     else:
#         odd = odd + [i]
# print(even)
# print(odd)

# l1 = [1,2,3,4,5]
# l2 = [1,2,3,8,7]
# l3 = [9,8,7,3,2]
# for i in l1:
#     if i in l2:
#         if i in l3:
#             print(i)
               
# n= int(input("enter number:"))
# even = []
# odd = []
# if n % 2 == 0:
#     even.append(n)
# else:
#     odd.append(n)
# print(even)
# print(odd)
        
        

# num = int(input("enter number:"))
# n = []
# if num % 5 == 0 and num % 2 == 0:
#         n.append(num)
# print(n)


# list = [1,2,3,4,5]
# list.append(9)
# list.remove(2)
# list.reverse()
# print(list)

# m = int(input("enter marks:"))
# if m <= 50:
#     print("average")
# elif m <= 75:
#         print("good")
# elif m > 75:
#         print("excellent")


    