import json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

keywords = ['cuve', 'eau', 'sanitaire', 'plomb', 'chapelle', 'herzog', 'atelier', 'iveco', 'remorque', 'cargo', 'charte', 'alarme', 'gaz', 'electricite', 'edf', 'conso', 'dalle', 'beton', 'jante', 'batterie']

theme_matches = defaultdict(list)
for m in mandats:
    desc_lower = (m['desc'] + ' ' + m['libelle_famille']).lower()
    for kw in keywords:
        if kw in desc_lower:
            theme_matches[kw].append(m)

print("=== RECHERCHE PAR MOT-CLÉ THÉMATIQUE ===")
for kw, m_list in sorted(theme_matches.items()):
    total_ht = sum(x['ht'] for x in m_list)
    total_ttc = sum(x['ttc'] for x in m_list)
    print(f"Mot-clé '{kw}': {len(m_list)} mandats | Total HT: {total_ht:>10,.2f} € | Total TTC: {total_ttc:>10,.2f} €")

print("\n--- DETAIL CUVE ET SANITAIRES ---")
for m in mandats:
    txt = (m['desc'] + ' ' + m['libelle_famille']).lower()
    if 'cuve' in txt or 'sanitaire' in txt:
        print(f"Ex {m['exercice']} | {m['date_piece']} | Inv: {m['inv_num']} ({m['inv_date']}) | HT: {m['ht']:>7.2f} € | TTC: {m['ttc']:>7.2f} € | Desc: {m['desc']}")

print("\n--- DETAIL SITE CHAPELLE ST EUCHAIRE / HERZOG / ATELIER ---")
for m in mandats:
    txt = (m['desc'] + ' ' + m['libelle_famille']).lower()
    if any(k in txt for k in ['chapelle', 'euchaire', 'herzog', 'atelier']):
        print(f"Ex {m['exercice']} | {m['date_piece']} | Inv: {m['inv_num']} ({m['inv_date']}) | HT: {m['ht']:>7.2f} € | TTC: {m['ttc']:>7.2f} € | Desc: {m['desc']}")
