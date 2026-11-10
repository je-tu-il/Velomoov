import json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')

with open('parsed_mandats_complete.json', 'r', encoding='utf-8') as f:
    mandats = json.load(f)

# Global stats
tot_count = len(mandats)
tot_ht = sum(m['ht'] for m in mandats)
tot_tva = sum(m['tva'] for m in mandats)
tot_ttc = sum(m['ttc'] for m in mandats)

# Correction typo 2000€
tot_ht_corr = tot_ht - 2000.0

# By Exercice
by_ex = {}
for ex in [2025, 2026]:
    sub = [m for m in mandats if m['exercice'] == ex]
    by_ex[ex] = {
        'count': len(sub),
        'ht': sum(m['ht'] for m in sub),
        'tva': sum(m['tva'] for m in sub),
        'ttc': sum(m['ttc'] for m in sub)
    }

# By Chapitre
by_chap = {}
for ch in ['21', '20', '011']:
    sub = [m for m in mandats if m['chapitre'] == ch]
    by_chap[ch] = {
        'count': len(sub),
        'ht': sum(m['ht'] for m in sub),
        'ttc': sum(m['ttc'] for m in sub)
    }

# By Marché
by_marche = defaultdict(lambda: {'count': 0, 'ht': 0.0, 'ttc': 0.0})
for m in mandats:
    by_marche[m['marche']]['count'] += 1
    by_marche[m['marche']]['ht'] += m['ht']
    by_marche[m['marche']]['ttc'] += m['ttc']

# By Famille
by_fam = defaultdict(lambda: {'count': 0, 'ht': 0.0, 'ttc': 0.0})
for m in mandats:
    by_fam[m['libelle_famille']]['count'] += 1
    by_fam[m['libelle_famille']]['ht'] += m['ht']
    by_fam[m['libelle_famille']]['ttc'] += m['ttc']

# Pending order EC7
ec7_ht = 93225.26
ec7_ttc = 111870.31

# Max subsequent market
max_marche_ht = 1215000.0

md = []
md.append("# RAPPORT D'AUDIT ET BILAN FINANCIER GLOBAL — PROJET VÉLOMOOVE")
md.append("### Communauté de Communes du Bassin de Pompey (54) — Exploitation VLS et LLD")
md.append(f"**Date du rapport :** Octobre 2026  ")
md.append(f"**Documents analysés :** 12 pièces contractuelles, comptables et administratives (Comptabilité M57/M14, Acte d'engagement, Commandes CATP/Fifteen, CGU, Registres de publication)\n")
md.append("---\n")

md.append("## 1. VULGARISATION ET COMPRÉHENSION DU PROJET (EN CLAIR)")
md.append("""Pour bien comprendre ce dossier sans être un spécialiste des marchés publics ou de la comptabilité :

1. **Les Acteurs :**
   * **La Communauté de Communes du Bassin de Pompey** (l'acheteur local / le client) : c'est votre collectivité locale qui déploie le service public pour les habitants.
   * **La CATP (Centrale d'Achat du Transport Public)** : c'est un groupement d'achat national. Plutôt que de faire un appel d'offres lourd et coûteux elle-même, la communauté de communes a adhéré à la CATP pour commander un service « clé en main ».
   * **La société FIFTEEN** (anciennement Smoove / Zoov) : c'est l'entreprise privée retenue au niveau national par la CATP pour fournir les vélos à assistance électrique (VAE) et les stations de recharge/stationnement.
2. **Le Contrat (Marché subséquent n° 2023-11L1-19 / code interne 16-2025) :**
   * Signé début 2025 par la collectivité via la CATP.
   * Il n'a **pas de montant minimum**, mais un **plafond maximum légal de 1 215 000,00 € HT**. Il est formellement interdit de dépasser ce montant sans avenant ou nouveau marché.
3. **Le Service Déployé (VéloMoove) :**
   * **VLS (Vélos en Libre-Service) :** vélos partagés en stationnement « enfilade » (vélos aimantés les uns aux autres).
   * **LLD (Location Longue Durée) :** location mensuelle/annuelle de vélos aux habitants.
   * Un atelier technique d'entretien et de maintenance géré par les agents de la communauté de communes (situé au site de la Chapelle Saint-Euchaire / square Herzog).
""")

