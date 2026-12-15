# 00 — Séance 2 : Théorie du signal et capacité des canaux (MOC)

> **Matière :** [[ICT303]] | **Professeur :** Pr. Aminou Halidou | **Durée :** 3 h (180 min) | **Type :** Note Chapeau / Index (MOC)

---

## 🎯 Objectifs de la séance 2
1. Distinguer **données et signaux** (analogiques et numériques) et décrire une **sinusoïde** par son amplitude, sa fréquence, sa phase et sa longueur d'onde.
2. Passer du **domaine temporel** au **domaine fréquentiel** à l'aide de la **série de Fourier** et définir spectre et bande passante.
3. Exprimer atténuations et puissances en **décibels** ($\text{dB}$, $\text{dBm}$, $\text{dBW}$) et calculer un bilan de liaison simple.
4. Calculer le **bruit thermique** d'un récepteur et un **rapport signal/bruit** ($\text{SNR}$).
5. Appliquer les théorèmes de **Nyquist** (débit sans bruit et échantillonnage) et de **Shannon** pour dimensionner un canal.

---

## 🔄 Rappel de la Séance 1 & Mini-défi corrigé
* **Modèle de Stallings :** `Source → Émetteur → Système de transmission → Récepteur → Destination`.
* **Mini-défi S1 :** Trame de $1\,518\text{ octets}$ à $1\text{ Gbit/s}$ sur $100\text{ m}$ de cuivre ($v = 2 \times 10^8\text{ m/s}$).
  * **Temps d'émission :** $T_{\text{é}} = \frac{1\,518 \times 8}{10^9} = \frac{12\,144}{10^9}\text{ s} \approx 12{,}1\ \mu\text{s}$.
  * **Temps de propagation :** $T_p = \frac{100}{2 \times 10^8} = 0{,}5\ \mu\text{s}$.
  * **Conclusion :** Le temps d'émission domine d'un facteur $\approx 24$.

---

## 🧩 Situation-problème : pourquoi ce lien plafonne-t-il ?
> [!QUESTION] Cas d'étude fil rouge
> Un technicien installe une liaison radio de **$20\text{ MHz}$** de largeur de canal entre deux bâtiments d'un campus. Le fournisseur promet *« jusqu'à $1\text{ Gbit/s}$ »*, mais les mesures stagnent autour de **$150\text{ Mbit/s}$**, et le débit chute encore les jours de pluie.
>
> * **Résolution complète :** Voir [[03 - Capacite du Canal - Nyquist, Shannon et Echantillonnage#Resolution de la situation-probleme|la fiche 03 (Shannon & Nyquist)]].

---

## 🗺️ Carte Mentale de la Séance 2

```mermaid
flowchart TD
    S2["📡 Séance 2 — Théorie du Signal & Capacité"]

    S2 --> F1["01. Signaux & Spectre"]
    F1 --> F1_1["Sinusoïde : A, f, φ, λ = v/f"]
    F1 --> F1_2["Fourier : Temps ➔ Fréquence"]
    F1 --> F1_3["Bande passante (Hz) vs Débit (bit/s)"]

    S2 --> F2["02. Débit, dB & Dégradations"]
    F2 --> F2_1["dB, dBm, dBW & AT+CSQ"]
    F2 --> F2_2["Atténuation, Distorsion, 4 Bruits"]
    F2 --> F2_3["Bruit thermique : N = k·T·B"]

    S2 --> F3["03. Capacité du Canal"]
    F3 --> F3_1["Nyquist : C = 2B·log2(M)"]
    F3 --> F3_2["Shannon : C = B·log2(1 + SNR)"]
    F3 --> F3_3["Eb/N0, Échantillonnage & Wi-Fi 7"]

    S2 --> F4["04. Pratique & Évaluation"]
    F4 --> F4_1["Activités 1, 2, 3 corrigées"]
    F4 --> F4_2["3 QCM corrigés & TP 2 Python"]
```

---

## 📚 Navigation dans les fiches de la Séance 2

| Fiche | Thème | Contenu principal |
| :--- | :--- | :--- |
| **[[01 - Signaux, Spectre et Serie de Fourier\|01]]** | **Signaux & Spectre** | Données/signaux, sinusoïde, $\lambda = v/f$, Fourier (signal carré), bande passante absolue vs $-3\text{ dB}$, DC |
| **[[02 - Debit, Decibels et Degradations du Canal\|02]]** | **Débit, Décibels & Dégradations** | Filtrage passe-bas, $\text{dB}$/$\text{dBm}$/$\text{dBW}$, bilan de liaison, `AT+CSQ`, atténuation, distorsion, bruit thermique |
| **[[03 - Capacite du Canal - Nyquist, Shannon et Echantillonnage\|03]]** | **Nyquist, Shannon & Échantillonnage** | $C = 2B\log_2 M$, baud vs bit/s, $C = B\log_2(1+\text{SNR})$, $E_b/N_0$, $f_e \ge 2 f_{\max}$, Wi-Fi 7 (`4096-QAM`) |
| **[[04 - Activites, QCM Corriges et Fiche TP2 Python\|04]]** | **Activités, QCM & TP 2** | Activités 1 à 3 corrigées, pièges fréquents, 3 QCM + mini-défi ADSL, script `TP2_fourier_capacite.py` |
