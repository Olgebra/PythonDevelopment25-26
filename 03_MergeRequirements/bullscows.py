import os
import sys
import random
import argparse
import urllib
import validators


def bullscows(guess: str, riddle: str) -> (int, int):
    if len(guess) != len(riddle):
        raise ValueError("Параметры `guess` и `riddle` должны быть одной длины")

    length = len(riddle)
    letters = list(riddle)

    bulls = 0
    for i in range(length):
        if guess[i] == riddle[i]:
            bulls += 1
        if guess[i] in letters:
            letters.remove(guess[i])

    cows = length - len(letters) - bulls

    return bulls, cows


def gameplay(ask: callable, inform: callable, words: list[str]) -> int:
    riddle = random.choice(words)

    n_attempts = 0
    while True:
        guess = ask("Введите слово: ", words)
        try:
            bulls, cows = bullscows(guess, riddle)
        except ValueError as e:
            print(e)
            continue
        n_attempts += 1
        if guess == riddle:
            break
        inform("Быки: {}, Коровы: {}", bulls, cows)

    return n_attempts