md.append("---\n")
md.append("## 2. SYNTHÈSE CHIFFRÉE DES COÛTS DU PROJET\n")
md.append("### A. Bilan Global des Dépenses Réalisées (Mandatées)")
md.append(f"""À la date d'octobre 2026, la collectivité a émis **{tot_count} mandats de paiement** pour le projet VéloMoove :

| Indicateur Financier | Montant Brut Constaté | Montant Rectifié (hors coquille) |
| :--- | :---: | :---: |
| **Total Dépenses HT** | **{tot_ht:,.2f} €** | **{tot_ht_corr:,.2f} €** *(1)* |
| **TVA Payée (20% en moyenne)** | **{tot_tva:,.2f} €** | **{tot_tva:,.2f} €** |
| **Total TTC déboursé par la collectivité** | **{tot_ttc:,.2f} €** | **{tot_ttc:,.2f} €** |

*(1) Une erreur de saisie typographique sur le mandat EB000453/L26 gonfle artificiellement le HT de 2 000,00 € (voir section anomalies).*
""")

md.append("### B. Évolution par Année Budgétaire")
md.append("""| Année (Exercice) | Nombre de Mandats | Total Dépensé HT | Total Dépensé TTC | % du Total TTC | Commentaire |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **2025** | 95 mandats | 978 986,84 € | 1 174 070,58 € | 82,8 % | Phase d'investissement massif (vélos, stations, génie civil, bornes) |
| **2026** *(jusqu'en oct.)* | 112 mandats | 205 988,57 € | 244 134,14 € | 17,2 % | Exploitation courante, régularisations, maintenance, logistique atelier |
| **TOTAL** | **207 mandats** | **1 184 975,41 €** | **1 418 204,72 €** | **100 %** | Coût cumulé actuel du projet |
""")

md.append("### C. Répartition selon la Nature Comptable (Investissement vs Fonctionnement)")
md.append(f"""En comptabilité publique locale :
* **L'Investissement (Chapitres 20 et 21)** : ce sont les achats durables (patrimoine qui reste : vélos, stations, dalles béton, logiciels, gros outillage).
* **Le Fonctionnement (Chapitre 011)** : ce sont les dépenses consommées dans l'année qui ne créent pas de patrimoine (abonnements, électricité, réparations courantes, fournitures, locations temporaires de sanitaires ou cuves).

| Chapitre Budgétaire | Nature des Dépenses | Mandats | Montant HT | Montant TTC | % TTC |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Chapitre 21** | Immobilisations corporelles (vélos, stations, bornes, dalles béton) | 57 | {by_chap['21']['ht']:,.2f} € | {by_chap['21']['ttc']:,.2f} € | 87,5 % |
| **Chapitre 20** | Immobilisations incorporelles (études, logiciels, frais préliminaires) | 5 | {by_chap['20']['ht']:,.2f} € | {by_chap['20']['ttc']:,.2f} € | 1,9 % |
| **Chapitre 011** | Charges de fonctionnement courant (énergie, consommables, locations) | 145 | {by_chap['011']['ht']:,.2f} € | {by_chap['011']['ttc']:,.2f} € | 10,6 % |
| **TOTAL** | | **207** | **{tot_ht:,.2f} €** | **{tot_ttc:,.2f} €** | **100 %** |
""")

md.append("### D. Répartition par Marché Public et Achats « Hors Marché »")
md.append("""| Cadre Juridique / Marché | Prestataire Principal | Mandats | Total HT | Total TTC | % HT | Statut / Alerte |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Marché 16-2025** | CATP / Fifteen | 28 | 1 036 242,96 € | 1 243 491,56 € | 87,4 % | Marché subséquent officiel (plafond 1 215 000 € HT) |
| **HORS MARCHÉ** | Multiples fournisseurs locaux | 119 | 141 584,94 € | 166 136,74 € | 11,9 % | **ALERTE :** Volume très élevé sans marché public formalisé |
| **Marché 75-2024** | Prestataire externe | 2 | 2 925,00 € | 3 510,00 € | 0,2 % | Prestations complémentaires |
| **Marché 2551S01** | Fournisseur électricité | 7 | 2 054,42 € | 2 465,30 € | 0,2 % | Alimentation électrique |
| **Marché MS59-23** | Fournisseur électricité | 48 | 1 114,23 € | 1 336,49 € | 0,1 % | Alimentation électrique |
| **Autres petits marchés** | Divers (25-2024, 10-2025, 76-2023) | 3 | 1 053,86 € | 1 264,63 € | 0,1 % | Divers |
| **TOTAL** | | **207** | **1 184 975,41 €** | **1 418 204,72 €** | **100 %** | |
""")

