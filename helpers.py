import string
import random

def random_string_latin(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def random_string_cyrillic(length):
    cyrillic_letters = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
    random_string = ''.join(random.choice(cyrillic_letters) for _ in range(length - 1))
    return random_string.capitalize()

def random_email():
    random_part = ''.join(random.choices(string.ascii_lowercase, k=7))
    email = f"test_{random_part}@ya.ru"
    return email

def generate_user_data():
    name = random_string_cyrillic(8)
    last_name = random_string_cyrillic(12)
    username = random_string_latin(7)
    email = random_email()
    password = random_string_latin(10)
    user_data = {
        "name": name,
        "last_name": last_name,
        "username": username,
        "email": email,
        "password": password
    }
    return user_data