'''
name = input("What's your name? ")
print("Hello, ", end="") # Positional Parameters
print(name)
'''
'''
 print("hello, \"friend\"")   # Separator
'''
'''
name = input("What's your name? ")
print(f"Hello, {name}")      # F-Strings
'''

'''
name = input("What's your name? ")

# Remove leading and trailing whitespace from strings
name = name.strip()

# Capitalize user's name
name = name.capitalize()

print(f"Hello, {name}")'''

'''
name = input("What's your name? ").strip().title()
# Remove whitespace from strings & Capitalize user's name

print(f"Hello, {name}") '''

'''name = input("What's your name? ").strip().title()
# Remove whitespace from strings & Capitalize user's name

# Split the name into parts
first, last = name.split()
print(f"Hello, {first}")'''


# Creating a Funtion

def hello(to):
    print("hello, to ", to)

name = input("What's your name? ")
hello(name)
