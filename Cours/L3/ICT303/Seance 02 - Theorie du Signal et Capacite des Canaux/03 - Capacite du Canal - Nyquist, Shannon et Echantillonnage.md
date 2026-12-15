# 03 — Capacité du Canal : Nyquist, Shannon et Échantillonnage

> **Matière :** [[ICT303]] | **Séance :** [[00 - Seance 02 - Vue d'ensemble|Séance 2 — Théorie du signal]]

---

## 1️⃣ Quatre grandeurs liées
La capacité d'un canal est le débit maximal transmissible dans des conditions données (Stallings, §3.4), reliant :
1. **Débit $R$** ($\text{bit/s}$)
2. **Bande passante $B$** ($\text{Hz}$)
3. **Bruit $N$** (comparé au signal $S$ via le $\text{SNR}$)
4. **Taux d'erreur ($\text{BER}$)** (augmente si on pousse $R$ à $B$ et $N$ fixés)

---

## 2️⃣ Théorème de Nyquist (canal sans bruit)

$$C = 2 \cdot B \cdot \log_2(M)$$

* $C$ : capacité en $\text{bit/s}$ · $B$ : largeur de bande ($\text{Hz}$) · $M$ : nombre de niveaux (états) distincts du signal.
* **$2B$ :** Rapidité de modulation maximale sans interférence entre symboles (**bauds**, symboles/s).
* **Distinction essentielle :** `rapidité de modulation (baud)` $\neq$ `débit (bit/s)` (ils ne coïncident que si $M = 2$).

**Exemple (canal téléphonique $B = 3\,100\text{ Hz}$) :**
* $M = 2 \implies C = 2 \times 3\,100 \times 1 = 6\,200\text{ bit/s}$.
* $M = 8 \implies C = 2 \times 3\,100 \times 3 = 18\,600\text{ bit/s}$.
* Pour $56\text{ kbit/s}$ : $\log_2 M = 56\,000 / 6\,200 \approx 9{,}03 \implies M \ge 523$ (soit $1\,024$ niveaux en puissance de 2). En pratique, le bruit empêche de distinguer autant de niveaux : il faut Shannon pour trancher.

---

## 3️⃣ Théorème de Shannon-Hartley (canal bruité)

$$C = B \cdot \log_2(1 + \text{SNR}) \qquad \text{avec } \text{SNR}_{\text{linéaire}} = 10^{\text{SNR(dB)}/10}$$

* **Plafond infranchissable :** Pour tout débit $< C$, il existe un codage (ex. codes LDPC, polaires) rendant la probabilité d'erreur arbitrairement faible ; au-delà de $C$, c'est impossible (hypothèse : bruit blanc gaussien).
* **Efficacité spectrale maximale :** $C / B = \log_2(1 + \text{SNR})$ en $\text{bit/s/Hz}$.
* **Croissance :** $C$ croît **linéairement** avec $B$, mais seulement **logarithmiquement** avec le $\text{SNR}$ (pour $B = 1\text{ MHz}$, $+10\text{ dB}$ de $\text{SNR}$ ajoute environ $+3{,}3\text{ Mbit/s}$).

> [!WARNING] Piège classique
> Toujours convertir le $\text{SNR}$ de $\text{dB}$ en **rapport linéaire** avant d'appliquer Shannon : $30\text{ dB} \to 1\,000$ (et non $30$).

### Combiner Shannon et Nyquist (Stallings, §3.4)
Canal $3\text{ à }4\text{ MHz}$ ($B = 1\text{ MHz}$) avec $\text{SNR} = 24\text{ dB}$ :
1. $\text{SNR} = 10^{24/10} \approx 251$.
2. **Shannon :** $C = 10^6 \times \log_2(252) \approx 7{,}98 \approx 8\text{ Mbit/s}$.
3. **Nyquist :** $8 \times 10^6 = 2 \times 10^6 \times \log_2 M \implies \log_2 M = 4 \implies M = 16$ niveaux (ex. 16-QAM).

### Résolution de la situation-problème
Liaison campus $B = 20\text{ MHz}$, signal reçu $-76\text{ dBm}$, bruit thermique $-101\text{ dBm}$ ($290\text{ K}$) :
* **Temps sec :** $\text{SNR} = -76 - (-101) = 25\text{ dB} \to 316{,}2 \implies C = 20\text{ MHz} \times \log_2(317{,}2) \approx \mathbf{166\text{ Mbit/s}}$ (cohérent avec les $150\text{ Mbit/s}$ mesurés).
* **Jour de pluie ($-6\text{ dB}$) :** $\text{SNR} = 19\text{ dB} \to 79{,}4 \implies C = 20\text{ MHz} \times \log_2(80{,}4) \approx \mathbf{127\text{ Mbit/s}}$.
* **Pourquoi pas $1\text{ Gbit/s}$ sur $20\text{ MHz}$ ?** Il faudrait $\log_2(1+\text{SNR}) = 50 \implies \text{SNR} \approx 150\text{ dB}$ (impossible). Les $1\text{ Gbit/s}$ annoncés supposent une bande plus large ou du MIMO.

---

## 4️⃣ Rapport $E_b / N_0$ et théorème d'échantillonnage

### Énergie par bit sur densité de bruit ($E_b / N_0$)
$$\frac{E_b}{N_0} = \frac{S}{N_0 \cdot R} \quad \Longleftrightarrow \quad \left(\frac{E_b}{N_0}\right)_{\text{dB}} = S(\text{dBW}) - 10\log_{10} R + 228{,}6 - 10\log_{10} T$$
Permet de comparer les modulations indépendamment de la bande $B$. À puissance égale, **doubler le débit $R$ fait perdre $3\text{ dB}$ d'$E_b/N_0$** (donc augmente le $\text{BER}$).

### L'autre théorème de Nyquist : l'échantillonnage
Un signal de bande limitée à $f_{\max}$ est entièrement reconstructible si la fréquence d'échantillonnage respecte :
$$f_e \ge 2 \cdot f_{\max}$$
* Si $f_e < 2 f_{\max}$, il y a **repliement de spectre (*aliasing*)**.
* **Application MIC (téléphonie) :** Voix filtrée à $4\text{ kHz}$, échantillonnée à $8\,000\text{ éch/s}$ sur $8\text{ bits/éch}$ $\implies 64\text{ kbit/s}$.

---

## 5️⃣ Actualisation 2024–2026 : Wi-Fi 7 (IEEE 802.11be)
* Introduit la modulation **4096-QAM** ($12\text{ bits/symbole}$ vs $10$ en Wi-Fi 6), des canaux de **$320\text{ MHz}$** ($\times 16$ par rapport à $20\text{ MHz}$) et le **MLO** (*Multi-Link Operation*).
* **Lecture Shannon :** $12\text{ bit/s/Hz}$ exige $\log_2(1 + \text{SNR}) \ge 12 \implies \text{SNR} \ge 4\,095 \approx \mathbf{36{,}1\text{ dB}}$ (atteignable uniquement à courte distance sans obstacle).
* Les « jusqu'à $23\text{ Gbit/s}$ » combinent $320\text{ MHz}$, 4096-QAM et plusieurs flux spatiaux (MIMO).
