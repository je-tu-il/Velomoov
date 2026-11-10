import json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

# 1. By Marché
by_marche = defaultdict(lambda: {'ht': 0.0, 'ttc': 0.0, 'count': 0})
for m in mandats:
    by_marche[m['marche']]['ht'] += m['ht']
    by_marche[m['marche']]['ttc'] += m['ttc']
    by_marche[m['marche']]['count'] += 1

print('=== TOTALS PAR MARCHÉ ===')
for mar, d in sorted(by_marche.items(), key=lambda x: x[1]['ht'], reverse=True):
    cnt = d['count']
    ht = d['ht']
    ttc = d['ttc']
    print(f"{mar:25} | {cnt:3} mandats | HT: {ht:>12,.2f} € | TTC: {ttc:>12,.2f} €")

# 2. By Chapitre
by_chap = defaultdict(lambda: {'ht': 0.0, 'ttc': 0.0, 'count': 0})
for m in mandats:
    by_chap[m['chapitre']]['ht'] += m['ht']
    by_chap[m['chapitre']]['ttc'] += m['ttc']
    by_chap[m['chapitre']]['count'] += 1

print('\n=== TOTALS PAR CHAPITRE ===')
for ch, d in sorted(by_chap.items(), key=lambda x: x[1]['ht'], reverse=True):
    name = 'Investissement' if ch == '21' else ('Fonctionnement' if ch == '011' else ch)
    cnt = d['count']
    ht = d['ht']
    ttc = d['ttc']
    print(f"Chapitre {ch:5} ({name:14}) | {cnt:3} mandats | HT: {ht:>12,.2f} € | TTC: {ttc:>12,.2f} €")

# 3. By Libellé Famille
by_fam = defaultdict(lambda: {'ht': 0.0, 'ttc': 0.0, 'count': 0})
for m in mandats:
    by_fam[m['libelle_famille']]['ht'] += m['ht']
    by_fam[m['libelle_famille']]['ttc'] += m['ttc']
    by_fam[m['libelle_famille']]['count'] += 1

print('\n=== TOTALS PAR FAMILLE DE DÉPENSE ===')
for fam, d in sorted(by_fam.items(), key=lambda x: x[1]['ht'], reverse=True):
    cnt = d['count']
    ht = d['ht']
    ttc = d['ttc']
    print(f"{fam:35} | {cnt:3} mandats | HT: {ht:>12,.2f} € | TTC: {ttc:>12,.2f} €")
