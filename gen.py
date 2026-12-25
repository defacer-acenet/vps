import random
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("prefix", help="3 số đầu")
parser.add_argument("count", type=int, help="Số lượng cần tạo")
parser.add_argument("-o", "--output", default="result.txt", help="File đầu ra")

args = parser.parse_args()

if not args.prefix.isdigit() or len(args.prefix) != 3:
    parser.error("Prefix phải gồm đúng 3 chữ số")

if args.count <= 0:
    parser.error("Số lượng phải lớn hơn 0")

with open(args.output, "a", encoding="utf-8") as f:
    for _ in range(args.count):
        suffix = ''.join(str(random.randint(0, 9)) for _ in range(7))
        number = args.prefix + suffix
        f.write(number + "\n")

print(f"[+] Generated: {args.count}")
print(f"[+] Prefix: {args.prefix}")
print(f"[+] Output: {args.output}")
