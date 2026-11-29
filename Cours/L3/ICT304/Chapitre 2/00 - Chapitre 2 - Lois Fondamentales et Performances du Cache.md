# 00 - ICT304 Chapitre 2 : Quelques Lois Fondamentales et Performances du Cache

> **Matière :** [[ICT304]] | **Semestre :** S1 | **Type :** Note Chapeau / Index (MOC)

---

## 🎯 Objectifs Pédagogiques Opérationnels (O.P.O.)
D'après la fiche de cours, à l'issue de ce chapitre, tu dois être capable de :
1. **Connaître et appliquer** la **loi d'Amdahl** (accélération à charge fixe) et la **loi de Gustafson** (accélération à temps fixe).
2. **Comprendre comment la loi d'Amdahl justifie** l'avènement des architectures hétérogènes (CPU + GPU/NPU).
3. **Énoncer et calculer** l'évolution technologique avec la **loi de Moore** ($N(t) = N_0 \times 2^{\frac{t-t_0}{2}}$).
4. **Calculer la performance d'un système de mémoire cache** à l'aide de la métrique **AMAT** (*Average Memory Access Time*) : temps de succès, taux d'échec (*Miss Rate*) et pénalité d'échec (*Miss Penalty*).

---

## 🗺️ Carte Mentale du Chapitre 2 (Mermaid)

```mermaid
flowchart TD
    ROOT["⚡ ICT 304 - Chapitre 2<br>Lois Fondamentales & Performances du Cache"]

    ROOT --> LOIS["1. Lois de Parallélisme & Évolution"]
    LOIS --> AMD["Loi d'AMDAHL<br>(Charge Fixe / Strong Scaling)"]
    AMD --> AMD_F["S(N) = 1 / [ (1 - p) + (p / N) ]"]
    AMD --> HET["Justification des architectures hétérogènes<br>CPU (Séquentiel) + GPU/NPU (Parallèle)"]

    LOIS --> GUS["Loi de GUSTAFSON<br>(Temps Fixe / Weak Scaling)"]
    GUS --> GUS_F["S(N) = (1 - p) + N × p<br>(Corrige le pessimisme d'Amdahl)"]

    LOIS --> MOORE["Loi de MOORE<br>(Évolution des Transistors)"]
    MOORE --> MOORE_F["N(t) = N₀ × 2^((t - t₀)/2)<br>Doublement tous les 2 ans"]

    ROOT --> CACHE["2. Performances de la Mémoire Cache"]
    CACHE --> AMAT["Métrique AMAT<br>(Average Memory Access Time)"]
    AMAT --> AMAT_F["AMAT = t_hit + (MR × MP)"]
    AMAT --> PARAMS["Paramètres Clés :<br>• t_hit : Temps d'accès si succès<br>• MR = 1 - Hit Rate : Taux d'échec<br>• MP : Pénalité d'échec (RAM/L2)"]
```

---

## 📚 Navigation dans les fiches du Chapitre 2

| Fiche | Thème & Contenu | Ce qu'on y apprend |
| :--- | :--- | :--- |
| **[[01 - Loi d'Amdahl et Architectures Heterogenes\|01]]** | **Loi d'Amdahl & Hétérogénéité** | Accélération à charge fixe, limite quand $N \to \infty$, pourquoi le CPU collabore avec GPU/NPU. |
| **[[02 - Loi de Gustafson - Acceleration a Temps Fixe\|02]]** | **Loi de Gustafson** | Accélération à temps fixe, mise à l'échelle massive, comparaison critique Amdahl vs Gustafson. |
| **[[03 - Loi de Moore et Limites Physiques\|03]]** | **Loi de Moore** | Formule de croissance $N(t)$, doublement tous les 2 ans, et les limites physiques actuelles (*Power Wall*). |
| **[[04 - Performances du Cache - Formule AMAT\|04]]** | **Performances du Cache (AMAT)** | Formule de l'AMAT, hiérarchie mémoire L1/L2/RAM, exercices types d'examen résolus pas-à-pas. |

---

## ⚡ Formulaire Express de Révision (À savoir par cœur !)

> [!IMPORTANT]
> ### 1. Loi d'Amdahl (Accélération à charge de calcul fixe)
> $$S(N) = \frac{1}{(1-p) + \frac{p}{N}}$$
> *Quand le nombre de cœurs $N \to +\infty$, l'accélération maximale théorique est bornée par :*
> $$S_{\max} = \frac{1}{1-p}$$
>
> ### 2. Loi de Gustafson (Accélération à temps de calcul fixe)
> $$S(N) = (1-p) + N \times p$$
>
> ### 3. Loi de Moore (Densité des transistors)
> $$N(t) = N_0 \times 2^{\frac{t - t_0}{2}}$$
> *(où $t - t_0$ est le nombre d'années écoulées depuis l'année de référence $t_0$)*
>
> ### 4. Performance du Cache (AMAT)
> $$\text{AMAT} = t_{\text{hit}} + (\text{MR} \times \text{MP})$$
> *avec :*
> - $t_{\text{hit}}$ : Temps de succès (*Hit Time*)
> - $\text{MR} = 1 - \text{Hit Rate}$ : Taux d'échec (*Miss Rate*)
> - $\text{MP}$ : Pénalité d'échec (*Miss Penalty*)
