import argparse

parser = argparse.ArgumentParser()
parser.add_argument("message1")

args = parser.parse_args()

print(args.message1)
