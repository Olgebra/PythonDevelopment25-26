import argparse
from cowsay import cowsay


def concat_two_cows(cow1, cow2):
    lines1 = cow1.split("\n")
    lines2 = cow2.split("\n")
    width1 = max(map(len, lines1))

    result = []
    for l1, l2 in zip(lines1, lines2):
        result.append(l1 + " " * (width1 - len(l1) + 1) + l2)

    return "\n".join(result)


parser = argparse.ArgumentParser()
parser.add_argument("message1")
parser.add_argument("message2")

args = parser.parse_args()

cow1 = cowsay(args.message1)
cow2 = cowsay(args.message2)

print(concat_two_cows(cow1, cow2))