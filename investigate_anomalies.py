import json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

print("=== RECHERCHE FACT-20251203-01335 ET 20367 ===")
for m in mandats:
    if 'FACT-20251203-01335' in m['raw_body'] or '20367' in m['raw_body']:
        print('--- FOUND ---')
        print(f"Exercice: {m['exercice']} | No piece: {m['no_piece']} | Date: {m['date_piece']} | Marché: {m['marche']} | HT: {m['ht']} | TTC: {m['ttc']}")
        print('Raw body:\n', m['raw_body'])

print("\n=== RECHERCHE D'AUTRES DOUBLONS POSSIBLES (Factures ou montants identiques) ===")
from collections import defaultdict
by_inv = defaultdict(list)
for m in mandats:
    if m['inv_num']:
        by_inv[m['inv_num']].append(m)

for inv, m_list in by_inv.items():
    if len(m_list) > 1:
        print(f"\nFacture en double: {inv} ({len(m_list)} fois)")
        for m in m_list:
            print(f"  Ex: {m['exercice']} | Pièce: {m['no_piece']} | Date: {m['date_piece']} | Marché: {m['marche']} | HT: {m['ht']} € | Desc: {m['desc'][:50]}")

print("\n=== VERIFICATION DES MONTANTS NEGATIFS (AVOIRS / ANNULATIONS) ===")
negatives = [m for m in mandats if m['ht'] < 0 or m['ttc'] < 0]
print(f"Nombre de mandats négatifs: {len(negatives)}")
for m in negatives:
    print(f"  Ex: {m['exercice']} | Pièce: {m['no_piece']} | Date: {m['date_piece']} | HT: {m['ht']} € | Desc: {m['desc']}")

print("\n=== VERIFICATION DES DATES ANORMALES (Ecart Facture vs Mandat) ===")
from datetime import datetime
for m in mandats:
    if m['inv_date'] and m['date_piece']:
        try:
            d_inv = datetime.strptime(m['inv_date'], '%d/%m/%Y')
            d_man = datetime.strptime(m['date_piece'], '%d/%m/%Y')
            delta = (d_man - d_inv).days
            if delta > 180 or delta < -30:
                print(f"Écart date ({delta} jours): Facture du {m['inv_date']} mandatée le {m['date_piece']} | HT: {m['ht']} € | Marché: {m['marche']} | Desc: {m['desc'][:60]}")
        except Exception as e:
            pass