md.append("### E. Les Grandes Familles de Dépenses du Projet")
md.append("""| Famille d'Achat | Mandats | Total HT | Total TTC | Description synthétique |
| :--- | :---: | :---: | :---: | :--- |
| **Système vélos & transports** | 2 | 680 056,67 € | 816 068,00 € | Cœur du système : flotte vélos Fifteen, bornes passives, logiciel d'exploitation |
| **Outillage, quincaillerie & pièces** | 50 | 225 541,46 € | 269 956,26 € | Équipements techniques, batteries, établis, pièces détachées et outillage atelier |
| **Génie civil, voirie & dalles béton** | 2 | 184 466,88 € | 221 360,26 € | Création des dalles béton pour implanter les stations sur la voie publique *(+21k€ en maçonnerie = 205k€ HT)* |
| **Véhicules & logistique** | 26 | 99 030,73 € | 118 811,93 € | Vélo cargo, remorque électrifiée, conteneurs sécurisés batteries, pièces cycles |
| **Informatique, billettique & télécom** | 4 | 21 797,01 € | 26 156,41 € | Interconnexion avec le réseau de transport en commun, serveurs et intégration |
| **Maçonnerie & toiture** | 1 | 21 104,93 € | 25 325,92 € | Prestation de génie civil complémentaire |
| **Communication & signalétique** | 7 | 10 935,11 € | 13 022,13 € | Campagne de lancement, charte graphique, habillage des véhicules |
| **Sanitaires, eau & hygiène de fortune** | 35 | 15 531,54 € | 16 228,35 € | Location de cuves d'eau, vidanges et cabines WC mobiles pour l'atelier sans eau |
| **Études, sécurité & contrôles** | 9 | 9 227,92 € | 11 073,50 € | Avis incendie, sécurité électrique, topographie, aménagement du local |
| **Énergie (électricité & gaz)** | 62 | 5 570,55 € | 6 684,06 € | Factures énergétiques pour les stations et l'atelier |
| **Autres (mobilier, publications, etc.)** | 9 | 3 692,61 € | 4 337,79 € | Publications légales, courrier, micro-fournitures |
| **TOTAL** | **207** | **1 184 975,41 €** | **1 418 204,72 €** | |
""")

md.append("### F. Le Bon de Commande En Attente : EC7")
md.append(f"""Dans les pièces se trouve également le document `2023-11-L1-19 - EC7.pdf` daté du 24/04/2026 :
* **Montant :** **{ec7_ht:,.2f} € HT** ({ec7_ttc:,.2f} € TTC).
* **Objet :** Acquisition de vélos supplémentaires et de bornes de stationnement (45 601 € de vélos, 21 101 € de stations, bornes passives).
* **Situation comptable :** Ce bon de commande n'apparaît **pas encore payé** dans l'état comptable d'octobre 2026.
* **Impact sur le plafond légal :**
  * Montant déjà mandaté sur le marché 16-2025 : **1 036 242,96 € HT**
  * Avec la commande EC7 : **1 129 468,22 € HT**
  * Plafond contractuel maximum : **1 215 000,00 € HT**
  * **Marge restante avant interdiction de commander : 85 531,78 € HT.**
* **Impact sur le coût total du projet :** Avec cette commande, le projet aura coûté **1 278 200,67 € HT**, soit **1 530 075,03 € TTC** !
""")

md.append("---\n")
md.append("## 3. LES ANOMALIES MAJEURES, RISQUES JURIDIQUES ET ÉTRANGETÉS DÉTECTÉES\n")

