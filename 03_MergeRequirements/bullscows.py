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

