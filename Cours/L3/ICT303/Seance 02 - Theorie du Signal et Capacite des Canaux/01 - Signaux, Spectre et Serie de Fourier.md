# 01 — Signaux, Spectre et Série de Fourier

> **Matière :** [[ICT303]] | **Séance :** [[00 - Seance 02 - Vue d'ensemble|Séance 2 — Théorie du signal]]

---

## 1️⃣ Données et signaux : analogique vs numérique

| Concept | Analogique | Numérique |
| :--- | :--- | :--- |
| **Donnée** | Valeurs continues sur un intervalle (voix, température, image réelle) | Valeurs discrètes (texte, entiers, fichiers) |
| **Signal** | Grandeur physique variant continûment dans le temps (tension sinusoïdale, porteuse radio) | Suite d'impulsions prenant un nombre fini de niveaux (ex. $+V$ et $-V$) |
| **Régénération** | **Amplificateur** : renforce le signal... **et le bruit** qu'il contient | **Répéteur** : décide quel bit a été émis puis le réémet propre (pas d'accumulation de bruit) |

> [!IMPORTANT] Les 4 combinaisons existent (Stallings, §3.2)
> On peut transporter des **données numériques sur un signal analogique** (Wi-Fi, modem) comme des **données analogiques sur un signal numérique** (voix numérisée MIC/PCM).

---

## 2️⃣ Paramètres d'une sinusoïde et longueur d'onde

Une onde sinusoïdale pure s'écrit :
$$s(t) = A \cdot \sin(2\pi f t + \varphi)$$

* **Amplitude $A$ :** Valeur crête ($\text{V}$, $\text{A}$ ou $\text{W}$ selon la grandeur).
* **Fréquence $f = \frac{1}{T}$ :** Nombre de cycles par seconde ($\text{Hz}$), où $T$ est la période ($\text{s}$).
* **Phase $\varphi$ :** Position du signal dans son cycle à $t = 0$ ($\text{rad}$ ou degrés) ; $\varphi = \frac{\pi}{2}$ équivaut à un décalage d'un quart de période.

### Longueur d'onde et vitesse de propagation
$$\lambda = v \cdot T = \frac{v}{f}$$

* $\lambda$ : longueur d'onde ($\text{m}$), distance parcourue pendant une période $T$.
* $v$ : vitesse de propagation ($\text{m/s}$) ; dans le vide $c \approx 3 \times 10^8\text{ m/s}$ (dans le cuivre $\approx 2 \times 10^8\text{ m/s}$).

**Exemples chiffrés :**
* **Wi-Fi à $2{,}4\text{ GHz}$ :** $\lambda = \frac{3 \times 10^8}{2{,}4 \times 10^9} = 0{,}125\text{ m} = 12{,}5\text{ cm}$ (antenne quart d'onde $\approx 3\text{ cm}$).
* **Radio FM à $100\text{ MHz}$ :** $\lambda = 3\text{ m}$.
* **Fibre optique à $1\,550\text{ nm}$ :** $f = \frac{c}{\lambda} \approx 1{,}94 \times 10^{14}\text{ Hz} \approx 194\text{ THz}$.

---

## 3️⃣ Domaine temporel, domaine fréquentiel et Série de Fourier

* **Domaine temporel :** Évolution de l'amplitude $s(t)$ en fonction du temps $t$.
* **Domaine fréquentiel (Spectre) :** Ensemble des composantes sinusoïdales (fréquences et amplitudes) présentes dans le signal.
  * *Exemple :* $s(t) = \sin(2\pi \cdot 3t) + 0{,}5\sin(2\pi \cdot 9t)$ possède deux raies à $3\text{ Hz}$ et $9\text{ Hz}$ $\Rightarrow$ largeur de bande absolue $= 9 - 3 = 6\text{ Hz}$.

### Synthèse d'un signal carré par la série de Fourier
Un signal carré idéal de fréquence $f$ est la somme infinie des harmoniques **impaires** d'amplitudes $\frac{4}{k\pi}$ ($k = 1, 3, 5, \dots$) :
$$s(t) = \frac{4}{\pi} \sum_{k=1,3,5,\dots}^{\infty} \frac{1}{k} \sin(2\pi k f t)$$
Plus on conserve d'harmoniques, plus les fronts montants/descendants sont raides — et plus la **bande passante nécessaire** est grande.

---

## 4️⃣ Spectre, bande passante et composante continue (DC)

* **Spectre :** Ensemble des fréquences contenues dans un signal.
* **Largeur de bande absolue :** Largeur totale du spectre ($F_{\max} - F_{\min}$) ; infinie pour un signal carré idéal.
* **Largeur de bande effective (à $-3\text{ dB}$) :** Bande étroite qui contient l'essentiel de l'énergie du signal. C'est celle qui compte en pratique.
* **Composante continue (DC) :** Composante à $0\text{ Hz}$, égale à la valeur moyenne du signal. Un signal à moyenne non nulle exige un support laissant passer le continu (impossible à travers un transformateur ou un condensateur).
* **Bande passante d'un canal :** Gamme de fréquences transmise avec une atténuation acceptable (ex. canal téléphonique analogique : $300$ à $3\,400\text{ Hz}$, soit $B = 3\,100\text{ Hz}$).

> [!WARNING] Règle du cours : deux sens du mot « bande passante »
> * En **physique et télécoms**, la bande passante se mesure en **hertz ($\text{Hz}$)**.
> * Dans le langage informatique courant, on dit « bande passante » pour un **débit en $\text{bit/s}$**.
> * **Règle stricte :** $\text{Hz}$ pour la bande passante, $\text{bit/s}$ pour le débit. Les deux sont liés par Nyquist et Shannon, mais ne sont **jamais identiques**.
