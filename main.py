import os

TEXT = "Hi kiddo, I put my phone on airplane mode to save battery and now I'm worried the fridge thinks I've left the country. Love, Grandpa"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
