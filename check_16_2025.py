import json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

print("=== DETAIL COMPLET MARCHÉ 16-2025 ===")
m16 = [m for m in mandats if m['marche'] == '16-2025']
print(f"Total 16-2025: {len(m16)} mandats")
tot_16_ht = sum(m['ht'] for m in m16)
tot_16_ttc = sum(m['ttc'] for m in m16)
print(f"Total 16-2025 HT: {tot_16_ht:,.2f} € | TTC: {tot_16_ttc:,.2f} €")

for m in sorted(m16, key=lambda x: x['date_piece']):
    desc = m['desc'].replace('\n', ' ')
    print(f"{m['date_piece']} | Inv: {m['inv_num']:20} ({m['inv_date']:10}) | HT: {m['ht']:>10,.2f} € | TTC: {m['ttc']:>10,.2f} € | Nature: {m['nature']} | Famille: {m['libelle_famille']} | Desc: {desc}")
