# 🚲 VéloMoove — Audit Financier, Contractuel et Comptable

## 📌 Présentation du Projet
Ce dossier constitue un **audit d'investigation complet et indépendant** du marché public et des dépenses engagées pour le service public de vélos en libre-service (VLS) et de location longue durée (LLD) **VéloMoove**, déployé par la **Communauté de Communes du Bassin de Pompey (54)**.

L'objectif de cet espace est de centraliser les pièces contractuelles, d'extraire et de structurer l'intégralité des mandats de paiement de la comptabilité publique (norme M57 / M14), d'automatiser l'analyse mathématique et d'identifier les anomalies juridico-financières potentielles.

---

## 🏛️ Les Acteurs et le Cadre Juridique
1. **Acheteur public / Pouvoir adjudicateur :** Communauté de Communes du Bassin de Pompey (54).
2. **Centrale d'achat :** CATP (Centrale d'Achat du Transport Public) — marché cadre national.
3. **Titulaire industriel :** Groupement FIFTEEN (anciennement Smoove / Zoov) — vélos à assistance électrique (VAE) connectés, bornes et stations de recharge en enfilade.
4. **Contrat :** Marché subséquent CATP n° `2023-11L1-19` (identifiant comptable interne `16-2025`), notifié début 2025.
   - **Type :** Accord-cadre à bons de commande sans minimum, avec un **plafond maximum légal de 1 215 000,00 € HT**.

---

## 📊 Chiffres Clés de l'Audit (à date d'octobre 2026)
* **207 mandats de paiement** analysés et vérifiés.
* **1 184 975,41 € HT** mandatés (soit **1 182 975,41 € HT** après correction d'une coquille de saisie).
* **1 418 204,72 € TTC** déboursés au total par la collectivité.
* **Répartition budgétaire :**
  - **Chapitre 21 (Investissement corporel) :** 1 034 816,25 € HT (87,5 % TTC) — vélos, stations, génie civil, bornes.
  - **Chapitre 20 (Investissement incorporel) :** 22 300,00 € HT (1,9 % TTC) — études et logiciels.
  - **Chapitre 011 (Fonctionnement) :** 127 859,16 € HT (10,6 % TTC) — énergie, maintenance, outillage, logistique d'atelier.
* **Consommation du marché principal CATP (16-2025) :**
  - 1 036 242,96 € HT mandatés sur un plafond de 1 215 000,00 € HT (**85,3 % de consommation**).
  - Marge restante avant dépassement illégal : **178 757,04 € HT**.

---

## 🗂️ Structure et Fichiers du Répertoire

```
Velomoov/
├── BILAN_GLOBAL_PROJET_VELOMOOV.md    # 📄 Rapport d'audit exhaustif et vulgarisé (20 KB)
│
├── Pièces Contractuelles et Officielles (PDF / DOCX) :
│   ├── Acte d'engagement.pdf          # Acte d'engagement signé
│   ├── 2023-11L1_AE_Fifteen.pdf       # AE spécifique groupement Fifteen / CATP
│   ├── 2023-11L1_Courrier_notification.pdf # Lettre de notification du marché
│   ├── 2023-11_RC.pdf                 # Règlement de la Consultation
│   ├── 2023-11-L1-19 - EC7.pdf        # Cahier des charges / Spécifications techniques
│   ├── AAPC.pdf                       # Avis d'Appel Public à la Concurrence
│   ├── BOAMP.pdf                      # Publication au BOAMP
│   ├── 278210-2023 - TED.pdf          # Publication au Journal Officiel européen (TED)
│   ├── fichier_registre_des_publications.pdf # Registre légal de publication
│   ├── FACTURE VELOMOOV.pdf           # Extrait de factures et relevés de mandat
│   └── Conditions générales d'utilisation.docx # CGU usagers du service
│
├── Pipeline d'Extraction et Scripts Python :
│   ├── analyze_data.py               # Analyse globale des mandats et catégorisation
│   ├── check_16_2025.py              # Vérification stricte du plafond CATP n°16-2025
│   ├── check_math.py                 # Contrôle de cohérence arithmétique (HT + TVA = TTC)
│   ├── check_other_marches.py         # Recensement des achats tiers et hors-marché
│   ├── detailed_breakdown.py         # Décomposition par chapitre, tiers et période
│   ├── investigate_anomalies.py      # Détecteur d'anomalies de saisie et dépassements
│   ├── run_analysis.py               # Script orchestrateur principal
│   ├── theme_analysis.py             # Analyse thématique (Stations, Vélos, Atelier, Réseau)
│   └── generate_report.py            # Générateur du rapport markdown global
│
├── Données Structurées (JSON) :
│   ├── parsed_mandats.json           # Premier jeu extrait des mandats
│   └── parsed_mandats_complete.json  # Base de données consolidée des 207 mandats
│
└── Extraits Textuels Bruts (Scratch) :
    ├── scratch_AE_Fifteen.txt
    ├── scratch_Courrier_notification.txt
    ├── scratch_EC7.txt
    ├── scratch_FACTURE.txt
    └── scratch_RC.txt
```

---

## 🛠️ Utilisation des Outils d'Analyse

Les scripts utilisent la bibliothèque standard Python 3.

### 1. Relancer l'analyse globale des mandats
```bash
python run_analysis.py
```

### 2. Contrôler les anomalies et le plafond légal
```bash
python check_16_2025.py
python investigate_anomalies.py
python check_math.py
```

### 3. Re-générer le rapport complet
```bash
python generate_report.py > BILAN_GLOBAL_PROJET_VELOMOOV.md
```

---

## 🔍 Anomalies et Points d'Attention Détectés par l'Audit

1. **Erreur matérielle de saisie sur le mandat EB000453/L26 :**
   - HT saisi : **5 083,33 €** | TTC saisi : **3 700,00 €**.
   - En réalité, pour 3 700,00 € TTC avec TVA à 20%, le HT réel est de **3 083,33 €**.
   - Cette faute de frappe gonfle artificiellement le total HT comptabilisé de **2 000,00 € HT**.
2. **Plafond du marché CATP (16-2025) :**
   - 85,3 % du montant maximum a déjà été engagé. L'exploitation sur 2026/2027 nécessite impérativement un avenant ou un marché d'exploitation dédié sous peine de gestion de fait ou dépassement contractuel illégal.
3. **Achats hors marché / prestations connexes :**
   - Plus de 170 000 € TTC ont été engagés auprès de tiers (génie civil, raccordements Enedis, outillage, location de containers/sanitaires) en dehors du contrat Fifteen/CATP, à ventiler scrupuleusement sous les seuils de mise en concurrence.

---

## 📋 Directives pour une IA ou un Repreneur
* Pour toute question financière ou décisionnelle, **consulter en priorité [BILAN_GLOBAL_PROJET_VELOMOOV.md](file:///e:/Reste/PROJET_PERSO/Velomoov/BILAN_GLOBAL_PROJET_VELOMOOV.md)** qui détaille chaque mandat, chaque fournisseur et l'ensemble des règles juridiques applicables.
* Si de nouveaux mandats comptables sont fournis, les injecter dans `parsed_mandats_complete.json` puis relancer `python generate_report.py`.
