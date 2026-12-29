#Your task
#Write a Python program to remove duplicate elements from a list
#  without using set().
list=[]
unique=[]
for i in range(5):
    num1=int(input("Enter the number:"))
    list.append(num1)
    
for dup in list:
    if dup not in unique:
       unique.append(dup)
print(unique)
#Write a Python program to find the second-largest number without using sort()
#  or max().
largest=list[0]
second_large=list[0]
for num in list:
    if largest<num :
        second_large=largest
        largest=num
    elif num>second_large and num != largest:
        second_large=num
        
print(second_large)
# smallest no 
smallest=list[0]
second_smallest=list[0]
for num1 in list:
    if smallest>num:
        second_smallest=smallest
        smallest=num
    elif num<second_smallest and num!=smallest:
        second_smallest=num
print(second_smallest) 
         