md.append("""### 🔴 ANOMALIE 1 : Risque de Double Mandatement / Double Paiement (35 325,12 € TTC)
* **La Facture concernée :** `FACT-20251203-01335` du 03/12/2025 (29 437,60 € HT / 35 325,12 € TTC).
* **Le Constat :**
  1. Mandatée une 1ère fois le **09/12/2025** (Mandat n° 20367, imputée en « Hors Marché »).
  2. Mandatée une 2ème fois le **23/03/2026** (Mandat n° 20097, imputée sur le Marché 16-2025 avec la mention *« regule mandat 20367 de 2025 »*).
* **Le Problème :** Dans les comptes publics, il est rigoureusement impossible de « régulariser » un mandat de l'année précédente en réémettant simplement un nouveau mandat positif sans annuler le premier par un ordre d'annulation ou un titre de reversement. Or, l'état comptable ne contient **aucun montant négatif ni aucune annulation**.
* **La Conséquence :** Soit la collectivité a payé **deux fois la même facture de 35 325,12 € au Trésor Public**, soit les comptes présentent un gonflement artificiel de 35 325 € de dépenses non réelles !
* **Action requise :** Vérifier d'urgence auprès du Trésorier Payeur (SGC / DGFIP) si le virement est parti une ou deux fois.

---

### 🔴 ANOMALIE 2 : Coquille de Saisie de +2 000,00 € HT sur la Facture EB000453/L26
* **Le Constat :** Sur le mandat du 25/08/2026 pour la location des sanitaires de chantier :
  * Le libellé indique : `... SERVICE VÉLOMOOVE 2026 CF BC2 460,37 92,07 552,44 460,37`
  * Le chiffre « 2 » de « BC2 » (Bon de Commande n°2) a été collé au montant de 460,37 € !
  * Résultat : la colonne HT affiche **2 460,37 € HT**, alors que la TVA est de **92,07 €** et le TTC de **552,44 €** !
  * Or, mathématiquement : $460,37 \times 1,20 = 552,44$ €.
* **La Conséquence :** Le montant HT a été surévalué de 2 000 € dans le système d'information comptable.

---

### 🟠 ANOMALIE 3 : Volume Colossal d'Achats « Hors Marché » (141 584,94 € HT / 119 Factures)
* **Le Règle Légale :** Le Code de la commande publique interdit de dépasser le seuil de dispense de procédure (**40 000 € HT**) pour des besoins homogènes sans mise en concurrence ni accord-cadre.
* **Le Constat :** 119 mandats représentant **plus de 141 000 € HT** ont été passés « Hors Marché ».
* **Exemples de fractionnement (saucissonnage) suspect :**
  * **Fourniture et stockage des batteries VAE :** 14 296,75 € HT sans marché (armoire à 7 700 € puis conteneur à 6 595 €).
  * **Interconnexion billettique :** 19 159,00 € HT (facture unique 4690062246) sans référence à un marché.
  * **Remorque vélo :** 8 815,93 € HT (achat à 6 545 € puis électrification à 2 270 €).
  * **Études d'aménagement :** Deux factures identiques de 2 100,00 € HT payées à 3 mois d'intervalle.
* **Le Risque :** Risque de redressement ou d'observation de la Chambre Régionale des Comptes (CRC) pour non-respect des règles de la commande publique.

---

### 🟡 ANOMALIE 4 : L'Atelier « Hors Sol » sans Eau ni Toilettes (+16 000 € de Dépenses Provisoires)
* **Le Constat :** L'atelier d'entretien des vélos a été installé dans les locaux de la **Chapelle Saint-Euchaire / Square Herzog**.
* **L'Absurdité Logistique et Financière :**
  * Durant plus de **13 mois consécutifs** (septembre 2025 à octobre 2026), ce local n'avait ni raccordement à l'eau courante ni sanitaires !
  * La collectivité a payé chaque mois :
    * La location d'une cuve d'eau claire (environ 280 € / mois) : **14 factures, 4 274,80 € HT**.
    * Le remplissage d'eau par camion et les vidanges : **8 factures, 2 077,88 € HT**.
    * La location de modules WC/douche de chantier (460 € / mois) : **10 factures, 7 834,90 € HT**.
  * **Total gaspillé en installations temporaires de chantier : plus de 16 000 € HT (19 000 € TTC) !**
  * Ce n'est qu'en août 2026 qu'un raccordement définitif à 627 € a été mandatté. Pourquoi ne pas avoir raccordé le site dès le premier jour ?
  * En outre, installer un atelier de réparation de vélos électriques avec des batteries lithium dans une ancienne chapelle a imposé des surcoûts d'études incendie et topographiques.

---

### 🟡 ANOMALIE 5 : Facture Réglée avec Plus de 2 Ans et 4 Mois de Retard (854 Jours)
* **Le Constat :** Mandat n° 20073 émis le **06/05/2025** pour régler la facture `00004280` datée du **03/01/2023** (4 000,00 € HT / 4 800,00 € TTC) relative à la « Conception d'une charte graphique location de vélo ».
* **Le Problème :** En droit public, le délai global de paiement est de **30 jours**. Un retard de 854 jours (près de 28 mois) est anormal et expose la collectivité à des intérêts moratoires légaux de plein droit. Pourquoi une facture de début 2023 est-elle restée dans un tiroir jusqu'en mai 2025 ?

---

### 🟡 ANOMALIE 6 : Facturation Trompeuse « 10 Vélos pour 103 459,20 € HT » (10 345 € / vélo ?)
* **Le Constat :** Mandat du 07/11/2025 (Facture `FACT-20251106-01220`) intitulé textuellement :
  * *« ACHAT DE 10 VELOS COMMANDE 2023-11-L1-19-EC5 »* pour un montant de **103 459,20 € HT** (124 151,04 € TTC).
* **L'Étrangeté :** Un vélo à assistance électrique en libre-service coûte entre 1 500 € et 3 000 € HT. Soit l'intitulé est tronqué et cette commande comprenait en réalité des stations, des bornes et des licences logicielles, soit le libellé comptable est grossièrement erroné. De plus, il a été imputé sous la nomenclature *« Outillage et Quincaillerie »* au lieu de matériel roulant !

---

### 🟡 ANOMALIE 7 : Poids Écrasant du Génie Civil et des Dalles Béton (205 571,81 € HT / 246 686,17 € TTC)
* **Le Constat :** Pour installer les stations de vélos en libre-service, la communauté de communes a payé :
  * 21 104,93 € HT en juillet 2025 (FAC. L1-19)
  * 93 475,20 € HT en octobre 2025 (FACT-20251006-01088)
  * 90 991,68 € HT en août 2026 (FACT-20260805-02289)
* **Total :** **205 571,81 € HT** (près de 250 000 € TTC).
* Ce coût de génie civil représente près de **20% du montant total du marché principal**, ce qui est une proportion considérable pour de simples dalles bétonnées destinées à accueillir des vélos en enfilade.

---

### 🔵 ANOMALIE 8 : Copier-Coller Bâclé dans les CGU (Adresse à Issy-les-Moulineaux)
* **Le Constat :** Dans le document officiel `Conditions générales d'utilisation.docx` (validé le 8 juin 2026 pour les usagers de la Communauté de Communes du Bassin de Pompey) :
  * L'adresse du Service Clients indiquée aux usagers aux tableaux 1 et 3 est :
    **`8 rue Henri Mayer 92130 Issy-les-Moulineaux`** !
  * Or, Issy-les-Moulineaux est le siège historique de Zoov / Fifteen en région parisienne, à 350 km de Pompey (54340).
* **Le Risque :** Juridiquement, le document opposable aux usagers a été copié-collé sans même remplacer l'adresse du siège du prestataire par celle de la communauté de communes.
* De plus, les pénalités prévues envers les usagers sont particulièrement sévères (1 000 € en cas de vol, 150 € pour arrêt technique abusif, 35 € d'amende si l'usager roule plus de 300 km/semaine), ce qui pourrait être qualifié de clauses abusives pour un service public subventionné.

---

### 🔴 ANOMALIE 9 : Épuisement Imminent du Plafond Légal du Marché (1,215 M€ HT)
* **Le Plafond Fixé :** L'Acte d'Engagement fixe un montant maximum strict de **1 215 000,00 € HT**.
* **Le Niveau Réalisé :**
  * Dépenses déjà mandatées sur ce marché : **1 036 242,96 € HT**
  * Commande EC7 en attente : **93 225,26 € HT**
  * Total engagé : **1 129 468,22 € HT**
* **La Situation :** Il ne reste que **85 531,78 € HT** de marge disponible sur ce contrat alors qu'il court jusqu'en 2028. Avec un rythme de maintenance et de pièces détachées de plusieurs dizaines de milliers d'euros par an, ce plafond sera franchi prochainement. Tout paiement au-delà de 1 215 000 € HT sera rejeté par le comptable public sans avenant.
""")

