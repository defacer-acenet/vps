import random
import argparse

parser = argparse.ArgumentParser(description="Shuffle TXT lines")
parser.add_argument("input", help="Input TXT file")
parser.add_argument("-o", "--output", default="shuffled.txt", help="Output TXT file")

args = parser.parse_args()

with open(args.input, "r", encoding="utf-8") as f:
    lines = f.readlines()

random.shuffle(lines)

with open(args.output, "w", encoding="utf-8") as f:
    f.writelines(lines)

print(f"[+] Shuffled {len(lines)} lines")
print(f"[+] Saved to: {args.output}")
