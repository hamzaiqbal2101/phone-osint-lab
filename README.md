# Phone-OSINT Lab

Apne phone number ki **public metadata** check karne ka lab tool. Authorized use only.

Ye tool **live location, last seen, naam ya address NAHI nikalta**. Jo tool aisa claim kare, wo scam ya illegal hai.

## Kya deta hai

- Number valid hai ya nahi
- Country, region
- Carrier
- Line type — Mobile / Fixed Line / VoIP / Toll Free
- Timezone
- Formats — E.164, International, National
- OSINT dork links — Google pe khud check karne ke liye

## Kya NAHI deta

- Live location
- Last seen / online status
- Naam, address, family details
- CNIC / ID card info

## Use karo

```bash
pip install -r requirements.txt

# Apna number test karo (example number hai, apna number dalo)
python phone_osint_lab.py -n "+92 300 1234567"

# Dork links ke saath
python phone_osint_lab.py -n "+92 300 1234567" --dorks

# Report save karo
python phone_osint_lab.py -n "+92 300 1234567" --output report.json
```

## Lab safety

1. Sirf apna number ya jis ki likhit ijazat ho, us pe use karo
2. Kisi ki private info nikalna ya harass karna allowed nahi hai
3. Pakistan me PECA 2016 ke under unauthorized data access offence hai

## Credits — in tools se seekha hai, inka code copy nahi kiya

Poora credit `CREDITS.md` me hai. Short me:

- **PhoneInfoga** — https://github.com/sundowndev/phoneinfoga — GPL-3.0 — sab se standard phone OSINT framework
- **PhoneIntel** — https://github.com/phoneintel/phoneintel — GPL-3.0 — country, area, carrier info
- **numdb-lookup** — https://github.com/mshaheerz/numdb-lookup — MIT — 21 lookup methods
- **numint** — https://github.com/bonzayy/numint — Authorized use only — public sources se profile
- **X-osint** — https://github.com/TermuxHackz/X-osint — GPL-3.0 — phone + email + IP OSINT

Ye repo un 5 repos ka code copy nahi hai. Ye hamara apna chota lab tool hai jo `phonenumbers` (Google libphonenumber) use karta hai, aur upar wale tools ko credit ke saath reference karta hai.

## Files

- `phone_osint_lab.py` — main tool
- `CREDITS.md` — poora credit aur licenses
- `requirements.txt` — phonenumbers
- `README.md` — ye file
