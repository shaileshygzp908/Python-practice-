# FIND OUN THE MOST FREQUENT NUMBER 
numbers = [2, 3, 2, 5, 3, 2, 4, 3, 3]
dict_={}

for i in numbers:
    if i in dict_:
        dict_[i]+=1
    else:
        dict_[i]=1
print(dict_)        
#creating another loop fot dictionaries 
higest=0
most_frequent=0
for key,value in dict_.items(): 
    if higest<value:
        higest=value
        most_frequent=key
print(f"highest frequency:{higest}")
print(f"highest frequent number is :{most_frequent}")
'''
Next Question: Separate Even and Odd Numbers Using a Dictionary
Write a Python program to separate even and odd
 numbers from a list and store them in a dictionary.
'''
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
dic={
    "even":[],
    "odd":[]
}
for i in numbers:
    if i%2==0:
        dic["even"].append(i)
        
    else:
        dic["odd"].append(i)
print(dic)         
'''
Next Question: Group Words by Their First Letter
Write a Python program to group words in a dictionary according to their first letter.
'''
words = ["apple", "ant", "banana", "ball", "cat", "car"]
dict_={
}
for word in words:
    first_letter=word[0]
print(first_letter)
print