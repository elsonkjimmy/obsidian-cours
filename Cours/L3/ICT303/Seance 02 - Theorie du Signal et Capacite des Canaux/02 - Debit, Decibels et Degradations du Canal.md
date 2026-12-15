# 02 — Débit, Décibels et Dégradations du Canal

> **Matière :** [[ICT303]] | **Séance :** [[00 - Seance 02 - Vue d'ensemble|Séance 2 — Théorie du signal]]

---

## 1️⃣ Lien bande passante–débit & transmission analogique/numérique

### Effet d'un canal passe-bas sur un train binaire
* Un canal réel coupe les hautes fréquences et **arrondit les bits**.
* Avec une bande $B = 0{,}5 \times \text{débit}$, les bits deviennent une ondulation lisse mais encore décodable ; avec $B = 4 \times \text{débit}$, les fronts se raidissent.
* **Compromis fondamental :** Réduire $B$ diminue le coût du canal, mais augmente le risque d'erreur du récepteur en présence de bruit.

**Exemple chiffré (Stallings, §3.1) — Signal carré approché par $f, 3f, 5f$ (1 bit par demi-période) :**
* **Cas I ($f = 1\text{ MHz}$) :** Spectre $1\text{ à }5\text{ MHz} \Rightarrow B = 4\text{ MHz}$, $T = 1\ \mu\text{s} \Rightarrow$ débit $= 2\text{ Mbit/s}$.
* **Cas II ($f = 2\text{ MHz}$) :** Spectre $2\text{ à }10\text{ MHz} \Rightarrow B = 8\text{ MHz}$, $T = 0{,}5\ \mu\text{s} \Rightarrow$ débit $= 4\text{ Mbit/s}$ (doubler $B$ double le débit à qualité égale).
* **Cas III ($f = 2\text{ MHz}$, harmoniques $f$ et $3f$ seulement) :** Spectre $2\text{ à }6\text{ MHz} \Rightarrow B = 4\text{ MHz}$, débit $= 4\text{ Mbit/s}$, mais forme d'onde plus dégradée (exige un meilleur $\text{SNR}$).

### Transmission analogique vs numérique
* **Transmission analogique :** Amplificateurs périodiques $\Rightarrow$ le bruit et la distorsion s'accumulent à chaque étage (inadapté aux données longue distance).
* **Transmission numérique :** Répéteurs régénérateurs $\Rightarrow$ pas d'accumulation de bruit, intégrité, TDM, chiffrement (à condition que les répéteurs soient assez rapprochés).

---

## 2️⃣ Le décibel ($\text{dB}$, $\text{dBm}$, $\text{dBW}$) et bilan de liaison

Les puissances varient du watt (émetteur) au picowatt (récepteur) : l'échelle logarithmique transforme les **multiplications en additions**.

$$G(\text{dB}) = 10 \cdot \log_{10}\!\left(\frac{P_{\text{sortie}}}{P_{\text{entrée}}}\right) \qquad P(\text{dBm}) = 10 \cdot \log_{10}\!\left(\frac{P}{1\text{ mW}}\right) \qquad P(\text{dBW}) = 10 \cdot \log_{10}\!\left(\frac{P}{1\text{ W}}\right)$$

| Unité / Repère | Signification |
| :--- | :--- |
| **$\text{dB}$** | Rapport relatif de deux puissances (sans unité) |
| **$\text{dBW}$** | Puissance absolue rapportée à $1\text{ W}$ ($0\text{ dBW} = 1\text{ W}$) |
| **$\text{dBm}$** | Puissance absolue rapportée à $1\text{ mW}$ ($0\text{ dBm} = 1\text{ mW}$ ; **$30\text{ dBm} = 0\text{ dBW}$**) |
| **Repères rapides** | $+3\text{ dB} \approx \times 2$ · $-3\text{ dB} \approx \div 2$ · $+10\text{ dB} = \times 10$ · $-20\text{ dB} = \div 100$ |
| **Tensions** | Sur une même impédance : $G(\text{dB}) = 20 \cdot \log_{10}(V_2 / V_1)$ |

> [!WARNING] Piège fréquent
> On peut additionner des **$\text{dBm} + \text{dB} = \text{dBm}$**, mais on n'additionne **jamais deux $\text{dBm}$ entre eux** (il faut convertir en linéaire en $\text{mW}$).

### Exemple : Bilan de liaison
Émetteur $100\text{ mW}$ ($+20\text{ dBm}$) $\to$ Câble ($-12\text{ dB}$) $\to$ Amplificateur ($+15\text{ dB}$) $\to$ Câble ($-18\text{ dB}$) $\to$ Récepteur :
$$P_{\text{reçue}} = 20 - 12 + 15 - 18 = +5\text{ dBm} \implies P = 10^{5/10}\text{ mW} \approx 3{,}16\text{ mW}$$

### Application sans fil : commande modem `AT+CSQ` (3GPP TS 07.07, §8.5)
Renvoie `+CSQ: <rssi>,<ber>` où `<rssi>` ($0 \le \text{rssi} \le 31$, $99 =$ inconnu) code la puissance reçue par pas de $2\text{ dB}$ :
$$P(\text{dBm}) = -113 + 2 \times \text{rssi}$$
*Exemple :* `+CSQ: 15,0` $\implies P = -113 + 30 = -83\text{ dBm} = 10^{-8{,}3}\text{ mW} \approx 5\text{ pW}$.

---

## 3️⃣ Les trois dégradations et le bruit thermique

1. **Atténuation :** Baisse de puissance avec la distance ($\text{dB/km}$ sur câble, $1/d^2$ en espace libre) et avec la fréquence (aigus plus atténués). *Remèdes :* amplificateurs, répéteurs, égaliseurs.
2. **Distorsion de délai :** La vitesse de propagation varie avec la fréquence dans un support guidé $\Rightarrow$ les harmoniques arrivent décalées et les bits « bavent » (**interférence entre symboles**). *Remèdes :* égalisation, débit adapté.
3. **Bruit :** Signal indésirable ajouté dans le canal (facteur limitant ultime de Shannon).

### Les quatre familles de bruit
| Type | Origine | Effet et parade |
| :--- | :--- | :--- |
| **Thermique (blanc)** | Agitation des électrons ; uniforme en fréquence | Inévitable (borne inférieure) ; réduire $T$ ou $B$ |
| **Intermodulation** | Non-linéarités ($f_1 + f_2$, $2f_1 - f_2\dots$) | Parasites canaux voisins ; éviter la saturation des amplis |
| **Diaphonie (*crosstalk*)** | Couplage entre paires voisines ou antennes | Torsade des paires, blindage, espacement |
| **Impulsif** | Pointes brèves et fortes (foudre, moteurs) | Destructeur pour les données $\Rightarrow$ **rafales d'erreurs** |

### Calcul du bruit thermique
$$N = k \cdot T \cdot B \quad \Longleftrightarrow \quad N(\text{dBW}) = -228{,}6 + 10\log_{10} T + 10\log_{10} B$$

* $k = 1{,}38 \times 10^{-23}\text{ J/K}$ (constante de Boltzmann) · $T$ en kelvin ($290\text{ K} \approx 17\,^\circ\text{C}$) · $B$ en $\text{Hz}$.
* **À $T = 290\text{ K}$ :** Densité spectrale de bruit $N_0 = kT \approx 4{,}0 \times 10^{-21}\text{ W/Hz} = -204\text{ dBW/Hz} = \mathbf{-174\text{ dBm/Hz}}$.
  * Pour $B = 1\text{ MHz}$ : $N = -174 + 60 = -114\text{ dBm}$.
  * Pour $B = 20\text{ MHz}$ : $N = -174 + 73 = -101\text{ dBm}$.
