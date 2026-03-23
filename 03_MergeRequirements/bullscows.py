import os
import sys
import random
import argparse
import urllib
import validators
from cowsay import cowsay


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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog=os.path.basename(sys.argv[0]),
        description="Run bullscows game",
    )
    parser.add_argument(
        "dict_name",
        help="Vocabulary to use."
    )
    parser.add_argument(
        "len", default=5, nargs="?",
        help="Length of used words. If not given, 5 is used."
    )
    args = parser.parse_args()

    req_len = int(args.len)

    is_url = validators.url(args.dict_name)
    if is_url:
        data = urllib.request.urlopen(args.dict_name).read().decode("utf-8")
    else:
        with open(args.dict_name, "r") as dict_file:
            data = dict_file.read()
    dct = [word for word in data.split() if len(word) == req_len]

    def ask(prompt: str, valid: list[str] = None) -> str:
        while True:
            print(cowsay(prompt))
            guess = input()
            if len(guess) != int(req_len):
                print(f"Длина слова должна быть равна {req_len}")
            elif (valid is not None) and (guess not in valid):
                print("Слово отсутствует в словаре")
            else:
                return guess

    def inform(format_string: str, bulls: int, cows: int) -> None:
        print(cowsay(format_string.format(bulls, cows)))

    n_attempts = gameplay(ask, inform, dct)
    print(n_attempts)
