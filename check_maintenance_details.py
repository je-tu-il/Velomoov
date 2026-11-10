import json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

# Let's inspect all items
for i, m in enumerate(mandats):
    desc = m['desc'].lower()
    nat = m['nature']
    fam = m['libelle_famille'].lower()
    # Check if related to maintenance
    if any(k in desc for k in ['maint', 'pièce', 'cycles', 'jante', 'moteur', 'outil', 'repar', 'batterie', 'pogopin']) or nat == '61558' or 'quincaillerie' in fam:
        print(f"L{i:3} | Ex {m['exercice']} | {m['date_piece']} | Nature: {nat:6} | HT: {m['ht']:>8.2f} € | Marché: {m['marche']:10} | Desc: {m['desc'].replace(chr(10), ' ')[:65]}")
