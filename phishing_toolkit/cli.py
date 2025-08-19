import argparse
from phishing_toolkit.core import analyze_eml

def main():
    parser = argparse.ArgumentParser(description="Phishing Email Analysis Toolkit")
    parser.add_argument("eml_file", help="Path to .eml file to analyze")
    args = parser.parse_args()

    results = analyze_eml(args.eml_file)

    print("=== Email Metadata ===")
    if isinstance(results["headers"], dict):
        for k, v in results["headers"].items():
            print(f"{k}: {v}")
    else:
        print(results["headers"])

    print("\n=== Body Preview ===")
    print(results["body"][:500], "..." if len(results["body"]) > 500 else "")

    print("\n=== Extracted URLs ===")
    if results["urls"]:
        for u in results["urls"]:
            print("-", u)
    else:
        print("No URLs found.")

    print("\n=== Attachments (SHA256) ===")
    if results["attachments"]:
        for h in results["attachments"]:
            print("-", h)
    else:
        print("No attachments found.")

    print("\n=== URLhaus Results ===")
    if results["urlhaus"]:
        for u, data in results["urlhaus"].items():
            status = data.get("query_status", "unknown")
            print(f"{u} → {status}")
    else:
        print("No URLs to check.")

if __name__ == "__main__":
    main()

