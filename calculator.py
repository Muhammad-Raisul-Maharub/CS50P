'''a = input("Enter a number: ")
b = input("Enter another number: ")     #Concatinating Strings

c = a + b
print(c) '''


'''a = input("Enter a number: ")
b = input("Enter another number: ")   #Adding two numbers

c = int(a) + int(b)
print(c)'''


'''a = int(input("Enter a number: "))
b = int(input("Enter another number: "))   #Adding two numbers

print(a + b)'''

'''a = float(input("Enter a number: "))
b = float(input("Enter another number: "))   #Adding two numbers
c = a + b
print(c)'''

#Rounding off the numbers
'''a = float(input("Enter a number: "))
b = float(input("Enter another number: "))   #Adding two numbers
c = a + b
print(round(c))'''

'''a = float(input("Enter a number: "))
b = float(input("Enter another number: "))   #Adding two numbers and formatting the string
c = a + b
print(f"{c:,}")'''

'''a = float(input("Enter a number: "))
b = float(input("Enter another number: "))   #Dividing two numbers and rounding off the result
c = (round(a / b, 2))
print(c)'''

'''a = float(input("Enter a number: "))
b = float(input("Enter another number: "))   #Dividing two numbers and formatting the result
c = (a / b)
print(f"{c:,.2f}")'''

#Using a function to perform the calculation
def main():
    a = int(input("Enter a number: "))
    print("a squared is ", square(a))

def square(n):
    return pow (n, 2)

main()
