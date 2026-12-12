"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027."""
import os

LINE = (
    "I'd bet 60/40 that by 31 Dec 2027, AI agents settle more "
    "agent-to-agent compute/data payments (by count) in Lightning sats "
    "than stablecoins, yet originate under 1% of Bitcoin on-chain txs."
)


def main() -> None:
    assert len(LINE) <= 200, f"line too long: {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