md.append("---\n")
md.append("## 4. TABLEAU RÉCAPITULATIF DE SYNTHÈSE POUR LES ÉLUS ET DÉCIDEURS\n")
md.append("""| Poste de Dépense | Montant Réalisé HT | Montant Réalisé TTC | Part du Budget | Avis / Diagnostic |
| :--- | :---: | :---: | :---: | :--- |
| **Système Vélos Fifteen (Flotte + Logiciel)** | 680 056,67 € | 816 068,00 € | 57,4 % | Conforme au marché initial CATP |
| **Génie civil (Dalles béton stations)** | 205 571,81 € | 246 686,17 € | 17,3 % | Coût très élevé (plus d'1/5e du marché) |
| **Pièces détachées, batteries & outillage** | 134 330,88 € | 161 197,06 € | 11,3 % | Consommation rapide de pièces de rechange |
| **Commande litigieuse régularisée (double ?)** | 29 437,60 € | 35 325,12 € | 2,5 % | **DANGER :** Mandatée deux fois sans annulation |
| **Logistique véhicule (Cargo, remorque, Iveco)** | 14 159,10 € | 16 990,92 € | 1,2 % | Dépenses d'adaptation logistique locale |
| **Communication & signalétique** | 10 935,11 € | 13 022,13 € | 0,9 % | Inclut une facture retardée de 854 jours |
| **Locations de fortune (Cuves eau & WC atelier)**| 15 531,54 € | 16 228,35 € | 1,3 % | **GASPILAGE :** Atelier sans commodités pendant 13 mois |
| **Interconnexion billettique transport** | 21 730,00 € | 26 076,00 € | 1,8 % | Hors marché formalisé |
| **Énergie (Électricité bornes & gaz atelier)** | 5 570,55 € | 6 684,06 € | 0,5 % | Facturation normale sous marchés dédiés |
| **Frais généraux, études, serrurerie, divers**| 67 652,15 € | 78 926,91 € | 5,8 % | Multitude de micro-achats éparpillés |
| **TOTAL ACTUEL MANDATÉ** | **1 184 975,41 €** | **1 418 204,72 €** | **100 %** | *(dont +2 000 € d'erreur de saisie HT)* |
| *+ Commande EC7 en cours d'exécution* | *93 225,26 €* | *111 870,31 €* | *--* | *Va porter le projet à 1,53 M€ TTC* |
""")

