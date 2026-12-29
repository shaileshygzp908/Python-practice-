#Write a Python program that takes three numbers from the user and prints the largest number.
'''num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
num3=int(input("Enter the third number:"))
if(num1>=num2 and num1>=num3):
    print(f"Largest number is:{num1}")
elif(num2>=num3 and num2>=num1):
        print(f"Largest number is:{num2}")
elif(num1==num2==num3):
        print(f"Equal number is:{num2}")
else:
    print(f"Largest number is:{num3}")
'''
#Write a Python program that takes one number from the user and checks whether it is:
#1. Positive
#2. Negative
#3. Zero
try:
   number=int(input("Enter the number:"))
   if(number>0):
      print(f"{number} is positive" )
   elif(number<0):
    print(f"{number} is negative" )
   else:
    print(f"{number} is zero" )
except ValueError:
   print("I think you enter string or float value ") 

          
      
        
          
   