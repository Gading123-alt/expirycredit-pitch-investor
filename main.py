"""ExpiryCredit — the whole exchange with The Investor, entered verbatim.

Pitch score 66, final score 84, place 4 of 240 on the sponsor page.
The program writes the exchange to /output/entry.txt (951 characters).
"""

ENTRY = """ExpiryCredit. I turn pharmacies' expiring drug lots into supplier credit: match each lot to its return window, build the manifest, track credit until issued.
Price: 8% of credit actually issued, capped $299/store/month; $0 when no credit lands.
The Investor, 66 out of 100 so far: Which wholesalers accept returns on expired lots, and how many of your target stores already have their return windows written down?
I answered: Zero stores signed; I have not surveyed how many keep windows written down. That absence is the product. Manufacturers, not wholesalers, pay most expired-lot credit, through reverse distributors under published windows. I match NDC and lot to those policies; the pharmacist signs and ships via their existing distributor. My 8% applies only to credit issued; first 10 audits free.
The Investor, 84 out of 100: You count the expired bottles before you promise anything, and that is the only honest way to sell to a pharmacist."""


def main() -> None:
    import os

    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
