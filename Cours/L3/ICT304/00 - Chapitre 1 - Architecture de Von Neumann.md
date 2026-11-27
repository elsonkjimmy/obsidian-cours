# 00 - ICT304 Chapitre 1 : Fondement et évolution des architectures informatiques — Architecture de Von Neumann

> **Matière :** [[ICT304]] | **Semestre :** S1 | **Type :** Note Chapeau / Index (MOC)

---

## 🎯 Objectifs pédagogiques du Chapitre
À l'issue de ce chapitre, tu dois être capable de :
1. **Comprendre et analyser** l'architecture fondamentale de Von Neumann, son cycle d'instruction (*Fetch-Decode-Execute*) et ses limites physiques (le *Von Neumann Bottleneck*).
2. **Distinguer rigoureusement** l'architecture de Von Neumann de celle de Harvard (avantages, inconvénients, compromis).
3. **Comparer** les jeux d'instructions CISC et RISC, et analyser les caractéristiques de l'ISA ouverte RISC-V.
4. **Maîtriser** l'évolution moderne des processeurs vers l'hétérogénéité (multi-cœurs, puces spécialisées).
5. **Calculer** les métriques de performance d'un processeur à l'aide des formules formelles : Cycles, CPI, IPC, Fréquence, Temps CPU et MIPS.

---

## 🗺️ Carte Mentale du Chapitre (Mermaid)

```mermaid
flowchart TD
    ROOT["🖥️ ICT 304 - Chapitre 1<br>Architectures des Ordinateurs"]
    
    ROOT --> P1["Partie I : Architecture de Von Neumann"]
    P1 --> P1_1["Principe : Programme enregistré & Bottleneck"]
    P1 --> P1_2["Structure : CPU (UAL + UC) + Mémoire + Bus"]
    P1 --> P1_3["Cycle : FETCH ➔ DECODE ➔ EXECUTE"]
    
    ROOT --> P2["Partie II : Von Neumann vs Harvard"]
    P2 --> P2_1["Von Neumann : Bus & Mémoire unifiés"]
    P2 --> P2_2["Harvard : Bus & Mémoires séparés (Code / Données)"]
    P2 --> P2_3["Compromis moderne : Harvard modifiée (Caches L1i / L1d)"]
    
    ROOT --> P3["Partie III : CISC vs RISC & RISC-V"]
    P3 --> P3_1["CISC : Instructions complexes, taille variable, microcode"]
    P3 --> P3_2["RISC : Instructions simples (1 cycle), Load/Store, 32 bits"]
    P3 --> P3_3["RISC-V : ISA ouverte, modulaire (Base + Extensions)"]
    P3 --> P3_4["Hétérogénéité : CPU big.LITTLE + GPU + NPU"]
    
    ROOT --> P4["Partie IV : Performances & Formules"]
    P4 --> P4_1["Temps CPU = N × CPI × T = (N × CPI) / f"]
    P4 --> P4_2["CPI = Cycles / N et IPC = 1 / CPI"]
    P4 --> P4_3["MIPS = f / (CPI × 10⁶)"]
```

---

## 📚 Navigation dans les fiches de cours

| Fiche | Titre & Thème | Points Clés abordés |
| :--- | :--- | :--- |
| **[[01 - I. Architecture Von Neumann\|01]]** | **I. Architecture Von Neumann** | Synthèse de la partie I & Accès aux sous-fiches |
| ↳ **[[01a - Principe et Fondements\|01a]]** | *Principe & Fondements* | Programme enregistré, mémoire unique, Bottleneck de Von Neumann |
| ↳ **[[01b - Structure Generale - CPU Memoire Bus\|01b]]** | *Structure Générale* | UAL, UC, Registres (PC, IR, MAR, MBR), Bus d'adresses, données, contrôle |
| ↳ **[[01c - Cycle d'instruction FETCH-DECODE-EXECUTE\|01c]]** | *Cycle d'Instruction* | Déroulement pas-à-pas, micro-opérations RTL, interruptions |
| **[[02 - II. Von Neumann vs Harvard\|02]]** | **II. Von Neumann vs Harvard** | Comparatif technique, mémoires séparées, Harvard modifiée |
| **[[03 - III. CISC vs RISC et RISC-V\|03]]** | **III. CISC vs RISC & RISC-V** | Différences philosophiques, RISC-V modulaire, hétérogénéité des SoC |
| **[[04 - IV. Performance Processeur - CPI MIPS Formules\|04]]** | **IV. Performances Processeur** | Formules mathématiques, calculs de CPI, IPC, MIPS, exercices corrigés |

---

## ⚡ Formulaire Express de Révision

> [!IMPORTANT]
> **Les 4 formules maîtresses à connaître par cœur pour l'examen :**
> 1. **Période d'horloge :** $T = \frac{1}{f}$ *(avec $T$ en secondes et $f$ en Hertz)*
> 2. **Cycles Per Instruction :** $\text{CPI} = \frac{\text{Nombre total de cycles}}{\text{Nombre total d'instructions } (I_c)}$
> 3. **Temps d'exécution CPU :** $T_{\text{CPU}} = I_c \times \text{CPI} \times T = \frac{I_c \times \text{CPI}}{f}$
> 4. **MIPS :** $\text{MIPS} = \frac{I_c}{T_{\text{CPU}} \times 10^6} = \frac{f}{\text{CPI} \times 10^6}$
