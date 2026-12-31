## Based on Day 5 Project

from random import randint, choices, shuffle

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'] 
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'] 
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+'] 

def generate_password():
    
    password = []
    password.extend([letter for letter in choices(letters, k=randint(8, 10))])
    password.extend([symbol for symbol in choices(symbols, k=randint(2, 4))])
    password.extend([number for number in choices(numbers, k=randint(2, 4))])

    shuffle(password)

    return(''.join(password))