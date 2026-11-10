import json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

# Categories of maintenance
# 1. External Maintenance / Supervision Contracts
cat_contracts = []
# 2. Spare parts / cycles components (jantes, moteurs, câbles, batteries, quincaillerie cycles)
cat_parts = []
# 3. Workshop tools & maintenance equipment (outillage, établis, armoires de charge batteries)
cat_tools = []
# 4. Workshop facility running costs (sanitaires, cuves eau, serrurerie atelier, aménagement)
cat_facility = []

for m in mandats:
    desc = m['desc'].lower()
    nat = m['nature']
    fam = m['libelle_famille'].lower()
    ht = m['ht']
    ttc = m['ttc']
    
    # Exclude the big acquisition lines (L1-19 EC5 103k, Acquisition 586k, Dalles 93k/90k/21k, regul 29k, charte 4k, communication 16k)
    if '586' in str(ht) or '103' in str(ht) or 'dalle' in desc or 'génie civil' in desc or 'charte' in desc or 'billettique' in desc or 'communication' in desc:
        continue
    if ht == 29437.60:
        continue
    
    # 1. External Maintenance / Redevance exploitation / supervision
    if 'maintenance vélomoove' in desc or (ht == 63756.0 and 'accord cadre' in desc):
        cat_contracts.append(m)
    # 2. Pièces détachées & composants vélos
    elif any(k in desc for k in ['pièce', 'pieces', 'détachée', 'jante', 'moteur', 'pogopin', 'batterybase', 'fournitures cycles', 'antivol', 'matériel divers pour vélos', 'assemblage']):
        cat_parts.append(m)
    # 3. Outillage & équipement atelier
    elif any(k in desc for k in ['outillage', 'outils', 'établi', 'armoire pour batteries', 'conteneur de stockage pour batteries', 'clé', 'équipement vé']):
        cat_tools.append(m)
    # 4. Logistique atelier (eau, cuves, sanitaires, local)
    elif any(k in desc for k in ['cuve', 'sanitaire', 'wc', 'chapelle', 'local', 'serrurerie']):
        cat_facility.append(m)

print("=== 1. CONTRATS / PRESTATIONS DE MAINTENANCE EXTERNE ===")
c_ht = sum(m['ht'] for m in cat_contracts)
c_ttc = sum(m['ttc'] for m in cat_contracts)
print(f"Total: {len(cat_contracts)} mandats | HT: {c_ht:,.2f} € | TTC: {c_ttc:,.2f} €")
for m in cat_contracts:
    print(f"  {m['date_piece']} | HT: {m['ht']:>8.2f} € | Desc: {m['desc'].replace(chr(10), ' ')}")

print("\n=== 2. PIÈCES DÉTACHÉES ET COMPOSANTS VÉLOS ===")
p_ht = sum(m['ht'] for m in cat_parts)
p_ttc = sum(m['ttc'] for m in cat_parts)
print(f"Total: {len(cat_parts)} mandats | HT: {p_ht:,.2f} € | TTC: {p_ttc:,.2f} €")
for m in sorted(cat_parts, key=lambda x: x['ht'], reverse=True)[:10]:
    print(f"  {m['date_piece']} | HT: {m['ht']:>8.2f} € | Desc: {m['desc'].replace(chr(10), ' ')}")

print("\n=== 3. OUTILLAGE ET ÉQUIPEMENT DE L'ATELIER DE MAINTENANCE ===")
t_ht = sum(m['ht'] for m in cat_tools)
t_ttc = sum(m['ttc'] for m in cat_tools)
print(f"Total: {len(cat_tools)} mandats | HT: {t_ht:,.2f} € | TTC: {t_ttc:,.2f} €")
for m in sorted(cat_tools, key=lambda x: x['ht'], reverse=True)[:8]:
    print(f"  {m['date_piece']} | HT: {m['ht']:>8.2f} € | Desc: {m['desc'].replace(chr(10), ' ')}")

print("\n=== 4. FRAIS DE FONCTIONNEMENT LOGISTIQUE ATELIER (CUVES, WC, SERRURERIE) ===")
# Note: EB000453/L26 has 2000€ typo in HT (2460.37 vs 460.37)
f_ht = sum(m['ht'] for m in cat_facility)
f_ht_corr = f_ht - 2000.0 if any('EB000453/L26' in m['raw_body'] for m in cat_facility) else f_ht
f_ttc = sum(m['ttc'] for m in cat_facility)
print(f"Total: {len(cat_facility)} mandats | HT brut: {f_ht:,.2f} € (corrigé: {f_ht_corr:,.2f} €) | TTC: {f_ttc:,.2f} €")
