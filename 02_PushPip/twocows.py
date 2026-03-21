import argparse
import os
import random
import sys

from cowsay import cowsay as _cowsay, cowthink as _cowthink, Option, list_cows, read_dot_cow

parser = argparse.ArgumentParser(
    prog=os.path.basename(sys.argv[0]),
    description="Generates an ASCII image of a cow saying the given text",
)

parser.add_argument(
    "-e",
    type=str,
    help="An eye string for 1st cow. This is ignored if a preset mode is given",
    dest="eyes1",
    default=Option.eyes,
    metavar="eye_string1",
)
parser.add_argument(
    "-E",
    type=str,
    help="An eye string for 2nd cow. This is ignored if a preset mode is given",
    dest="eyes2",
    default=Option.eyes,
    metavar="eye_string2",
)
parser.add_argument(
    "-f", type=str, metavar="cowfile1",
    help="Either the name of 1st cow specified in the COWPATH, "
         "or a path to a cowfile (if provided as a path, the path must "
         "contain at least one path separator)",
)
parser.add_argument(
    "-F", type=str, metavar="cowfile2",
    help="Either the name of 2nd cow specified in the COWPATH, "
         "or a path to a cowfile (if provided as a path, the path must "
         "contain at least one path separator)",
)
parser.add_argument(
    "-l", action="store_true",
    help="Lists all cows in the cow path and exits"
)
parser.add_argument(
    "-n", action="store_false",
    help="If given, text in the speech bubble of 1st cow will not be wrapped"
)
parser.add_argument(
    "-N", action="store_false",
    help="If given, text in the speech bubble of 2nd cow will not be wrapped"
)
parser.add_argument(
    "-T", type=str, dest="tongue",
    help="A tongue string. This is ignored if a preset mode is given",
    default=Option.tongue, metavar="tongue_string"
)
parser.add_argument(
    "-W", type=int, default=40, dest="width", metavar="column",
    help="Width in characters to wrap the speech bubble (default 40)",
)

group = parser.add_argument_group(
    title="Mode",
    description="There are several out of the box modes "
                "which change the appearance of the cow. "
                "If multiple modes are given, the one furthest "
                "down this list is selected"
)
group.add_argument("-b", action="store_const", const="b", help="Borg")
group.add_argument("-d", action="store_const", const="d", help="dead")
group.add_argument("-g", action="store_const", const="g", help="greedy")
group.add_argument("-p", action="store_const", const="p", help="paranoid")
group.add_argument("-s", action="store_const", const="s", help="stoned")
group.add_argument("-t", action="store_const", const="t", help="tired")
group.add_argument("-w", action="store_const", const="w", help="wired")
group.add_argument("-y", action="store_const", const="y", help="young")

parser.add_argument(
    "--random", action="store_true",
    help="If provided, picks a random cow from the COWPATH. "
         "Is superseded by the -f option",
)

parser.add_argument(
    "message1", default=None, nargs='?',
    help="The message to include in the speech bubble of 1st cow. "
         "If not given, stdin is used instead."
)

parser.add_argument(
    "message2", default=None, nargs='?',
    help="The message to include in the speech bubble of 2nd cow. "
         "If not given, stdin is used instead."
)


def get_cowfile(cow):
    if cow is not None and len(cow.split(os.sep)) > 1:
        with open(cow, "r") as f:
            return read_dot_cow(f)
    else:
        return None


def get_preset(args):
    return (
            args.y or args.w or args.t or args.s
            or args.p or args.g or args.d or args.b
    )


def concat_two_cows(cow1, cow2):
    lines1 = cow1.split("\n")
    lines2 = cow2.split("\n")
    height1 = len(lines1)
    height2 = len(lines2)
    width1 = max(map(len, lines1))

    lines = []
    i = 0
    j = 0
    while i < height1 - height2:
        line1 = lines1[i]
        lines.append(line1)
        i += 1
    while j < height2 - height1:
        line2 = lines2[j]
        lines.append(" " * (width1 + 1) + line2)
        j += 1
    while i < height1 and j < height2:
        line1 = lines1[i]
        line2 = lines2[j]
        lines.append(line1 + " " * (width1 - len(line1) + 1) + line2)
        i += 1
        j += 1
    return "\n".join(lines)


def run(func):
    args = parser.parse_args()

    if args.l:
        print("\n".join(list_cows()))
        return

    if args.message1 is None:
        args.message1 = sys.stdin.read()
    if args.message2 is None:
        args.message2 = sys.stdin.read()

    if args.random:
        cow1 = args.f or random.choice(list_cows())
    else:
        cow1 = args.f or "default"

    if args.random:
        cow2 = args.F or random.choice(list_cows())
    else:
        cow2 = args.F or "default"

    cow1 = func(
        message=args.message1,
        cow=cow1,
        preset=get_preset(args),
        eyes=args.eyes1,
        tongue=args.tongue,
        width=args.width,
        wrap_text=args.n,
        cowfile=get_cowfile(args.f),
    )
    cow2 = func(
        message=args.message2,
        cow=cow2,
        preset=get_preset(args),
        eyes=args.eyes2,
        tongue=args.tongue,
        width=args.width,
        wrap_text=args.N,
        cowfile=get_cowfile(args.F),
    )

    print(concat_two_cows(cow1, cow2))


def cowsay():
    run(_cowsay)


def cowthink():
    run(_cowthink)


cowsay()
