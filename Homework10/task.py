#!/usr/bin/env python3
import random

def guess_number():
    secret_number = random.randint(1, 100)
    max_attempts = 5
    
    print ("Вгадайте число від 1 до 100. У вас 5 спроб.")
    for attempt in range(1, max_attempts + 1):
        guess = int(input(f"\nСпроба {attempt} з {max_attempts}. Введіть ваше число: "))
        if guess == secret_number:
            print("Ви вгадали правильне число.")
            return  
        elif guess > secret_number:
            print("Високо")
        else:
            print("Низько")
            
    print(f"\nУ вас закінчилися спроби. Правильний номер був {secret_number}.")

guess_number()
