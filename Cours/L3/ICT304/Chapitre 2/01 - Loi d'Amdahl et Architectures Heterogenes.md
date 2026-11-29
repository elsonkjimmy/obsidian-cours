# 01 - Loi d'Amdahl et Architectures Hétérogènes

> **Chapitre :** [[00 - Chapitre 2 - Lois Fondamentales et Performances du Cache|Chapitre 2]] | **Matière :** [[ICT304]]

---

## 💡 Qu'est-ce que la Loi d'Amdahl ?
Énoncée par **Gene Amdahl** en 1967, cette loi fondamentale de l'informatique permet de **quantifier le gain de vitesse maximal (*Speedup*)** qu'il est possible d'obtenir lorsqu'on n'accélère qu'une fraction d'un programme informatique.

> [!NOTE]
> **Hypothèse clé d'Amdahl : L'accélération à charge fixe (*Strong Scaling*)**
> La taille globale du problème à résoudre reste **strictement constante**, quel que soit le nombre de processeurs qu'on lui alloue.

```mermaid
flowchart LR
    subgraph P_TOTAL["Programme Global (100% du temps d'exécution)"]
        direction LR
        SEQ["❌ Fraction Séquentielle (1 - p)<br>Strictement impossible à paralléliser<br>(Ex: Initialisation, I/O, synchronisations)"]
        PAR["✅ Fraction Parallélisable (p)<br>Peut être découpée sur N cœurs<br>(Ex: Boucles for indépendantes, matrices)"]
        SEQ --- PAR
    end
```

---

## 📐 La Formule Mathématique de la Loi d'Amdahl

$$S(N) = \frac{1}{(1 - p) + \frac{p}{N}}$$

### Définition des variables :
* **$S(N)$ :** Facteur d'accélération globale (*Speedup*). Il mesure combien de fois le programme tourne plus vite ($S(N) = \frac{T_{\text{initial}}}{T_{\text{nouveau}}}$).
* **$p$ :** Fraction du programme qui est **parallélisable** ($0 \le p \le 1$).
* **$1 - p$ :** Fraction du programme qui est **strictement séquentielle** (non parallélisable).
* **$N$ :** Facteur d'amélioration ou d'accélération (dans le cas du calcul parallèle, $N$ représente le **nombre de cœurs processeurs** alloués).

---

## ⚠️ La Limite Théorique Infranchissable (Quand $N \to +\infty$)

Que se passe-t-il si l'on achète un supercalculateur avec une infinité de cœurs ($N \to +\infty$) ?

$$\lim_{N \to +\infty} S(N) = \frac{1}{(1 - p) + 0} = \frac{1}{1 - p}$$

> [!WARNING]
> **Le mur d'Amdahl :**
> L'accélération globale d'un système est **strictement plafonnée par sa partie séquentielle**. Même avec des millions de cœurs, la partie non parallélisable continuera de bloquer la vitesse d'exécution !

```mermaid
flowchart TD
    A["Problème : 10% du code est séquentiel (1 - p = 0.10)"] --> B["On utilise N = 10 cœurs ➔ Accélération = 5.26x"]
    B --> C["On utilise N = 1 000 cœurs ➔ Accélération = 9.91x"]
    C --> D["On utilise N = ∞ cœurs ➔ Accélération MAXIMALE = 10x !"]
    style D fill:#f43f5e,stroke:#fff,stroke-width:2px,color:#fff
```

### Exemple chiffré d'application :
Supposons un algorithme d'IA où **$90\%$ du travail est parallélisable** ($p = 0{,}90$), et donc **$10\%$ est séquentiel** ($1 - p = 0{,}10$).
* **Sur 4 cœurs ($N = 4$) :**
  $$S(4) = \frac{1}{0{,}10 + \frac{0{,}90}{4}} = \frac{1}{0{,}10 + 0{,}225} = \frac{1}{0{,}325} \approx 3{,}08\times$$
