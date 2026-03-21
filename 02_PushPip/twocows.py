import argparse
from cowsay import cowsay

parser = argparse.ArgumentParser()
parser.add_argument("message1")
parser.add_argument("message2")

args = parser.parse_args()

print(cowsay(args.message1))
print(cowsay(args.message2))