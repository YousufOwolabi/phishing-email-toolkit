import os, argparse
from email.mime.text import MIMEText

def main():
    ap = argparse.ArgumentParser(description="Generate .eml samples from OpenPhish feed")
    ap.add_argument("--feed", default="openphish.txt", help="Path to OpenPhish feed.txt")
    ap.add_argument("-n", "--num", type=int, default=5, help="How many samples to generate")
    ap.add_argument("-o", "--outdir", default="samples", help="Output folder for .eml files")
    args = ap.parse_args()

    if not os.path.exists(args.feed):
        raise SystemExit(f"Feed not found: {args.feed}")

    with open(args.feed, "r", encoding="utf-8") as f:
        urls = [u.strip() for u in f if u.strip()]

    urls = urls[:max(0, args.num)]
    os.makedirs(args.outdir, exist_ok=True)

    for i, url in enumerate(urls, 1):
        body = (
            "Dear user,\n\n"
            "We detected unusual activity on your account. Please verify immediately:\n"
            f"{url}\n\n"
            "Failure to act may result in suspension.\n"
        )
        msg = MIMEText(body, "plain", "utf-8")
        msg["From"] = "security@bank.com"
        msg["To"] = "victim@target.com"
        msg["Subject"] = f"Security Alert {i}"

        outpath = os.path.join(args.outdir, f"openphish_{i}.eml")
        with open(outpath, "w", encoding="utf-8") as out:
            out.write(msg.as_string())
        print(f"[+] Wrote {outpath}")

if __name__ == "__main__":
    main()
