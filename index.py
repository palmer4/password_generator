import random
import string
import time

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""
    for _ in range(length):
        password += random.choice(characters)
    return password

length = int(input("Enter password length: "))
password = generate_password(length)
print("please wait, pinging available extraterrestrials...")
time.sleep(3)
print("a galopian from the Esroh planet says: ")
print(password)