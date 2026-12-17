# 01 - Correction TD1 : Architecture des Ordinateurs

> **Matière :** [[ICT304]] *(Fiche intitulée ICT307 : Architecture des Ordinateurs — TD1)* | **Chapitres associés :** [[00 - Chapitre 1 - Architecture de Von Neumann|Chapitre 1]] & [[00 - Chapitre 2 - Lois Fondamentales et Performances du Cache|Chapitre 2]]

---

## 🎯 Objectif de cette fiche
Cette note rassemble la **correction complète de la Fiche de TD1** en mettant l'accent sur **les points forts et la compréhension profonde** de chaque exercice :
- *Pourquoi* la formule fonctionne (pour pouvoir la retrouver même en cas d'oubli).
- *Les pièges classiques d'examen* (conversions d'unités, comparaisons CISC/RISC, limites d'Amdahl).

---

## Exercice 1 : Architectures de Von Neumann et de Harvard

### Énoncé
Indiquer si chaque affirmation est vraie ou fausse, et corriger celles qui sont fausses :
1. Dans l'architecture de Von Neumann, les instructions et les données partagent le même espace mémoire et les mêmes BUS.
2. Dans l'architecture de Von Neumann, le processeur peut lire une instruction et lire une donnée dans le même cycle d'horloge.
3. L'architecture de Harvard sépare la mémoire d'instructions et la mémoire de données.
4. L'architecture de Harvard est généralement utilisée dans les PC et les serveurs, celle de Von Neumann dans les systèmes embarqués réactifs.
5. La complexité matérielle est élevée pour Von Neumann et faible pour Harvard.
6. La hiérarchie de mémoires caches (L1, L2, L3) et la mémoire à large bande passante (HBM) atténuent le goulot d'étranglement.

### Correction détaillée
1. **VRAI.** C'est le principe même du programme enregistré dans un espace mémoire unifié.
2. **FAUX.** *Correction :* Dans l'architecture de Von Neumann, le processeur **ne peut pas** lire une instruction et une donnée dans le même cycle d'horloge ; il doit le faire **séquentiellement** (l'un après l'autre) car elles empruntent le même bus unique. *(C'est l'architecture de Harvard qui permet cet accès simultané.)*
3. **VRAI.** Harvard possède deux mémoires physiques distinctes et deux bus séparés.
4. **FAUX.** *Correction :* C'est l'inverse — l'architecture de **Von Neumann** (avec caches) est généralement utilisée dans les **PC et les serveurs**, tandis que celle de **Harvard** est privilégiée dans les **systèmes embarqués réactifs** (microcontrôleurs, Arduino, DSP).
5. **FAUX.** *Correction :* La complexité matérielle est **faible** pour **Von Neumann** (1 mémoire, 1 bus) et **élevée** pour **Harvard** (2 mémoires, 2 bus, plus de câblage et de contrôleurs).
6. **VRAI.** Les caches rapides près du CPU et la mémoire HBM réduisent les attentes sur le bus mémoire.

> [!IMPORTANT]
> **Points forts à comprendre (Exercice 1) :**
> - **Comment le CPU distingue instruction et donnée dans Von Neumann ?** En mémoire, ce ne sont que des 0 et des 1 identiques. Le CPU fait la différence uniquement grâce au **moment du cycle** (*Fetch* = instruction, *Execute* = donnée).
> - **Cycle d'horloge = « tic » du métronome CPU.** « Dans le même cycle d'horloge » signifie donc **en parallèle / simultanément**.
> - **Cause du goulot d'étranglement (*Von Neumann Bottleneck*) :**
>   1. **Bus unique partagé** (embouteillage en série).
>   2. **Décalage de vitesse** entre un CPU ultra-rapide et une RAM lente.

---

## Exercice 2 : CPI moyen pondéré, MIPS et temps CPU

### Énoncé
Un programme de $N = 6 \times 10^8$ instructions s'exécute sur un processeur de $f = 2{,}5\text{ GHz}$ avec la répartition suivante :
1. Compléter le tableau et calculer le CPI moyen.
2. Calculer l'IPC et le MIPS.
3. Calculer le temps CPU du programme.

### Correction détaillée

#### 1) Tableau complété et $\text{CPI}_{\text{moyen}}$
On convertit chaque fréquence $F_i$ en nombre décimal ($45\% = 0{,}45$) puis on calcule $\text{CPI}_i \times F_i$ :

| Classe d'instructions | Fréquence ($F_i$) | $\text{CPI}_i$ | $\text{CPI}_i \times F_i$ |
| :--- | :---: | :---: | :---: |
| Logique / arithmétique | $45\%$ ($0{,}45$) | $1$ | **$0{,}45$** |
| Chargement / rangement | $25\%$ ($0{,}25$) | $2$ | **$0{,}50$** |
| Branchement | $20\%$ ($0{,}20$) | $3$ | **$0{,}60$** |
| Flottantes | $10\%$ ($0{,}10$) | $4$ | **$0{,}40$** |
| **Total** | **$100\%$ ($1{,}00$)** | — | **$\text{CPI}_{\text{moyen}} = 1{,}95$** |

$$\text{CPI}_{\text{moyen}} = 0{,}45 + 0{,}50 + 0{,}60 + 0{,}40 = \mathbf{1{,}95 \text{ cycles/instruction}}$$

#### 2) Calcul de l'IPC et du MIPS
- **IPC (*Instructions Per Cycle*) :**
  $$\text{IPC} = \frac{1}{\text{CPI}_{\text{moyen}}} = \frac{1}{1{,}95} \approx \mathbf{0{,}513 \text{ instructions/cycle}}$$
- **MIPS (*Millions d'Instructions Par Seconde*) :**
  *(Conversion indispensable : $f = 2{,}5\text{ GHz} = 2{,}5 \times 10^9\text{ Hz}$.)*
  $$\text{MIPS} = \frac{f}{\text{CPI}_{\text{moyen}} \times 10^6} = \frac{2{,}5 \times 10^9}{1{,}95 \times 10^6} = \frac{2500}{1{,}95} \approx \mathbf{1282{,}05 \text{ MIPS}}$$

#### 3) Calcul du temps CPU ($T_{\text{CPU}}$)
$$T_{\text{CPU}} = \frac{N \times \text{CPI}_{\text{moyen}}}{f} = \frac{6 \times 10^8 \times 1{,}95}{2{,}5 \times 10^9} = \frac{1{,}17 \times 10^9}{2{,}5 \times 10^9} = \mathbf{0{,}468 \text{ s}}$$

> [!TIP]
> **Points forts à comprendre (Exercice 2) — Retrouver les formules par les unités :**
> - **$N$ (ou $I_c$)** = nombre total d'instructions du programme.
> - **$N \times \text{CPI}$** = nombre total de **cycles** nécessaires pour tout le programme.
> - **$f$** = nombre de **cycles par seconde** (toujours en **Hz** !).
> - Donc :
>   - $\text{Temps CPU} = \frac{\text{total de cycles}}{\text{cycles/seconde}} = \frac{N \times \text{CPI}}{f}$ (donne des **secondes**).
>   - $\frac{f}{\text{CPI}} = \frac{\text{cycles/seconde}}{\text{cycles/instruction}} = \text{instructions/seconde}$. En divisant par $10^6$, on obtient directement les **MIPS** !

---

## Exercice 3 : Comparaison de deux machines (CISC et RISC)

### Énoncé
Un même programme est exécuté sur deux machines :
- **Machine A (CISC) :** $N_A = 5 \times 10^8$ instructions, $\text{CPI}_A = 3{,}2$, $f_A = 2\text{ GHz}$.
- **Machine B (RISC) :** $N_B = 9 \times 10^8$ instructions, $\text{CPI}_B = 1{,}1$, $f_B = 1{,}8\text{ GHz}$.

1. Calculer le temps CPU de chaque machine.
2. Quelle est la plus rapide, et de combien de fois ?
3. Citer deux caractéristiques du RISC qui expliquent son CPI plus faible.
4. À quelle fréquence la machine A égalerait-elle la machine B ?

### Correction détaillée

1. **Temps CPU de chaque machine :**
   $$T_A = \frac{5 \times 10^8 \times 3{,}2}{2 \times 10^9} = \frac{1{,}6 \times 10^9}{2 \times 10^9} = \mathbf{0{,}8 \text{ s}}$$
   $$T_B = \frac{9 \times 10^8 \times 1{,}1}{1{,}8 \times 10^9} = \frac{0{,}99 \times 10^9}{1{,}8 \times 10^9} = \mathbf{0{,}55 \text{ s}}$$

2. **Machine la plus rapide et facteur d'accélération :**
   - La **Machine B (RISC)** est la plus rapide car $0{,}55\text{ s} < 0{,}8\text{ s}$.
   - Elle est plus rapide de :
     $$\frac{T_A}{T_B} = \frac{0{,}8}{0{,}55} \approx \mathbf{1{,}45 \text{ fois}}$$

3. **Deux caractéristiques du RISC expliquant son CPI plus faible :**
   - **Instructions simples, câblées et de taille fixe** (ex : 32 bits), exécutées en **1 cycle** (facilite le *pipelining*).
   - **Architecture *Load/Store*** : les calculs se font uniquement sur des registres internes rapides (seules `LOAD` et `STORE` accèdent à la RAM).

4. **Fréquence $f_A'$ pour égaler la machine B ($T_A' = T_B = 0{,}55\text{ s}$) :**
   $$f_A' = \frac{N_A \times \text{CPI}_A}{T_B} = \frac{5 \times 10^8 \times 3{,}2}{0{,}55} = \frac{1{,}6 \times 10^9}{0{,}55} \approx \mathbf{2{,}91 \text{ GHz}}$$

> [!WARNING]
> **Points forts à comprendre (Exercice 3) :**
> - **La fréquence ($f$) seule ne veut rien dire !** La machine B a une fréquence plus basse ($1{,}8\text{ GHz} < 2\text{ GHz}$) et *presque deux fois plus d'instructions*, mais elle gagne quand même haut la main grâce à son **CPI très faible ($1{,}1$ vs $3{,}2$)**.
> - **Le piège du MIPS entre CISC et RISC :** On ne compare jamais deux architectures différentes avec le MIPS, seul le **Temps CPU réel ($T_{\text{CPU}}$)** fait foi.

---

## Exercice 4 : Lois d'Amdahl et de Gustafson

### Énoncé
Un programme est parallélisable à $90\%$ ($P = 0{,}9$) et s'exécute sur un processeur de $N$ cœurs.
1. Calculer l'accélération d'Amdahl pour $N = 8$ cœurs, puis pour $N = 64$ cœurs.
2. Calculer l'accélération de Gustafson pour $N = 8$ cœurs et comparer avec la loi d'Amdahl.
3. Pourquoi la loi d'Amdahl justifie-t-elle l'avènement des architectures hétérogènes ?

### Correction détaillée
*(Avec $P = 0{,}9$, la partie séquentielle non parallélisable vaut $1 - P = 0{,}1$.)*

1. **Accélération d'Amdahl :** $S_{\text{Amdahl}}(N) = \frac{1}{(1 - P) + \frac{P}{N}}$
   - Pour **$N = 8$ cœurs** :
     $$S(8) = \frac{1}{0{,}1 + \frac{0{,}9}{8}} = \frac{1}{0{,}1 + 0{,}1125} = \frac{1}{0{,}2125} \approx \mathbf{4{,}71\times}$$
   - Pour **$N = 64$ cœurs** :
     $$S(64) = \frac{1}{0{,}1 + \frac{0{,}9}{64}} = \frac{1}{0{,}1 + 0{,}0140625} = \frac{1}{0{,}1140625} \approx \mathbf{8{,}77\times}$$

2. **Accélération de Gustafson ($N = 8$) et comparaison :**
   $$S_{\text{Gustafson}}(8) = (1 - P) + N \times P = 0{,}1 + 8 \times 0{,}9 = 0{,}1 + 7{,}2 = \mathbf{7{,}3\times}$$
   - **Comparaison :** Gustafson ($7{,}3\times$) donne un gain nettement supérieur à Amdahl ($4{,}71\times$). En effet, **Amdahl** raisonne à **charge fixe** (la petite partie séquentielle finit par bloquer tous les cœurs), alors que **Gustafson** raisonne à **temps fixe** (avec $8$ cœurs, on traite un problème beaucoup plus grand dans le même temps).

3. **Justification des architectures hétérogènes (CPU + GPU/NPU) :**
   D'après Amdahl, même avec une infinité de cœurs ($N \to \infty$), l'accélération plafonne à $S_{\max} = \frac{1}{1 - P} = \frac{1}{0{,}1} = 10\times$ à cause de la partie séquentielle. Il est donc inutile de multiplier indéfiniment des cœurs identiques : on associe **quelques gros cœurs CPU très rapides** (pour expédier la **partie séquentielle $1 - P$**) avec des **accélérateurs massivement parallèles comme les GPU ou NPU** (pour traiter la **partie parallèle $P$**).

> [!IMPORTANT]
> **Points forts à comprendre (Exercice 4) :**
> - **L'analogie de la cuisine :** Éplucher 100 patates = parallélisable ($P$). Faire bouillir l'eau = séquentiel ($1 - P$) : même à 1 000 personnes, l'eau met toujours 10 minutes à bouillir.
> - **Astuce pour retenir les formules :**
>   - **Amdahl** (charge fixe) : on divise le travail parallèle par $N$, puis on inverse $\Rightarrow \frac{1}{(1-P) + P/N}$.
>   - **Gustafson** (temps fixe) : pas de fraction ! On multiplie juste $P$ par $N \Rightarrow (1-P) + N \times P$.

---

## Exercice 5 : Loi de Moore

### Énoncé
Le microprocesseur Intel 4004 ($t_0 = 1971$) comptait $N_0 = 2\,300$ transistors.
1. Que représente $(t - t_0)/2$ ? Énoncer la loi de Moore.
2. Estimer le nombre de transistors en $2001$.
3. Au bout de combien d'années le nombre de transistors est-il multiplié par $1\,024$ ?
4. Citer une limite de la loi de Moore.

### Correction détaillée
Formule : $N(t) = N_0 \times 2^{\frac{t - t_0}{2}}$

1. **Signification de $\frac{t - t_0}{2}$ et énoncé :**
   - **$\frac{t - t_0}{2}$** représente le **nombre de périodes de 2 ans** (nombre de doublements) écoulées depuis l'année de référence $t_0$.
   - **Énoncé :** Le nombre de transistors intégrés sur une puce électronique (à coût constant) **double environ tous les 2 ans**.

2. **Estimation en $2001$ :**
   - $t - t_0 = 2001 - 1971 = 30\text{ ans} \implies \frac{30}{2} = 15\text{ doublements}$.
   - $N(2001) = 2\,300 \times 2^{15} = 2\,300 \times 32\,768 = \mathbf{75\,366\,400\text{ transistors}}$ ($\approx \mathbf{75{,}4\text{ millions}}$).

3. **Temps nécessaire pour multiplier par $1\,024$ :**
   - On résout $2^{\frac{t - t_0}{2}} = 1\,024$.
   - Comme $1\,024 = 2^{10}$, on obtient $\frac{t - t_0}{2} = 10 \implies t - t_0 = \mathbf{20\text{ ans}}$.

4. **Limite de la loi de Moore :**
   - **Limites physiques et thermiques (*Power Wall*) :** en atteignant des gravures de quelques nanomètres (échelle atomique), des **fuites de courant** (effet tunnel quantique) et une **dissipation thermique excessive** empêchent de continuer à miniaturiser et accélérer indéfiniment. *(Autre limite : le coût exponentiel des usines de fabrication.)*

> [!TIP]
> **Points forts à comprendre (Exercice 5) :**
> - **Astuce formule :** « Ça **double** ($\times 2$) tous les **2 ans** ($\frac{t-t_0}{2}$) ».
> - **Puissance de 2 réflexe en informatique :** $2^{10} = 1\,024$ (permet de résoudre la question 3 de tête en 5 secondes !).