* **Sur 16 cœurs ($N = 16$) :**
  $$S(16) = \frac{1}{0{,}10 + \frac{0{,}90}{16}} = \frac{1}{0{,}10 + 0{,}05625} \approx 6{,}4\times$$
* **Sur une infinité de cœurs ($N \to \infty$) :**
  $$S_{\max} = \frac{1}{1 - 0{,}90} = \frac{1}{0{,}10} = 10\times$$
*Même avec $100\,000$ cœurs, le programme ne pourra jamais dépasser un gain de $10\times$ !*

---

## 🏛️ Pourquoi la Loi d'Amdahl Justifie les Architectures Hétérogènes ?

Puisque la partie séquentielle ($1 - p$) devient le facteur limitant, **ajouter aveuglément des cœurs identiques n'a plus de sens économique ni énergétique**. 

C'est cette réalité mathématique qui a donné naissance aux **architectures hétérogènes modernes (CPU + GPU / NPU)** :

```mermaid
flowchart TD
    subgraph PROGRAMME["Traitement d'une Application Moderne"]
        SEQ_PART["Fraction Séquentielle (1 - p)<br>Logique conditionnelle, OS, orchestration"]
        PAR_PART["Fraction Parallèle (p)<br>Calculs matriciels, pixels, tensors de neurones"]
    end

    SEQ_PART ==> CPU["🖥️ CPU Moderne<br>• Quelques gros cœurs très rapides (GigaHertz élevés)<br>• Pipeline profond, prédiction de branchement avancée<br>➔ Réduit au minimum le temps de la partie séquentielle !"]
    
    PAR_PART ==> GPU["🎮 GPU / NPU Accélérateur<br>• Milliers de petits cœurs optimisés pour le parallélisme massif<br>• Absorbe la fraction p à très grande vitesse et moindre consommation"]
```

### Les applications concrètes :
1. **CPU + GPU :** Le CPU gère la physique et la logique séquentielle du jeu, le GPU calcule en parallèle les millions de polygones et pixels.
2. **CPU + NPU (Neural Processing Unit) :** Pour les calculs de Deep Learning, le CPU prépare les données et le NPU multiplie les matrices de poids en parallèle.
3. **Cœurs hybrides big.LITTLE (ARM, Apple M1/M2/M3, Intel) :** Des cœurs rapides (P-Cores) pour accélérer le séquentiel et des cœurs économes (E-Cores) pour absorber le flux en tâche de fond.

---

## 🧠 À retenir pour l'examen
> [!IMPORTANT]
> 1. **La formule maîtresse :** $S(N) = \frac{1}{(1-p) + \frac{p}{N}}$
> 2. **L'asymptote maximale :** $S_{\max} = \frac{1}{1-p}$ quand $N \to \infty$.
> 3. **L'hypothèse :** La loi d'Amdahl s'applique à **charge de travail fixe** (*Strong Scaling*).
> 4. **L'impact architectural :** Elle démontre qu'on ne peut pas tout résoudre avec du parallélisme pur, justifiant l'alliance d'un CPU rapide pour le séquentiel et d'un GPU/NPU pour le parallèle.

---

## ❓ Questions d'Auto-Évaluation (Flashcards)
1. **Un programmeur affirme : "En achetant un processeur à 64 cœurs, mon application tournera 64 fois plus vite." Pourquoi a-t-il tort selon la loi d'Amdahl ?**
   * *Réponse :* Parce qu'il existe toujours une fraction séquentielle incompressible ($1-p > 0$) nécessaire au démarrage, à l'I/O et à la synchronisation. L'accélération réelle sera toujours strictement inférieure à 64.
2. **Si la partie séquentielle d'un programme représente 25%, quelle est l'accélération maximale théorique possible ?**
   * *Réponse :* $1 - p = 0{,}25$. Donc $S_{\max} = \frac{1}{0{,}25} = 4\times$. On ne pourra jamais aller plus de 4 fois plus vite, même avec 10 000 cœurs.
