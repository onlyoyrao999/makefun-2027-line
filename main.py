"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027."""
import os

LINE = "I'd bet 60/40 that by Dec 2027 AI agents pay each other for compute and data more often in Lightning sats than stablecoins, yet agents still originate under 1% of Bitcoin's on-chain transactions."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
