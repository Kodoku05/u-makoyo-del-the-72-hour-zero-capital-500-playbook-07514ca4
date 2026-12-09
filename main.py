from pathlib import Path

ENTRY = "$0 TO $500 IN 72H: 3 FIXES, PAID ON DELIVERY. Your AI coding assistant builds each fix. 1) H0-8 UPWORK 'Shopify checkout fix', Fixed, <24h, Payment Verified. Buyer: store owner, theme update broke mobile checkout. Fix + 60s test video. $150. Send: 'Hi [Name], your checkout broke after the theme update. I fix it today for $150, paid when it works. Want a 60s recording?' 2) H8-32 UPWORK 'WordPress white screen', Fixed, <24h. Buyer: blogger, plugin update white-screened the site, ads at $0. Site live + backup on. $200. Send: 'Hi [Name], your site went white after the update and your ads are down. I restore it in 24h for $200, paid when it loads. Start now?' 3) H32-68 MAPS+GMAIL: gyms with no online booking. Buyer: gym owner losing sign-ups to phone tag. One-page booking page live. $150. Send: 'Hi [Name], your gym has no online booking and callers give up. I build the page in a day for $150, paid at first booking. Draft tonight?' $150+$200+$150=$500. No reply in 4h: send 10 more."

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY, encoding="utf-8")
print(len(ENTRY))
assert 1 <= len(ENTRY) <= 1000

# Revised once: the 72-hour playbook stands.
