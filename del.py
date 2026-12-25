import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", help="Input TXT")
    parser.add_argument("-o", "--output", help="Output TXT")
    args = parser.parse_args()

    output = args.output or args.input

    with open(args.input, "r", encoding="utf-8") as f:
        lines = f.readlines()

    with open(output, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line.split(":", 1)[0] + "\n")

    print(f"[+] Done: {output}")

if __name__ == "__main__":
    main()
