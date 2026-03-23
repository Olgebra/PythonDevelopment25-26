import os
import cmd
import shlex
from cowsay import read_dot_cow, Option, list_cows, make_bubble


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


if __name__ == "__main__":
    Dialogue().cmdloop()
