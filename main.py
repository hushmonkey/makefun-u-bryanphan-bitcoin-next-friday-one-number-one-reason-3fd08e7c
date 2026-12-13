import os

LINE = "Bitcoin closes Friday Dec 18 at $48,214, as Thursday's ECB decision cheapens dollar funding into the close while post-Fed positioning stays light."

def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
