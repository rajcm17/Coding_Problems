# Question 1: Reverse a String Without Using a Built-in Reverse Function

# text = input("enter the string:")
# reverse =""
# for char in text:
#     reverse = char+reverse

# print("Oringin string:",text)    
# print("reverse string:",reverse)    

# Question 1:Using a Built-in Reverse Function
# text = input("Enter the string: ")
# rever = text[::-1]
# print(rever)

# text = input("enter the Text:")
# reverse = "".join(reversed(text))
# print(reverse)

# Question 2: Check Whether a String or Number Is a Palindrome
#  --- using slicing method----
# txt = input("Enter the txt:")
# if txt.lower() == txt.lower()[::-1]:
#     print("Palindrom")
# else:
#     print("Not Palindrome")  

#---- without slicing----
# text = input("Enter the text:")
# sml = text.lower()
# revers = ""
# for char in sml:
#     revers = char + revers
# if sml == revers:
#     print("Palindrom")    
# else:
#     print("non Palindrom")    

# Question 3: Find the Largest and Smallest Elements in an Array    
# num_value = input("Eter array:")
# arr = list(map(int, num_value.replace(',','').split()))
# large = arr[0]
# small = arr[0]

# for i in arr:
#     if i > large:
#         large = i
#     if i < small:
#         small = i

# print("array:", arr)
# print("Small:",small)
# print("large:",large)  

#------Using max() and min()------
# num =input("Enter the array:")
# arr = list(map(int,num.replace(',','').split()))

# largest = max(arr)
# small = min(arr)

# print("Array:",arr)
# print("largest:",largest)
# print("smallest:",small)

# ---- using sorting ----
# num = input("Enter the value:")
# arr = list(map(int,num.replace(',','').split()))

# sorted_value = sorted(arr)
# small = sorted_value[0]
# large = sorted_value[-1]

# print("array:",arr)
# print("Smallest:",small)
# print("largest:",large)

# Question 4: Find Duplicate Elements in an Array
# num = input("Enter the values:")
# arr = list(map(int,num.replace(",",'').split()))

# print("Array",arr)
# print("duplicate element:")

# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#         if arr[i] == arr[j]:
#             print(arr[i])
#             break

# num = input("Enter the values:")
# arr = list(map(int,num.replace(",",'').split()))
# seen = set()
# duplicate = set()

# for num in arr:
#     if num in seen:
#         duplicate.add(num)
#     else:
#         seen.add(num)

# print("Duplicarte_Value:",duplicate)        

#Question 5: Find the Second-Largest Element Without Sorting

# num = input("enter the values:")
# arr = list(map(int,num.replace(',','').split()))

# unique_value = set(arr)

# largest_value = max(unique_value)
# unique_value.remove(largest_value)
# second_Large_valu =max(unique_value)

# print("second_large is:", second_Large_valu)

#------Sorting method------
# num = input("enter the values:")
# arr = list(map(int,num.replace(',','').split()))

# sorted_arr =sorted(set(arr))
# print(sorted_arr) # aditional to check the sorted value, no need

# largest_ = sorted_arr[-1]
# sorted_arr.remove(largest_)
# second_ = sorted_arr[-1]
# print("second_large:",second_)

#Question 6: Check Whether a Number Is Prime
# num = int(input("Enter the number:"))    
# if num <= 1:
#     print("not prime number and enter greater then 2")
# elif num == 2:
#     print("Prime number")    
# else:
#     for i in range(2, int(num**0.5)+1):
#         if num % i == 0:
#             print("Not prime")
#             break
#     else:
#         print("prime")    
# # --- counting Division -----
# num = int(input("Enter thre value:"))
# count = 0
# for i in range(1, num+1):
#     if num % i ==0:
#         count +=1

# if count ==2:
#     print("prime")        
# else:
#     print("Not Prime")    

# num = int(input("Enter the number:"))
# if num <= 1:
#     is_prime = False
# elif num == 2:
#     is_prime = True
# elif num % 2 == 0:
#     is_prime = False
# else:
#     is_prime = True
#     for i in range(3, int(num**0.5)+1,2):
#         if num %i ==0:
#             is_prime =False
#             break
# print("prime"if is_prime else "not prime") 

#Question 7: Print the First N Numbers of the Fibonacci Series
# num = int(input("eneter the numver:"))
# a, b = 0,1
# if num <= 1:
#     print("print greater then 1")
# else:
#    for i in range(num):
#         print(a, end =" ")
#         a, b = b, a+b

# Fibonacci series

# n = int(input("Enter the number of terms: "))

# a = 0
# b = 1

# if n <= 0:
#     print("Please enter a positive number")
# else:
#     for i in range(n):
#         print(a, end=" ")

#         c = a + b
#         a = b
#         b = c

# Question 8: Find the Factorial of a Number Using Recursion
# num = int(input("enter the the number:"))
# factorial =1
# for i in range(1,num+1):
#     factorial*=i
# print(factorial)    

# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)

# n = int(input("Enter the value:"))    

# if n<0:
#     print("please enter the passitive number")
# else:
#     print(factorial(n))
        