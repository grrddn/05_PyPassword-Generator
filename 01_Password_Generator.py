import random
print(''' 


Welcome to the PyPassword Generator


''')

password_length = input("How many characters would you like in your password? \n")
password_numbers = input("How many numbers would you like? \n")
password_symbols = input("How many symbols would you like? \n")

password_length = int(password_length)
password_numbers = int(password_numbers)
password_symbols = int(password_symbols)

password_length = password_length - password_numbers - password_symbols

letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['#','$','%','&','/','(',')','=','*','/','-','+']

password = ""

for i in range(password_length):
  password += random.choice(letters)

for i in range(password_numbers):
  password += random.choice(numbers)

for i in range(password_symbols):
  password += random.choice(symbols)

password = list(password)
random.shuffle(password)
password = "".join(password)

print(f"Your password is: {password}")