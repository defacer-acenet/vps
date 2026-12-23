import random
import argparse

parser = argparse.ArgumentParser(description="Shuffle TXT lines and remove duplicates")
parser.add_argument("input", help="Input TXT file")
parser.add_argument("-o", "--output", default="shuffled.txt", help="Output TXT file")

args = parser.parse_args()

# Read file
with open(args.input, "r", encoding="utf-8") as f:
    lines = f.readlines()

original_count = len(lines)

# Remove duplicate lines
lines = list(dict.fromkeys(lines))

duplicate_count = original_count - len(lines)

# Shuffle lines
random.shuffle(lines)

# Write output
with open(args.output, "w", encoding="utf-8") as f:
    f.writelines(lines)

print(f"[+] Original lines: {original_count}")
print(f"[+] Duplicates removed: {duplicate_count}")
print(f"[+] Remaining lines: {len(lines)}")
print(f"[+] Shuffled successfully!")
print(f"[+] Saved to: {args.output}")
