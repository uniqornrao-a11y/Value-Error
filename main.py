#Write a program to understand how the value error exception works?
try:
    num1=int(input("Enter the first number: "))
    num2=int(input("Enter the second number: "))
    print(f"{num1} divided by {num2} is {num1//num2} remainder {num1%num2}")
except:
    print("That is an invalid input")
finally:
    print("Done!")