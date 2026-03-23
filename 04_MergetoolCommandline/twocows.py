import os
import cmd
import shlex
from cowsay import read_dot_cow, Option, list_cows, make_bubble, cowsay as cowsay_, cowthink as cowthink_


def get_cowfile(cow):
    if cow is not None and len(cow.split(os.sep)) > 1:
        with open(cow, "r") as f:
            return read_dot_cow(f)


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


def run(func, args):
    cow1 = func(
        message=args["message1"],
        cow=args["name1"] or "default",
        eyes=args["eyes1"],
        tongue=args["tongue1"],
        cowfile=get_cowfile(args["name1"]),
    )
    cow2 = func(
        message=args["message2"],
        cow=args["name2"] or "default",
        eyes=args["eyes2"],
        tongue=args["tongue2"],
        cowfile=get_cowfile(args["name2"]),
    )

    print(concat_two_cows(cow1, cow2))


def cowsay(args):
    run(cowsay_, args)


def cowthink(args):
    run(cowthink_, args)


class Dialogue(cmd.Cmd):
    prompt = ">>> "

    def __get_args(self, arg):
        def parse(args: list[str]):
            """ Parse arguments for a cow """
            msg = args[0]
            name = None
            params = []
            if len(args) > 1:
                name = args[1]
                if len(args) > 2:
                    params = [arg.split("=") for arg in args[2:]]
            return msg, name, params

        arg = shlex.split(arg)
        sep = arg.index("reply")
        msg1, name1, params1 = parse(arg[:sep])
        msg2, name2, params2 = parse(arg[sep+1:])

        args = {
            "message1": msg1,
            "message2": msg2,
            "name1": name1,
            "name2": name2,
            "eyes1": Option.eyes,
            "eyes2": Option.eyes,
            "tongue1": Option.tongue,
            "tongue2": Option.tongue,
        }

        for name, value in params1:
            if name in ["eyes", "tongue"]:
                args[name + "1"] = value
            else:
                raise KeyError(f"Unexpected console parameter: {name}")

        for name, value in params2:
            if name in ["eyes", "tongue"]:
                args[name + "2"] = value
            else:
                raise KeyError(f"Unexpected console parameter: {name}")

        return args

    def __help_args(self):
        return "[<cow_name> [eyes=<string>] [tongue=<string>]]"

    def do_list_cows(self, arg):
        """Print list of available cows"""
        print("\n".join(list_cows()))

    def do_make_bubble(self, arg):
        """Print text in bubble"""
        print(make_bubble(arg))

    def do_cowsay(self, arg):
        args = self.__get_args(arg)
        cowsay(args)

    def help_cowsay(self):
        print(f"Print two talking cows\n"
              f"Usage: cowsay <message> {self.__help_args()}")

    def do_cowthink(self, arg):
        args = self.__get_args(arg)
        cowthink(args)

    def help_cowthink(self):
        print(f"Print two thinking cows\n"
              f"Usage: cowthink <message> {self.__help_args()}")


if __name__ == "__main__":
    Dialogue().cmdloop()
