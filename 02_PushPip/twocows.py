import argparse
from cowsay import cowsay


def concat_two_cows(cow1, cow2):
    lines1 = cow1.split("\n")
    lines2 = cow2.split("\n")
    height1 = len(lines1)
    height2 = len(lines2)
    width1 = max(map(len, lines1))

    result = []
    i = j = 0

    while i < height1 - height2:
        result.append(lines1[i])
        i += 1

    while j < height2 - height1:
        result.append(" " * (width1 + 1) + lines2[j])
        j += 1

    while i < height1 and j < height2:
        l1 = lines1[i]
        l2 = lines2[j]
        result.append(l1 + " " * (width1 - len(l1) + 1) + l2)
        i += 1
        j += 1

    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", default="default")
    parser.add_argument("-F", default="default")
    parser.add_argument("-e", default="oo")
    parser.add_argument("-E", default="oo")
    parser.add_argument("-n", action="store_false")
    parser.add_argument("-N", action="store_false")
    parser.add_argument("message1")
    parser.add_argument("message2")

    args = parser.parse_args()

    cow1 = cowsay(args.message1, cow=args.f, eyes=args.e, wrap_text=args.n)
    cow2 = cowsay(args.message2, cow=args.F, eyes=args.E, wrap_text=args.N)

    print(concat_two_cows(cow1, cow2))


main()