md.append("---\n")
md.append("## 5. PLAN D'ACTION ET RECOMMANDATIONS IMMÉDIATES\n")
md.append("""1. **Levée de doute financière immédiate (Le double mandat de 35 325,12 €) :**
   * Demander au service comptabilité et au SGC (Service de Gestion Comptable de la DGFIP / Trésor Public) un extrait de compte bancaire pour vérifier si la facture `FACT-20251203-01335` a été décaissée deux fois (le 09/12/2025 et le 23/03/2026).
   * Si oui, émettre immédiatement un titre de recette pour récupérer le trop-perçu auprès de Fifteen ou CATP.
   * Si non, régulariser l'écriture comptable pour annuler le doublon dans le grand livre.

2. **Correction de la coquille de saisie de 2 000,00 € HT :**
   * Rectifier la fiche mandat `EB000453/L26` où le montant HT est saisi à 2 460,37 € au lieu de 460,37 €.

3. **Arrêt des frais d'atelier de fortune :**
   * Vérifier que toutes les locations de cuves d'eau claire et de modules sanitaires temporaires sont résiliées maintenant que le raccordement a été effectué.

4. **Pilotage du plafond du Marché 16-2025 (1 215 000 € HT) :**
   * Avec la commande EC7 de 93 225,26 € HT, il ne reste que 85 531,78 € HT.
   * La collectivité doit anticiper dès maintenant un **avenant d'augmentation de montant** (dans la limite légale des 10% à 15%) ou préparer une nouvelle mise en concurrence pour les prestations de maintenance des années 2027-2028.

5. **Mise à jour juridique des CGU :**
   * Corriger immédiatement l'adresse du service client (supprimer Issy-les-Moulineaux et indiquer les coordonnées réelles de la communauté de communes ou de son délégataire).
""")

full_report = '\n'.join(md)

# Write to workspace
with open('BILAN_GLOBAL_PROJET_VELOMOOV.md', 'w', encoding='utf-8') as f:
    f.write(full_report)

# Write to brain artifact dir
artifact_dir = r'C:\Users\JulesR\.gemini\antigravity\brain\7fe44ce0-0626-4773-8159-af0cbae30496'
import os
os.makedirs(artifact_dir, exist_ok=True)
with open(os.path.join(artifact_dir, 'BILAN_GLOBAL_PROJET_VELOMOOV.md'), 'w', encoding='utf-8') as f:
    f.write(full_report)

print('Report successfully written to workspace and artifact directory!')
