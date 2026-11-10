import json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

print("=== DETAIL DES AUTRES MARCHÉS ===")
for m_name in ['MS59-23', '2551S01', '75-2024', '25-2024', '10-2025', '76-2023']:
    sub = [m for m in mandats if m['marche'] == m_name]
    ht = sum(x['ht'] for x in sub)
    ttc = sum(x['ttc'] for x in sub)
    print(f"\nMarché {m_name}: {len(sub)} mandats | HT: {ht:,.2f} € | TTC: {ttc:,.2f} €")
    for x in sub[:5]:
        print(f"  {x['date_piece']} | Inv: {x['inv_num']} | HT: {x['ht']} € | Desc: {x['desc'][:50]}")

print("\n=== ANALYSE DES 119 MANDATS HORS MARCHÉ ===")
hm = [m for m in mandats if m['marche'] == 'HORS MARCHÉ']
hm_tot_ht = sum(x['ht'] for x in hm)
hm_tot_ttc = sum(x['ttc'] for x in hm)
print(f"Total Hors Marché: {len(hm)} mandats | HT: {hm_tot_ht:,.2f} € | TTC: {hm_tot_ttc:,.2f} €")

# Group by famille in Hors Marché
hm_by_fam = defaultdict(lambda: {'ht': 0.0, 'ttc': 0.0, 'count': 0})
for x in hm:
    hm_by_fam[x['libelle_famille']]['ht'] += x['ht']
    hm_by_fam[x['libelle_famille']]['ttc'] += x['ttc']
    hm_by_fam[x['libelle_famille']]['count'] += 1

print("\nHors Marché par Famille:")
for fam, d in sorted(hm_by_fam.items(), key=lambda x: x[1]['ht'], reverse=True):
    print(f"  {fam:35} | {d['count']:3} mandats | HT: {d['ht']:>10,.2f} € | TTC: {d['ttc']:>10,.2f} €")

# Try to identify suppliers in Hors Marché by invoice prefix / pattern or text
hm_suppliers = defaultdict(lambda: {'ht': 0.0, 'ttc': 0.0, 'count': 0, 'desc': set(), 'invs': []})
for x in hm:
    # Heuristic for supplier
    inv = x['inv_num']
    desc = x['desc']
    supp = 'INCONNU'
    if inv.startswith('EB000'):
        supp = 'EB / LOC. SANITAIRES'
    elif 'vente-' in inv.lower():
        supp = 'VENTE / LOCATION CUVES EAU'
    elif inv.startswith('56') and '-' in inv:
        supp = 'FOURNISSEUR OUTILLAGE (56...)'
    elif inv.startswith('10') and len(inv) > 8:
        supp = 'ÉNERGIE (10...)'
    elif '260' in inv and len(inv) == 9:
        supp = 'ASSAINISSEMENT / VIDANGE (260...)'
    elif 'FAS25' in inv:
        supp = 'ALARME FAS'
    elif '00004280' in inv:
        supp = 'CHARTE GRAPHIQUE'
    elif '4690062246' in inv:
        supp = 'BILLETTIQUE TRANSPORT'
    elif 'FACT-20251203-01335' in inv:
        supp = 'LOCATION VAE (RÉGULE MANDAT 20367)'
    elif '9220' in inv:
        supp = 'ARMOIRE / STOCKAGE BATTERIES'
    elif 'FAC-002839' in inv or 'FAC-003362' in inv:
        supp = 'REMORQUE VELOMOOVE'
    elif 'F-2026-10' in inv or inv == '20260000000000000049':
        supp = 'ÉTUDE AMÉNAGEMENT LOCAL'
    else:
        supp = f"AUTRE ({inv[:8]})"
    
    hm_suppliers[supp]['ht'] += x['ht']
    hm_suppliers[supp]['ttc'] += x['ttc']
    hm_suppliers[supp]['count'] += 1
    hm_suppliers[supp]['desc'].add(desc[:40])
    hm_suppliers[supp]['invs'].append(inv)

print("\nHors Marché par Fournisseur / Poste reconstitué:")
for supp, d in sorted(hm_suppliers.items(), key=lambda x: x[1]['ht'], reverse=True):
    print(f"  {supp:35} | {d['count']:3} mandats | HT: {d['ht']:>10,.2f} € | TTC: {d['ttc']:>10,.2f} €")
