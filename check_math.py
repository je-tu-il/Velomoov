import json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

for m in mandats:
    if 'EB000453/L26' in m['raw_body']:
        print('Raw body EB000453/L26:')
        print(m['raw_body'])

print('\n=== VERIFICATION COHERENCE HT + TVA = TTC ===')
inconsistencies = []
for i, m in enumerate(mandats):
    ht = m['ht']
    tva = m['tva']
    ttc = m['ttc']
    diff = round(ht + tva - ttc, 2)
    if abs(diff) > 0.05:
        inconsistencies.append((i, m, diff))
        desc = m['desc'].replace('\n', ' ')
        print(f"Ligne {i}: HT {ht:,.2f} + TVA {tva:,.2f} = {ht+tva:,.2f} != TTC {ttc:,.2f} (diff: {diff:,.2f} €) | Inv: {m['inv_num']} | Desc: {desc[:50]}")

print(f"\nTotal incohérences de calcul HT+TVA!=TTC: {len(inconsistencies)}")
