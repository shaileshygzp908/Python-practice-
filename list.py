'''4 – Find Even and Odd Numbers in a List.
Your task
Write a Python program that:
1. Takes 5 numbers from the user.
2. Stores them in a list.
3. Counts how many numbers are even.
4. Counts how many numbers are odd.
5. Prints both counts.'''
'''list1=[]
print(type(list1))
num1=int(input(" enter the number:"))
list1.append(num1)
num1=int(input(" enter the number:"))
list1.append(num1)
num1=int(input(" enter the number:"))
list1.append(num1)
num1=int(input(" enter the number:"))
list1.append(num1)
num1=int(input(" enter the number:"))
list1.append(num1)
odd_no=0
even=0
for i in list1:
    if i%2==1:
       odd_no+=1
    else:
        even+=1
print(f"occurance of odd number is:{odd_no}")          
print(f"occurance of even number is:{even}") 

       '''  
print("----------------------------------------------------------------------")
'''
list2=[]
for i in range(5):
    num2=int(input("Enter the number:"))
    list2.append(num2)
print(list2)    
even=0
odd=0
for list in list2:
    if list%2==0:
        even+=1
    else:
      odd+=1
print(f"occurance of even number is:{even}")          
print(f"occurance of odd number is:{odd}")         
print("sum of list element:")
sum=0
for j in list2:    
    sum+=j
print(sum)    
# find the larget in number in the list 
largest=list2[0]
for max in list2:
    if max>largest:
        largest=max
        
    else:
        largest=largest
print(largest)
# find the smallest in number in the list 
smallest_no=list2[0]
for min in list2:
    if min<smallest_no:
        smallest_no=min
    else :
        smallest_no =smallest_no
print(f"this {smallest_no} is smallest number in given list")            
''' 
'''
Question 8 – Count Positive, Negative and Zero Numbers
Now let's combine your previous concepts.

Given five numbers, write a program to count:
1. Positive numbers
2. Negative numbers
3. Zero numbers
'''
'''
positive=0
neg=0
zero=0
for check in list2:
    if check<0:
        neg+=1
    elif check>0:
        positive+=1
    else:
        zero+=1
print(f"positive number avaiable in list:{positive}")      
print(f"negative number avaiable in list:{neg}")                
print(f"zero avaiable in list:{zero}")                          

# print reverse list 
myNumber=[10,20,30,40,50]
reverse_list=[]
for reve in range(len(myNumber)-1,-1,-1):
    reverse_list.append(myNumber[reve])
print("original list  list is :",myNumber)        
print("reverse list is :",reverse_list)    
'''

# palindrome 
number=int(input("Enter the number "))
original=number
reverse=0
while number>0:
    digit=number%10
    reverse=reverse*10+digit
    number=number//10
if original==reverse:
    print("palindrome")
else:
    print("not palindrome")        
#2nd method
list=[1,2,3,4,1]
copy_list=list.copy()
copy_list.reverse()
if list==copy_list:
    print("palindrome")
else:
    print("not")    
