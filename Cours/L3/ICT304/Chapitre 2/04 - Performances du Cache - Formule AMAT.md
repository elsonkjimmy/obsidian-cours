# 04 - Performances du Cache : Métrique AMAT

> **Chapitre :** [[00 - Chapitre 2 - Lois Fondamentales et Performances du Cache|Chapitre 2]] | **Matière :** [[ICT304]]

---

## ⚡ Pourquoi la Mémoire Cache ?
Comme vu dans le Chapitre 1 avec le [[01a - Principe et Fondements#Le "Von Neumann Bottleneck"|Von Neumann Bottleneck]], le processeur (CPU) est des centaines de fois plus rapide que la mémoire principale (RAM DDR). Sans intermédiaire, le CPU passerait son temps à attendre les données.

> [!NOTE]
> **Définition du cours :**
> La **mémoire cache** est une mémoire ultra-rapide en technologie **SRAM** (statique), intégrée directement sur la puce du processeur entre les registres et la RAM, conçue pour combler l'écart de vitesse et réduire le goulot d'étranglement de Von Neumann.

```mermaid
flowchart LR
    CPU["🖥️ CPU (ALU)<br>Temps d'accès < 1 ns"] <===> L1["⚡ Cache L1 (SRAM)<br>1 à 4 cycles (~1 ns)"]
    L1 <===> L2["⚡ Cache L2 (SRAM)<br>10 à 20 cycles (~4 ns)"]
    L2 <===> L3["⚡ Cache L3 (Partagé)<br>40 à 60 cycles (~15 ns)"]
    L3 <===> RAM["💾 Mémoire RAM (DRAM)<br>100 à 300 cycles (~60-100 ns)"]
    
    style CPU fill:#3b82f6,stroke:#fff,color:#fff
    style L1 fill:#10b981,stroke:#fff,color:#fff
    style RAM fill:#f59e0b,stroke:#fff,color:#fff
```

### Les Deux Principes de Localité qui font fonctionner le Cache :
1. **Localité Temporelle :** Si une donnée est utilisée à l'instant $T$, elle a une très forte probabilité d'être réutilisée dans un avenir proche (ex: les variables dans une boucle `while`).
2. **Localité Spatiale :** Si une adresse mémoire $A$ est consultée, les adresses voisines $A+1, A+2$ ont une forte probabilité d'être consultées juste après (ex: parcours séquentiel d'un tableau d'éléments). C'est pourquoi le cache rapatrie toujours des **blocs entiers** (*Lignes de cache*, généralement 64 octets).

---

## 📐 La Formule de l'AMAT (Average Memory Access Time)

La performance globale d'un sous-système mémoire s'évalue par le **Temps Moyen d'Accès Mémoire** (**AMAT**) :

$$\text{AMAT} = t_{\text{succès}} + (\text{Taux d'échec} \times \text{Pénalité})$$
$$\text{AMAT} = t_{\text{hit}} + (\text{MR} \times \text{MP})$$

```mermaid
flowchart TD
    ACC["Requête d'accès mémoire par le CPU"] --> CHK{"La donnée est-elle<br>dans le Cache ?"}
    
    CHK -- "OUI (Succès / Hit)<br>Probabilité = Hit Rate" --> HIT["⚡ Succès immédiat !<br>Temps = t_hit (Très rapide)"]
    
    CHK -- "NON (Échec / Miss)<br>Probabilité = MR = 1 - Hit Rate" --> MISS["⏳ Échec (Miss) !<br>On doit payer : t_hit + Pénalité MP<br>(Aller chercher en RAM)"]

    HIT --> FIN["Donnée fournie au CPU"]
    MISS --> FIN
```

### Définition détaillée des paramètres :

| Paramètre | Nom Français / Anglais | Définition & Rôle physique |
| :--- | :--- | :--- |
| **$t_{\text{hit}}$** | *Temps de succès (Hit Time)* | Temps nécessaire pour interroger le cache et transférer la donnée au CPU lorsqu'elle s'y trouve (généralement 1 à 2 cycles d'horloge). |
| **$\text{HR}$** | *Taux de succès (Hit Rate)* | Proportion des accès mémoires satisfaits avec succès par le cache ($0 \le \text{HR} \le 1$). Idéalement $\ge 95\%$. |
| **$\text{MR}$** | *Taux d'échec (Miss Rate)* | Proportion des accès où la donnée est absente du cache :<br>$$\text{MR} = 1 - \text{Hit Rate}$$ |
| **$\text{MP}$** | *Pénalité d'échec (Miss Penalty)* | Temps supplémentaire perdu pour aller chercher le bloc manquant dans le niveau mémoire inférieur plus lent (Cache L2 ou RAM) et l'installer dans le cache. |

---

## 🚀 Extension : AMAT pour Cache Multi-Niveaux (L1 + L2 + RAM)

Dans les processeurs modernes équipés d'un cache L1 et d'un cache L2 :

$$\text{AMAT} = t_{\text{hit\_L1}} + \text{MR}_{\text{L1}} \times \text{MP}_{\text{L1}}$$

Or, la pénalité du L1 ($\text{MP}_{\text{L1}}$) correspond au temps pour interroger le L2 :
$$\text{MP}_{\text{L1}} = \text{AMAT}_{\text{L2}} = t_{\text{hit\_L2}} + (\text{MR}_{\text{L2}} \times \text{MP}_{\text{RAM}})$$

Ce qui donne la formule complète à deux niveaux :
$$\text{AMAT} = t_{\text{hit\_L1}} + \text{MR}_{\text{L1}} \times \Big( t_{\text{hit\_L2}} + \text{MR}_{\text{L2}} \times \text{MP}_{\text{RAM}} \Big)$$

---

## 📝 2 Exercices Types d'Examen Corrigés Pas-à-Pas

### Exercice 1 : Calcul direct d'AMAT à un niveau
**Énoncé :**
Un processeur dispose d'un cache de premier niveau (L1) avec :
- Un temps d'accès au cache $t_{\text{hit}} = 1{,}5 \text{ ns}$.
- Un taux de succès $\text{Hit Rate} = 94\%$.
- Une mémoire principale (RAM) qui met $50 \text{ ns}$ à répondre en cas de défaut de cache ($\text{MP} = 50 \text{ ns}$).

1. Calculer le taux d'échec ($\text{MR}$).
2. Calculer l'$\text{AMAT}$ de ce système.
3. Si un algorithme optimise son code pour faire passer le Hit Rate à $98\%$, quel est le nouvel AMAT ? Quel est le gain de performance ?

**Correction détaillée :**
1. **Taux d'échec :**
   $$\text{MR} = 1 - \text{Hit Rate} = 1 - 0{,}94 = 0{,}06 \quad (6\%)$$
2. **Calcul de l'AMAT initial :**
   $$\text{AMAT} = t_{\text{hit}} + (\text{MR} \times \text{MP})$$
   $$\text{AMAT} = 1{,}5 \text{ ns} + (0{,}06 \times 50 \text{ ns}) = 1{,}5 + 3{,}0 = 4{,}5 \text{ ns}$$
3. **Avec le Hit Rate optimisé à $98\%$ ($\text{MR} = 0{,}02$) :**
   $$\text{AMAT}_{\text{optimisé}} = 1{,}5 + (0{,}02 \times 50) = 1{,}5 + 1{,}0 = 2{,}5 \text{ ns}$$
   **Gain de performance :**
   $$\text{Speedup} = \frac{4{,}5 \text{ ns}}{2{,}5 \text{ ns}} = 1{,}8\times$$
   *Améliorer le taux de succès de seulement 4% a rendu les accès mémoire 1,8 fois plus rapides !*

---

### Exercice 2 : AMAT exprimé en cycles d'horloge
**Énoncé :**
Un CPU tourne avec un cycle d'horloge de $1 \text{ ns}$ (fréquence $f = 1 \text{ GHz}$).
- Accès L1 : $t_{\text{hit}} = 1 \text{ cycle}$.
- Taux d'échec L1 : $\text{MR}_{\text{L1}} = 5\% = 0{,}05$.
- Accès L2 : $t_{\text{hit\_L2}} = 8 \text{ cycles}$.
- Taux d'échec L2 : $\text{MR}_{\text{L2}} = 10\% = 0{,}10$.
- Accès RAM : $\text{MP}_{\text{RAM}} = 100 \text{ cycles}$.

Calculer l'AMAT total en nombre de cycles d'horloge.

**Correction pas-à-pas :**
1. **Calcul de la pénalité vue par L1 ($\text{AMAT}_{\text{L2}}$) :**
   $$\text{AMAT}_{\text{L2}} = t_{\text{hit\_L2}} + (\text{MR}_{\text{L2}} \times \text{MP}_{\text{RAM}}) = 8 + (0{,}10 \times 100) = 8 + 10 = 18 \text{ cycles}$$
2. **Calcul de l'AMAT global :**
   $$\text{AMAT} = t_{\text{hit\_L1}} + (\text{MR}_{\text{L1}} \times \text{AMAT}_{\text{L2}}) = 1 + (0{,}05 \times 18) = 1 + 0{,}9 = 1{,}9 \text{ cycles}$$

---

## 🧠 À retenir pour l'examen
> [!IMPORTANT]
> 1. **La formule clé :** $\text{AMAT} = t_{\text{hit}} + (\text{MR} \times \text{MP})$
> 2. **Relation complémentaire :** $\text{MR} = 1 - \text{Hit Rate}$ (ne jamais confondre les deux !).
> 3. **Unité :** L'AMAT s'exprime soit en unités de temps ($\text{ns}$), soit en cycles d'horloge. Veiller à ce que tous les termes aient la même unité !
> 4. **Pourquoi le cache fonctionne :** Grâce aux principes de **localité temporelle** et **localité spatiale**.

---

## ❓ Questions d'Auto-Évaluation
1. **Pourquoi la formule de l'AMAT additionne-t-elle toujours $t_{\text{hit}}$ même en cas de défaut de cache ?**
   * *Réponse :* Parce que le contrôleur mémoire doit d'abord interroger le cache pour vérifier si la donnée y est présente ($t_{\text{hit}}$) avant de constater l'échec et de déclencher la requête vers la RAM.
2. **Quelle est la différence fondamentale de technologie entre la mémoire Cache et la mémoire RAM ?**
   * *Réponse :* Le cache utilise de la **SRAM** (statique, basée sur des bascules à 6 transistors, ultra-rapide mais volumineuse et chère), tandis que la RAM utilise de la **DRAM** (dynamique, basée sur 1 transistor + 1 condensateur, plus dense et moins chère mais lente et nécessitant des rafraîchissements réguliers).
