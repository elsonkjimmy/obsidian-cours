# 00 — Présentation du Cours et Syllabus (MOC)

> **Matière :** [[ICT303]] | **Professeur :** Pr. Aminou Halidou (`aminouhalidou@gmail.com`) | **Semestre :** S1 (2026-2027) | **Type :** Note Chapeau / Index (MOC)

---

## 📋 Organisation, Évaluations & Prérequis

### Objet & Objectif du cours
* **Objet d'étude :** Le transport physique et la structuration logique de l'information numérique binaire.
* **Objectif général :** Concevoir, modéliser, dimensionner et sécuriser les mécanismes de communication des **couches 1 (Physique)** et **2 (Liaison de données)** du modèle OSI.
* **Compétences visées :** Auditer les performances d'un réseau et résoudre les problèmes d'atténuation et de bruit.

> [!TIP] Analogie d'ensemble
> Ce cours enseigne d'abord la *physique de la route* et la *mécanique du véhicule* avant d'apprendre à conduire des camions de données complexes sur des autoroutes numériques.

### Volume horaire (45 heures · 4 crédits)
| Activité | Volume | Contenu |
| :--- | :---: | :--- |
| **CM** | **24 h** | Cours magistraux (8 séances de 3 h) |
| **TD** | **12 h** | Travaux dirigés : exercices théoriques |
| **TP** | **9 h** | Travaux pratiques sur machine (Python, Wireshark) |

### Modalités d'évaluation
| Épreuve | Pondération | Modalités |
| :--- | :---: | :--- |
| **CC** | **20 %** | Contrôle continu écrit en **semaine 5** sur les théorèmes mathématiques fondamentaux |
| **TP** | **40 %** | Examen pratique : développer en **Python** un simulateur complet de chaîne de transmission |
| **Examen final** | **40 %** | Épreuve écrite de **3 heures** : synthèse rigoureuse de la totalité du syllabus |

### Prérequis académiques
1. **Algèbre de Boole :** Algèbre logique binaire.
2. **Probabilités :** Calculs de probabilités conditionnelles.
3. **Données binaires :** Représentation binaire, opérations sur les bits, registres et interfaces E/S.
4. **Programmation :** Aisance en langage C ou Python (implémentation de détection d'erreurs et simulation des codages de ligne).

---

## 🗺️ Carte Mentale du Syllabus (8 Parties)

```mermaid
flowchart TD
    ROOT["📡 ICT303 — Transmission de données"]

    ROOT --> P1["1. Fondations"]
    P1 --> P1_1["Modèle Source ➔ Destinataire"]
    P1 --> P1_2["Simplex / Half / Full-duplex"]
    P1 --> P1_3["OSI (couches 1 & 2) & TCP/IP"]

    ROOT --> P2["2. Théorie du signal"]
    P2 --> P2_1["Analogique vs Numérique"]
    P2 --> P2_2["Nyquist & Shannon-Hartley"]

    ROOT --> P3["3. Supports physiques"]
    P3 --> P3_1["Cuivre : UTP/STP & Coaxial"]
    P3 --> P3_2["Optique : Monomode & Multimode"]
    P3 --> P3_3["Sans fil : Radio & Micro-ondes"]

    ROOT --> P4["4. Encodage & Modulation"]
    P4 --> P4_1["Bande de base : NRZ, Manchester, AMI"]
    P4 --> P4_2["Modulations : ASK, FSK, PSK, QAM"]

    ROOT --> P5["5. Gestion des erreurs"]
    P5 --> P5_1["Simple vs Rafale · BER"]
    P5 --> P5_2["CRC & Code de Hamming"]

    ROOT --> P6["6. Liaison de données"]
    P6 --> P6_1["Tramage & Bit stuffing"]
    P6 --> P6_2["Stop-and-Wait, GBN, SR, ARQ"]

    ROOT --> P7["7. Multiplexage & Commutation"]
    P7 --> P7_1["FDM, WDM, TDM synchrone/asynchrone"]
    P7 --> P7_2["Circuits vs Paquets"]

    ROOT --> P8["8. Sécurité & IA"]
    P8 --> P8_1["Menaces L1/L2 & Parades"]
    P8 --> P8_2["Anomalies ML & Maintenance prédictive"]
```

---

## 📚 Navigation dans les fiches de la Séance 00

| Fiche | Parties couvertes | Points Clés |
| :--- | :--- | :--- |
| **[[01 - Fondations, Signal et Supports Physiques\|01]]** | **Parties 1, 2 & 3** | Modèle de communication, modes de flux, OSI/TCP-IP, Nyquist, Shannon, cuivre, fibre, sans fil |
| **[[02 - Encodage, Erreurs, Liaison et Multiplexage\|02]]** | **Parties 4, 5, 6 & 7** | NRZ/Manchester/AMI, ASK/FSK/PSK/QAM, CRC & Hamming, tramage, ARQ, FDM/WDM/TDM, commutation |
| **[[03 - Securite des Couches Basses et IA\|03]]** | **Partie 8** | Écoute passive, jamming, spoofing MAC, 802.1X, détection d'anomalies ML, maintenance prédictive |
