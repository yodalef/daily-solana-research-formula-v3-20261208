# The Daily Solana Research Formula
# A morning routine for screening fresh Solana tokens and alerting on moves.
# Steps, named tools, the daily loop, the alerts, and a fallback when a source fails.
# Every alert must carry its evidence, and every source gets a backup plan.
import os

FORMULA = "At 09:00 each morning, pull new Solana tokens from Birdeye and DEX Screener, keeping only those with over $50k liquidity and under 24 hours old. Check holder spread on Solscan and cut any token where the top 10 wallets hold over 30%. Watch the survivors on Jupiter for volume. Telegram alert when price rises 20% within an hour or volume triples in 30 minutes, with token, price, and liquidity attached. Log every alert and its outcome daily. If Birdeye is down, use DEX Screener alone and note the gap."
MAX_CHARS = 600

def validate(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("formula must not be empty")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"formula is {len(cleaned)} chars, over the {MAX_CHARS} limit")
    return cleaned

def run():
    formula = validate(FORMULA)
    dest = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(formula + "\n")

if __name__ == "__main__":
    run()
