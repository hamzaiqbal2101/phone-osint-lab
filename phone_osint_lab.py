#!/usr/bin/env python3
"""
Phone-OSINT Lab - apne number ki public info check karne ka lab tool
AUTHORIZED USE ONLY - sirf apna number ya jis ki ijazat ho, us pe use karo.

Ye tool kisi ki live location, last seen, naam ya address NAHI nikalta.
Ye sirf public metadata deta hai:
- number valid hai ya nahi
- country, region, carrier, line type
- timezone, formats (E.164, international, national)

Credits / inspiration (poora credit README.md aur CREDITS.md me hai):
- PhoneInfoga (sundowndev/phoneinfoga) - GPL-3.0
- PhoneIntel (phoneintel/phoneintel) - GPL-3.0
- numdb-lookup (mshaheerz/numdb-lookup) - MIT
- numint (bonzayy/numint) - Authorized use only
- X-osint (TermuxHackz/X-osint) - GPL-3.0

Ye tool unka code copy NAHI hai, ye hamara apna chota lab tool hai
jo libphonenumber use karta hai.
"""

import argparse
import json
import datetime
import urllib.parse

VERSION = "1.0.0"

def try_import_phonenumbers():
    try:
        import phonenumbers
        from phonenumbers import geocoder, carrier, timezone
        return phonenumbers, geocoder, carrier, timezone
    except ImportError:
        return None, None, None, None

def make_dork_links(number_e164):
    """Public search ke liye Google dork links banao - koi data scrape nahi karta."""
    q = urllib.parse.quote(f'"{number_e164}"')
    return {
        "google_general": f"https://www.google.com/search?q={q}",
        "google_social": f"https://www.google.com/search?q={q}+site:facebook.com+OR+site:instagram.com+OR+site:linkedin.com",
        "google_spam_reports": f"https://www.google.com/search?q={q}+spam+OR+scam+OR+fraud",
        "google_paste": f"https://www.google.com/search?q={q}+site:pastebin.com+OR+site:github.com",
    }

def analyze(number_str):
    phonenumbers, geocoder, carrier, tz = try_import_phonenumbers()
    result = {
        "tool": "Phone-OSINT Lab",
        "version": VERSION,
        "date": datetime.datetime.now().isoformat(),
        "input": number_str,
        "valid": False,
        "possible": False,
        "country": None,
        "region": None,
        "carrier": None,
        "line_type": None,
        "timezones": [],
        "formats": {},
        "dork_links": {},
        "note": "Ye sirf public metadata hai. Live location, last seen, naam ya address is se nahi milta."
    }

    if phonenumbers is None:
        print("[!] phonenumbers library nahi mili.")
        print("    Install karo: pip install phonenumbers")
        print("    Phir dobara chalao.")
        result["error"] = "phonenumbers not installed"
        return result

    try:
        parsed = phonenumbers.parse(number_str, None)
    except Exception as e:
        print(f"[!] Number parse nahi ho saka: {e}")
        print("    Format aisa rakho: +92 300 1234567")
        result["error"] = str(e)
        return result

    result["possible"] = phonenumbers.is_possible_number(parsed)
    result["valid"] = phonenumbers.is_valid_number(parsed)
    result["country"] = geocoder.country_name_for_number(parsed, "en") or None
    result["region"] = geocoder.description_for_number(parsed, "en") or None
    result["carrier"] = carrier.name_for_number(parsed, "en") or None
    result["timezones"] = list(tz.time_zones_for_number(parsed))

    # Line type
    try:
        from phonenumbers import number_type
        nt = phonenumbers.number_type(parsed)
        # 0=FIXED_LINE, 1=MOBILE, 2=FIXED_LINE_OR_MOBILE, 3=TOLL_FREE, 4=PREMIUM_RATE, 5=SHARED_COST, 6=VOIP, 7=PERSONAL_NUMBER, 8=PAGER, 9=UAN, 10=VOICEMAIL, -1=UNKNOWN
        names = {
            0: "Fixed Line", 1: "Mobile", 2: "Fixed Line or Mobile",
            3: "Toll Free", 4: "Premium Rate", 5: "Shared Cost",
            6: "VoIP", 7: "Personal Number", 8: "Pager",
            9: "UAN", 10: "Voicemail", -1: "Unknown"
        }
        result["line_type"] = names.get(int(nt), str(nt))
    except Exception:
        result["line_type"] = None

    result["formats"] = {
        "e164": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164),
        "international": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
        "national": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL),
    }

    e164 = result["formats"]["e164"]
    result["dork_links"] = make_dork_links(e164)
    return result

def main():
    parser = argparse.ArgumentParser(description="Phone-OSINT Lab - public phone metadata checker (authorized use only)")
    parser.add_argument("-n", "--number", required=True, help="Phone number, jaise +92 300 1234567")
    parser.add_argument("--output", default="phone_osint_report.json", help="Report file ka naam")
    parser.add_argument("--dorks", action="store_true", help="Sirf OSINT dork links dikhao")
    args = parser.parse_args()

    print("=" * 60)
    print(f"Phone-OSINT Lab v{VERSION} - AUTHORIZED USE ONLY")
    print("=" * 60)
    print("Ye tool sirf public metadata deta hai.")
    print("Live location, last seen, naam ya address NAHI deta.")
    print("Sirf apna number ya authorized number pe use karo.")
    print("=" * 60)
    print()

    result = analyze(args.number)

    print(f"Number: {result['input']}")
    print(f"Valid: {result['valid']}")
    print(f"Possible: {result['possible']}")
    print(f"Country: {result['country']}")
    print(f"Region: {result['region']}")
    print(f"Carrier: {result['carrier']}")
    print(f"Line type: {result['line_type']}")
    print(f"Timezones: {', '.join(result['timezones']) if result['timezones'] else '—'}")
    print()
    print("Formats:")
    for k, v in result["formats"].items():
        print(f"  {k}: {v}")

    if args.dorks or result["dork_links"]:
        print()
        print("OSINT dork links (khud browser me khol ke check karo):")
        for k, v in result["dork_links"].items():
            print(f"  {k}: {v}")

    try:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
        print()
        print(f"[+] Report save ho gayi: {args.output}")
    except Exception as e:
        print(f"[!] Report save nahi ho saki: {e}")

if __name__ == "__main__":
    main()
