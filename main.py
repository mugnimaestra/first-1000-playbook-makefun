from pathlib import Path

PLAYBOOK = (
    "Offer: $300 mobile quote page (tap-to-call, reviews, quote form) for plumbers/HVAC/roofers with 30+ Google reviews and a broken/non-mobile site.\n"
    "Cost: $0 upfront (free coding agent, Cloudflare Pages, Gmail, Square/Zelle); $20 API from Sale 1.\n"
    "Start now (D1 Hr 1): Search Google Maps for \"plumber\" nearby; save 25 shops (30+ reviews) to CSV.\n"
    "D1: Agent expands to 250, audits URLs (404/no-SSL/bad mobile), flags 120, puts phone/reviews in 1 template.\n"
    "D2: Agent deploys 120 previews (pages.dev/shop) and drafts emails/SMS showing broken link vs preview; send 40.\n"
    "D3-4: Send 40/day (120 total); follow up once; call ~12 replies.\n"
    "D5-6: Close 4 at $300; agent edits/connects domains; collect via Square link (next-day) or Zelle.\n"
    "D7: Final edits; payouts settle.\n"
    "Math: 120 sent, 108 ignore/no (90% fail), 12 replies, 4 buyers (3.3%) x $300 = $1,200 - $36 fees (2.9%+$0.30 x4) - $20 API = $1,144 net."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PLAYBOOK, encoding="utf-8")


if __name__ == "__main__":
    main()
