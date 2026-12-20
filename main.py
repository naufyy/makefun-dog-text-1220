import os

TEXT = (
    "The vacuum is back, I have bravely hidden behind your legs, "
    "and if we survive this I expect the chicken tax paid in full tonight, no installments."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
