import re
from collections import defaultdict

with open('scratch_FACTURE.txt', 'r', encoding='utf-8') as f:
    raw = f.read()

# Normalize
raw = re.sub(r'=== PAGE \d+ ===\n', '', raw)

pattern = r'(Mandat\s+[^\n\d]+)(\d{4})\s+(\d+)\s+(\S+)\s+(\S+)\s+(\d{2}/\d{2}/\d{4})(?:\s+(\d+))?\s*\n(.*?)(?=\nMandat|\Z)'
matches = list(re.finditer(pattern, raw, re.DOTALL))

print(f'Total matches: {len(matches)}')

records = []
for m in matches:
    m_type = m.group(1).strip()
    exercice = int(m.group(2))
    budget = m.group(3)
    no_piece = m.group(4)
    no_bord = m.group(5)
    date_piece = m.group(6)
    lot = m.group(7)
    body = m.group(8).strip()
    
    # Extract amounts: HT, TVA, TTC, Montant pour C.A.
    amts = re.findall(r'(-?\d+(?: \d{3})*,\d{2})', body)
    
    def to_float(s):
        return float(s.replace(' ', '').replace(',', '.'))
    
    ht = to_float(amts[0]) if len(amts) > 0 else 0.0
    tva = to_float(amts[1]) if len(amts) > 1 else 0.0
    ttc = to_float(amts[2]) if len(amts) > 2 else 0.0
    ca = to_float(amts[3]) if len(amts) > 3 else 0.0
    
    # invoice number and date
    inv_m = re.search(r'FAC\.?\s*(\S+)\s+DU\s+(\d{2}/\d{2}/\d{4})', body, re.IGNORECASE)
    inv_num = inv_m.group(1) if inv_m else ''
    inv_date = inv_m.group(2) if inv_m else ''
    
    # Extract description before amounts
    # In body, let's find the first amount position
    first_amt_pos = -1
    if amts:
        pos = body.find(amts[0])
        first_amt_pos = pos
    
    desc_part = body[:first_amt_pos].strip() if first_amt_pos != -1 else body
    # remove FAC... DU... from desc
    desc_clean = re.sub(r'FAC\.?\s*\S+\s+DU\s+\d{2}/\d{2}/\d{4}\s*', '', desc_part, flags=re.IGNORECASE).strip()
    
    # Extract metadata after amounts: Marché, Nature, Service, Antenne, Chapitre, Nomenclature, Libellé famille
    after_amt = body[first_amt_pos:].strip() if first_amt_pos != -1 else ''
    # remove the 4 amounts
    for a in amts[:4]:
        after_amt = after_amt.replace(a, '', 1).strip()
    
    records.append({
        'type': m_type,
        'exercice': exercice,
        'budget': budget,
        'no_piece': no_piece,
        'no_bord': no_bord,
        'date_piece': date_piece,
        'lot': lot,
        'ht': ht,
        'tva': tva,
        'ttc': ttc,
        'ca': ca,
        'inv_num': inv_num,
        'inv_date': inv_date,
        'desc': desc_clean,
        'after_amt': after_amt,
        'raw_body': body
    })

total_ht = sum(r['ht'] for r in records)
total_tva = sum(r['tva'] for r in records)
total_ttc = sum(r['ttc'] for r in records)

print(f'Total HT:  {total_ht:,.2f} €')
print(f'Total TVA: {total_tva:,.2f} €')
print(f'Total TTC: {total_ttc:,.2f} €')

by_ex = defaultdict(lambda: {'ht': 0.0, 'ttc': 0.0, 'count': 0})
for r in records:
    by_ex[r['exercice']]['ht'] += r['ht']
    by_ex[r['exercice']]['ttc'] += r['ttc']
    by_ex[r['exercice']]['count'] += 1

print('\nBy Exercice:')
for ex in sorted(by_ex.keys()):
    d = by_ex[ex]
    print(f"  {ex}: {d['count']} mandats | HT: {d['ht']:,.2f} € | TTC: {d['ttc']:,.2f} €")

# Save detailed records to inspect
import json
with open('parsed_mandats.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)
