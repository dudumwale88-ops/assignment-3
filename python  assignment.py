Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> def classify_number():
...     while True:
...         try:
...             num = int(input("Enter an integer: "))
...             if num > 0:
...                 return "Positive"
...             elif num < 0:
...                 return "Negative"
...             else:
...                 return "Zero"
...         except ValueError:
...             print("Invalid input. Please enter a valid integer.")
... 
... def calculate_average(*args):
...     """
...     Calculate the average of given numbers.
...     """
...     return sum(args) / len(args) if args else 0
... 
... while True:
...     try:
...         number = int(input("Enter a number: "))
...         print("You entered:", number)
...         break
...     except ValueError:
...         print("Error: Please enter a valid integer.")
... 
... names = ["Alice", "Bob", "Charlie", "Diana"]
... with open("names.txt", "w") as f:
...     for name in names:
...         f.write(name + "\n")
... with open("names.txt", "r") as f:
...     for line in f:
...         print(line.strip())
... 
... celsius = [0, 20, 37, 100]
... fahrenheit = list(map(lambda c: c * 9/5 + 32, celsius))
print(fahrenheit)

def divide_numbers(numerator, denominator):
    try:
        return numerator / denominator
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except TypeError:
        print("Error: Both inputs must be numbers.")

class NegativeNumberError(Exception):
    pass

def check_positive(num):
    if num < 0:
        raise NegativeNumberError("Negative number not allowed.")
    return True

try:
    check_positive(-5)
except NegativeNumberError as e:
    print(e)

import random
numbers = [random.randint(1, 100) for _ in range(10)]
average = sum(numbers) / len(numbers)
print(numbers)
print(average)

import re
text = "Contact us at example@test.com or support@domain.org."
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
print(emails)
date = "2025-09-15"
if re.match(r"^\d{4}-\d{2}-\d{2}$", date):
    print("Valid date format")
else:
    print("Invalid date format")
sentence = "I love Python. Python is great!"
new_sentence = re.sub(r"Python", "Java", sentence)
print(new_sentence)
split_text = re.split(r"\W+", "Hello, world! Python-3 is fun.")
print(split_text)

# Server (server.py)
# import socket
# server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# server.bind(("localhost", 12345))
# server.listen(1)
# conn, addr = server.accept()
# conn.sendall(b"Hello from server!")
# conn.close()

# Client (client.py)
# import socket
# client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# client.connect(("localhost", 12345))
# message = client.recv(1024)
# print(message.decode())
# client.close()

import requests
response = requests.get("https://api.github.com")
print(response.status_code)
print(response.json())

import sqlite3
conn = sqlite3.connect("mydb.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER, name TEXT)")
conn.commit()
