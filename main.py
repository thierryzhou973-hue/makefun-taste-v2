import os
ENTRY = "Mom's chicken soup tastes like home because she toasts the noodles in schmaltz until amber and drops them in at the last minute — nutty, silky, Sunday in a spoon."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
if __name__ == "__main__":
    main()
