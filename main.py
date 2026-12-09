"""The 72-Hour Zero-Capital $500 Playbook — make.fun entry.

Writes one tight, step-by-step playbook to /output/entry.txt.
Gate: UTF-8 text of 1 to 1000 characters. Every step names the exact
platform, the buyer and their pain point, the deliverable, the price,
and the exact outreach script. The sums add up: 150+150+100+100 = $500
inside 72 hours, paid on completion.
"""

import os

PLAYBOOK = """72-HOUR $500 PLAYBOOK - $0 upfront. AI assistant builds, you outreach.
H0-6 Upwork: message 10 Shopify owners whose stores load slowly. Buyer: owner losing sales to 5s loads. Job: 1-day speed fix (compress images, remove dead apps). Price: $150 via Upwork escrow, released on PageSpeed proof. Script: "Hi [name], your store loads in 5.2s. I'll cut it under 2s today for $150 - pay only when PageSpeed proves it. Start now?"
H6-30 Fiverr gig "Fix your slow Shopify store in 24h": same buyer, $150, buyer orders before work starts.
H30-54 X DMs to 20 indie SaaS founders: buyer with signups but no onboarding emails. Job: 5-email onboarding sequence in 24h. Price: $100 via Stripe payment link on delivery. Script: "Your signup flow sends zero onboarding emails - I'll write 5 for $100, delivered in 24h, pay on delivery. Want them?"
H54-72 Contra: Notion CRM setup for one realtor drowning in spreadsheets, $100 paid on completion. Total: 150+150+100+100 = $500 in 72h."""

OUT_PATH = "/output/entry.txt"


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(PLAYBOOK) <= 1000, f"playbook is {len(PLAYBOOK)} chars"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)
    print(f"wrote {OUT_PATH}: {len(PLAYBOOK)} chars")


if __name__ == "__main__":
    main()
