'''Next Question: Count the Frequency of Each Element in a List
Write a Python program to count how many times each number appears in a list.

Input:'''

list=[1,2,3,4,4,4,4,3,2,3,2,2,1,1,2,2]
frequency={}
ap2=0
ap1=0
ap3=0
ap4=0
for i in range(len(list)):
    if i==2:
        ap2+=1
        frequency[i]=ap2
    elif i==3:
        ap3+=1
        frequency [i]=ap3
    elif i==4:
            ap4+=1 
            frequency[i]=ap4
    elif i==1:
            ap1+=1
            frequency[i]=ap1
print("your dictonaries is",frequency)     
for j in frequency.items():      
     print(j)         
numbers = [1, 2, 3, 4, 4, 4, 4, 3, 2, 3, 2, 2, 1, 1, 2, 2]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print(frequency)
#. Next practice question
#Write a program to count the frequency of each character in a string.
text="banana"
'''freq={}
for m in text:
    if m in freq:
        freq[m]+=1
    else:
        freq[m]=1
print(freq)         '''   
text1= "python is easy python is powerful"
words=text1.split()
print(words)
fre={}
for word in words:
    if word in fre:
        fre[word]+=1
    else:    
        fre[word]=1
print(fre)        
# my method 
text2 = "python is easy python is powerful"

words = text2.split()

occu = {}

py = 0
is_ = 0
easy_ = 0
powe_ = 0

for find in words:
    if find == 'python':
        py += 1
        occu[find] = py

    elif find == 'is':
        is_ += 1
        occu[find] = is_

    elif find == 'easy':
        easy_ += 1
        occu[find] = easy_

    elif find == 'powerful':
        powe_ += 1
        occu[find] = powe_

print(occu)
text3= "cat dog cat bird dog cat"
words= text3.split()
frequency1={}
for word1 in words:
    if word1 in frequency1:
        frequency1[word1]+=1
    else:
        frequency1[word1]=1
print(frequency1)            
