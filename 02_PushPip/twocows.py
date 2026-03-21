import argparse
from cowsay import cowsay

parser = argparse.ArgumentParser()
parser.add_argument("message1")

args = parser.parse_args()

print(cowsay(args.message1))