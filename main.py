import random

symbols = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
password_length = int(input("Какой длины нужен пароль?"))
password = ""

for i in range(password_length):
    password += random.choice(symbols)
print(password)
