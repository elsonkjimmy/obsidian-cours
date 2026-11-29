# 02 - Loi de Gustafson : Accélération à Temps Fixe

> **Chapitre :** [[00 - Chapitre 2 - Lois Fondamentales et Performances du Cache|Chapitre 2]] | **Matière :** [[ICT304]]

---

## 🚀 Pourquoi la Loi de Gustafson ? (Corriger le "Pessimisme" d'Amdahl)

En 1988, le chercheur américain **John Gustafson** constate un paradoxe : selon la loi d'Amdahl, les supercalculateurs massivement parallèles à des milliers de processeurs ne serviraient à rien à cause de la limite $\frac{1}{1-p}$. Pourtant, dans la réalité, ces supercalculateurs obtenaient des gains de vitesse spectaculaires !

### L'erreur de perspective d'Amdahl selon Gustafson :
* **Amdahl suppose que la taille du problème est fixe :** Si tu achètes 1 000 cœurs pour faire le même minuscule calcul, la partie séquentielle domine rapidement.
* **Dans la vraie vie, la charge de travail augmente avec la puissance :** Quand les ingénieurs disposent de 1 000 cœurs, ils n'exécutent pas le même petit calcul : ils simulent une météo avec une résolution 1 000 fois plus fine, ou entraînent un modèle d'IA 1 000 fois plus gros !
* Le temps total reste constant, mais le volume de calcul parallèle explose : c'est l'**accélération à temps fixe (*Weak Scaling*)**.

```mermaid
flowchart TD
    subgraph AMDAHL_VIEW["❌ Vision Amdahl (Charge Fixe)"]
        direction TB
        A1["Taille du problème : CONSTANTE"]
        A2["Plus on met de cœurs, plus le temps parallèle diminue..."]
        A3["...jusqu'à ce que la partie séquentielle bloque tout !"]
        A1 --> A2 --> A3
    end

    subgraph GUSTAFSON_VIEW["✅ Vision Gustafson (Temps Fixe)"]
        direction TB
        G1["Temps d'exécution : CONSTANT"]
        G2["Plus on a de cœurs, plus on résout un problème ÉNORME !"]
        G3["La fraction parallèle s'accroît et amortit la partie séquentielle !"]
        G1 --> G2 --> G3
    end
```

---

## 📐 La Formule de la Loi de Gustafson

$$S(N) = (1 - p) + N \times p$$

### Définition des variables :
* **$S(N)$ :** Accélération à l'échelle (*Scaled Speedup*).
* **$p$ :** Fraction du travail réalisé en parallèle sur le système.
* **$1 - p$ :** Fraction du travail réalisé de façon séquentielle.
* **$N$ :** Nombre de processeurs / cœurs utilisés.

> [!TIP]
> **Observation fondamentale :**
> Dans la loi de Gustafson, l'accélération $S(N)$ est une **fonction affine (quasi-linéaire)** par rapport à $N$ ! 
> Il n'y a **aucune asymptote horizontale** qui vient plafonner le speedup. Si $p$ est proche de 1, $S(N) \approx N$.

---

## ⚖️ Comparaison Directe : Amdahl vs Gustafson

Supposons un programme avec **$p = 90\%$** ($0{,}90$) de parallélisme et **$N = 64$ cœurs** :

```mermaid
flowchart LR
    PAR["Programme : 90% Parallèle (p = 0.90) sur N = 64 cœurs"]
    
    PAR --> RES_A["Loi d'Amdahl :<br>S(64) ≈ 7.19x<br>(Plafond absolu à 10x)"]
    PAR --> RES_G["Loi de Gustafson :<br>S(64) = 0.10 + 64 × 0.90 = 57.7x !<br>(Accélération quasi-proportionnelle)"]
```

### Tableau Récapitulatif : Deux Mondes Complémentaires

| Critère | Loi d'Amdahl | Loi de Gustafson |
| :--- | :--- | :--- |
| **Auteur & Date** | Gene Amdahl (1967) | John Gustafson (1988) |
| **Type de mise à l'échelle** | *Strong Scaling* (Échelle forte) | *Weak Scaling* (Échelle faible) |
| **Paramètre maintenu constant** | **La taille du problème** (charge de travail fixe) | **Le temps total d'exécution** (temps fixe) |
| **Objectif de l'utilisateur** | Finir un calcul donné **le plus vite possible** | Résoudre un problème **beaucoup plus grand/précis** dans le même temps imparti |
| **Comportement asymptotique** | Borné par $S_{\max} = \frac{1}{1-p}$ (saturation rapide) | Linéaire : croît indéfiniment avec $N$ ($S(N) \approx N \times p$) |
| **Vision d'ensemble** | Vue "pessimiste" mais réaliste pour les calculs de bureau | Vue "optimiste" et adaptée au calcul haute performance (**HPC**) |

---

## 📝 Exemple d'Application à l'Examen

**Énoncé :**
Une simulation météorologique s'exécute sur un supercalculateur à $N = 100$ nœuds de calcul. La part séquentielle incompressible du code représente $5\%$ ($1 - p = 0{,}05$).
1. Calculer le speedup selon la loi d'Amdahl.
2. Calculer le speedup selon la loi de Gustafson.
3. Expliquer la différence de résultat entre les deux approches.

**Correction pas-à-pas :**
1. **Loi d'Amdahl :**
   $$S(100) = \frac{1}{(1-p) + \frac{p}{N}} = \frac{1}{0{,}05 + \frac{0{,}95}{100}} = \frac{1}{0{,}05 + 0{,}0095} = \frac{1}{0{,}0595} \approx 16{,}81\times$$
2. **Loi de Gustafson :**
   $$S(100) = (1-p) + N \times p = 0{,}05 + (100 \times 0{,}95) = 0{,}05 + 95 = 95{,}05\times$$
3. **Interprétation :**
   - Amdahl suppose qu'on calcule la météo de la même petite ville : au bout d'un moment, coordonner 100 machines pour un petit calcul n'apporte plus grand-chose (gain plafonné à $20\times$).
   - Gustafson suppose qu'avec 100 machines, on calcule la météo du continent entier avec un maillage 100 fois plus précis dans le même délai de 24h : l'efficacité est alors exploitée à $95\%$.

---

## 🧠 À retenir pour l'examen
> [!IMPORTANT]
> - **Formule de Gustafson :** $S(N) = (1-p) + N \times p$
> - **Mots-clés :** Accélération à **temps fixe** (*Weak Scaling*), corrige le pessimisme d'Amdahl.
> - **Différence essentielle :** Amdahl = taille du problème fixe (asymptote $\frac{1}{1-p}$) ; Gustafson = taille du problème proportionnelle à $N$ (croissance linéaire).

---

## ❓ Questions d'Auto-Évaluation
1. **Pourquoi la loi de Gustafson ne possède-t-elle pas d'asymptote maximale ?**
   * *Réponse :* Parce qu'elle postule que la charge de calcul augmente proportionnellement au nombre de processeurs $N$. La partie parallèle s'agrandit donc continuellement pour occuper la puissance disponible.
2. **Dans quel cas précis la loi d'Amdahl est-elle plus appropriée que celle de Gustafson ?**
   * *Réponse :* Pour les applications de bureau ou embarquées où le problème a une taille strictement prédéfinie (ex: compresser un fichier de 50 Mo ou compiler un fichier C).
