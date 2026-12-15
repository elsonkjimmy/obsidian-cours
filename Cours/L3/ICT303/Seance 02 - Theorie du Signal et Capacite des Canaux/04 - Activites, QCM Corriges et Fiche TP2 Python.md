# 04 — Activités, QCM Corrigés et Fiche TP 2 Python

> **Matière :** [[ICT303]] | **Séance :** [[00 - Seance 02 - Vue d'ensemble|Séance 2 — Théorie du signal]]

---

## ⚠️ Erreurs de raisonnement fréquentes à éviter

| Erreur fréquente | Pourquoi elle survient | Comment l'éviter |
| :--- | :--- | :--- |
| Utiliser le $\text{SNR}$ en $\text{dB}$ dans $\log_2(1 + \text{SNR})$ | Le $\text{SNR}$ est presque toujours donné en $\text{dB}$ | Convertir d'abord : $\text{SNR} = 10^{\text{dB}/10}$ |
| Confondre **baud** et **bit/s** | Les deux coïncident en binaire ($M = 2$) | $\text{Débit} = \text{rapidité (baud)} \times \log_2 M$ |
| Confondre **bande passante ($\text{Hz}$)** et **débit ($\text{bit/s}$)** | Usage courant abusif | Écrire l'unité à chaque ligne de calcul |
| Additionner des **$\text{dBm}$** entre eux | On traite les $\text{dBm}$ comme des $\text{dB}$ | $\text{dBm} + \text{dB} = \text{dBm}$ ; deux puissances s'additionnent en $\text{mW}$ |

---

## 📝 Activités dirigées et corrigés

### Activité 1 — Lire un signal et son spectre
> **Énoncé :** $s(t) = 4\sin(2\pi \cdot 1\,000\,t) + 2\sin(2\pi \cdot 3\,000\,t + \frac{\pi}{2}) + 0{,}8\sin(2\pi \cdot 5\,000\,t)\text{ V}$ sur cuivre ($v = 2 \times 10^8\text{ m/s}$).

* **Q1 (Composantes) :** $(1\text{ kHz}, 4\text{ V}, \varphi = 0)$ · $(3\text{ kHz}, 2\text{ V}, \varphi = \frac{\pi}{2})$ · $(5\text{ kHz}, 0{,}8\text{ V}, \varphi = 0)$.
* **Q2 (Fondamentale & période) :** $f_0 = 1\text{ kHz}$ $\implies T = 1\text{ ms}$.
* **Q3 (Largeur de bande absolue) :** $B = 5\,000 - 1\,000 = \mathbf{4\,000\text{ Hz}} = 4\text{ kHz}$ *(attention à ne pas répondre $5\text{ kHz}$)*.
* **Q4 (Spectre d'amplitude) :** Trois raies verticales à $1, 3, 5\text{ kHz}$ de hauteurs $4, 2, 0{,}8\text{ V}$ (la phase n'apparaît pas).
* **Q5 (Composante continue) :** Non, aucune composante à $0\text{ Hz}$ (valeur moyenne nulle sur une période).
* **Q6 ($\lambda$ à $3\text{ kHz}$) :** $\lambda = \frac{2 \times 10^8}{3 \times 10^3} \approx \mathbf{66{,}7\text{ km}}$.

### Activité 2 — Décibels et bruit
> **Énoncé :** Émetteur $2\text{ W}$, câble $0{,}2\text{ dB/m}$ sur $50\text{ m}$, ampli $+25\text{ dB}$, connecteurs $-2\text{ dB}$, récepteur $B = 10\text{ MHz}$ à $290\text{ K}$.

* **Q1 (Puissance émise) :** $10\log_{10}(2) \approx \mathbf{3{,}0\text{ dBW}} = \mathbf{33{,}0\text{ dBm}}$.
* **Q2 (Puissance reçue) :** Pertes câble $= 0{,}2 \times 50 = 10\text{ dB}$. Bilan $= 33 - 10 + 25 - 2 = \mathbf{46\text{ dBm}} \approx 39{,}8\text{ W}$. *(Remarque critique : irréaliste en pratique car l'ampli saturerait ; variante réaliste sans ampli avec $200\text{ m}$ de câble $\implies 33 - 40 - 2 = -9\text{ dBm}$).*
* **Q3 (Bruit thermique) :** $N = -174 + 10\log_{10}(10^7) = -174 + 70 = \mathbf{-104\text{ dBm}}$.
* **Q4 ($\text{SNR}$) :** $\text{SNR} = 46 - (-104) = 150\text{ dB}$ (linéaire $10^{15}$) ; variante réaliste : $-9 - (-104) = 95\text{ dB}$.
* **Q5 (`+CSQ: 20,0`) :** $P = -113 + 2 \times 20 = \mathbf{-73\text{ dBm}} \approx 5 \times 10^{-8}\text{ mW}$.

### Activité 3 — Dimensionner un canal
> **Énoncé :** Canal radio $B = 5\text{ MHz}$ ; $\text{SNR}$ bordure $= 10\text{ dB}$, près de l'antenne $= 30\text{ dB}$.

* **Q1 (Shannon) :**
  * Bordure ($10\text{ dB} \to 10$) : $C = 5 \times 10^6 \times \log_2(11) \approx \mathbf{17{,}3\text{ Mbit/s}}$.
  * Centre ($30\text{ dB} \to 1\,000$) : $C = 5 \times 10^6 \times \log_2(1\,001) \approx \mathbf{49{,}8\text{ Mbit/s}}$.
* **Q2 (Nyquist, puissance de 2 inférieure) :**
  * Bordure : $\log_2 M = 17{,}3 / 10 = 1{,}73 \implies M = \mathbf{2}$ ($10\text{ Mbit/s}$).
  * Centre : $\log_2 M = 4{,}98 \implies M = \mathbf{16}$ ($40\text{ Mbit/s}$).
* **Q3 ($\text{SNR}$ pour $50\text{ Mbit/s}$ sur $5\text{ MHz}$) :** $\log_2(1 + \text{SNR}) = 50 / 5 = 10 \implies \text{SNR} = 1\,023 \approx \mathbf{30{,}1\text{ dB}}$.
* **Q4 (Doubler $B$ à $10\text{ MHz}$ à puissance constante) :** Le bruit double ($+3\text{ dB}$) $\implies \text{SNR} = 7\text{ dB} \approx 5{,}01 \implies C = 10^7 \times \log_2(6{,}01) \approx \mathbf{25{,}9\text{ Mbit/s}}$ ($> 17{,}3\text{ Mbit/s}$).
* **Q5 (Conclusion) :** Élargir la bande est plus rentable qu'augmenter la puissance (gain quasi linéaire contre logarithmique), bien que le spectre soit une ressource rare et réglementée.

---

## ✅ QCM Corrigés & Mini-défi

1. **QCM 1 (Shannon) :** Canal $2\text{ MHz}$, $\text{SNR} = 30\text{ dB}$.
   * **Réponse B ($\approx 20\text{ Mbit/s}$) :** $30\text{ dB} \to 1\,000 \implies C = 2 \times 10^6 \times \log_2(1\,001) \approx 19{,}9\text{ Mbit/s}$.
2. **QCM 2 (Décibels) :** Signal de $10\text{ mW}$, perte de $13\text{ dB}$, gain de $3\text{ dB}$.
   * **Réponse A ($0\text{ dBm}$, soit $1\text{ mW}$) :** $10\text{ mW} = 10\text{ dBm} \implies 10 - 13 + 3 = 0\text{ dBm} = 1\text{ mW}$.
3. **QCM 3 (Échantillonnage) :** Signal audio jusqu'à $20\text{ kHz}$.
   * **Réponse C ($40\text{ kHz}$) :** $f_e \ge 2 \times 20\text{ kHz} = 40\text{ kHz}$ (CD audio : $44{,}1\text{ kHz}$ avec marge anti-repliement).
4. **Mini-défi ADSL :** $B = 1\text{ MHz}$, $\text{SNR} = 40\text{ dB} \to 10^4 \implies C = 10^6 \times \log_2(10\,001) \approx \mathbf{13{,}3\text{ Mbit/s}}$.

---

## 🐍 Fiche TP 2 — Fourier et capacité en Python

```python
import numpy as np

k = 1.38e-23

def shannon(B, snr_db):
    return B * np.log2(1 + 10**(snr_db / 10))

def nyquist(B, M):
    return 2 * B * np.log2(M)

def bruit_dbm(B, T=290):
    return 10 * np.log10(k * T * B) + 30

print(shannon(1e6, 24) / 1e6)   # ≈ 7.978 Mbit/s (Stallings §3.4)
print(nyquist(3100, 8))         # 18600.0 bit/s (canal vocal)
print(bruit_dbm(20e6))          # ≈ -100.97 dBm (bruit sur 20 MHz)

t = np.linspace(0, 2, 2000)
for n in (1, 3, 15):            # harmoniques impaires du signal carré
    s = sum(4 / np.pi / m * np.sin(2 * np.pi * m * t) for m in range(1, n + 1, 2))
```

* **Travail demandé :** Tracer les trois approximations du signal carré, puis la courbe $C(\text{SNR})$ pour $B = 1, 5\text{ et }20\text{ MHz}$ et commenter (validation à $1\,\%$ près par rapport aux calculs manuels).

---

## 📖 Références du cours
* **Stallings, W. (2007).** *Data and Computer Communications* (8e éd.), Pearson — Chap. 3 & Annexe 3A.
* **Forouzan, B. A. (2022).** *Data Communications and Networking with TCP/IP Protocol Suite* (6e éd.), McGraw-Hill — Chap. 3.
* **Shannon, C. E. (1948).** *A Mathematical Theory of Communication*, Bell System Technical Journal.
* **ETSI TS 100 916 / 3GPP TS 07.07** (§8.5 `+CSQ`) · **IEEE 802.11be-2024** (Wi-Fi 7).
