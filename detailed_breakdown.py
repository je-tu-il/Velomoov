import json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

print('=== TOP 20 PLUS GROSSES DÉPENSES ===')
sorted_mandats = sorted(mandats, key=lambda x: x['ht'], reverse=True)
for i, m in enumerate(sorted_mandats[:25]):
    desc = m['desc'].replace('\n', ' ')
    print(f"{i+1:2}. HT: {m['ht']:>10,.2f} € | TTC: {m['ttc']:>10,.2f} € | Date: {m['date_piece']} | Marché: {m['marche']} | Famille: {m['libelle_famille']} | Desc: {desc[:60]}")

print('\n=== DÉTAIL DES MANDATS MARCHÉ 16-2025 ===')
m16 = [m for m in mandats if m['marche'] == '16-2025']
print(f'Total mandats 16-2025: {len(m16)}')
for m in sorted(m16, key=lambda x: x['ht'], reverse=True):
    desc = m['desc'].replace('\n', ' ')
    print(f"HT: {m['ht']:>10,.2f} € | TTC: {m['ttc']:>10,.2f} € | Date: {m['date_piece']} | Inv: {m['inv_num']} ({m['inv_date']}) | Desc: {desc}")

print('\n=== ANALYSE HORS MARCHÉ (> 1 000 € HT) ===')
hm = [m for m in mandats if m['marche'] == 'HORS MARCHÉ']
hm_large = [m for m in hm if m['ht'] >= 1000]
print(f'Total mandats Hors Marché: {len(hm)}, dont >= 1000€: {len(hm_large)}')
for m in sorted(hm_large, key=lambda x: x['ht'], reverse=True):
    desc = m['desc'].replace('\n', ' ')
    print(f"HT: {m['ht']:>8,.2f} € | TTC: {m['ttc']:>8,.2f} € | Date: {m['date_piece']} | Inv: {m['inv_num']} ({m['inv_date']}) | Famille: {m['libelle_famille']} | Desc: {desc}")
