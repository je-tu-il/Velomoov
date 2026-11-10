import json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

# Let's inspect rows from Fifteen (invoices starting with 1400...)
print("=== FACTURES FIFTEEN (1400...) ===")
fifteen_invs = [m for m in mandats if m['inv_num'].startswith('1400')]
for m in sorted(fifteen_invs, key=lambda x: x['date_piece']):
    print(f"{m['date_piece']} | Inv: {m['inv_num']:12} | Nature: {m['nature']:6} | HT: {m['ht']:>10.2f} € | TTC: {m['ttc']:>10.2f} € | Desc: {m['desc'].replace(chr(10), ' ')}")

tot_f_ht = sum(m['ht'] for m in fifteen_invs)
tot_f_ttc = sum(m['ttc'] for m in fifteen_invs)
print(f"Total Fifteen direct factures: {len(fifteen_invs)} mandats | HT: {tot_f_ht:,.2f} € | TTC: {tot_f_ttc:,.2f} €")
