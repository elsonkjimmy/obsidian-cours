# 02 — Encodage, Erreurs, Liaison et Multiplexage

> **Matière :** [[ICT303]] | **Module :** [[00 - Presentation du Cours et Syllabus|Séance 00 — Vue d'ensemble]] | **Parties :** 4, 5, 6 & 7

---

## 4️⃣ Techniques d'encodage et de modulation

### Codage en bande de base (signal numérique direct)
| Codage | Principe | Avantages / Limites |
| :--- | :--- | :--- |
| **NRZ-L** | $+V$ pour `1`, $-V$ pour `0` (sans retour à zéro) | Simple mais forte composante continue et perte de synchro sur longues suites |
| **NRZ-I** | Transition pour `1`, niveau conservé pour `0` | Évite la perte de synchro sur les `1`, mais pas sur les `0` |
| **Manchester** | Transition systématique au milieu de chaque bit (`1` = descendante, `0` = ascendante) | **Autosynchronisé** (horloge intégrée dans le signal), double la bande requise |
| **AMI** | Tri-niveau : `0` = $0\text{ V}$, les `1` alternent $+V$ et $-V$ | Supprime la composante continue, permet de détecter des erreurs de niveau |

### Modulation numérique-analogique (sur porteuse haute fréquence)
* **ASK** (*Amplitude Shift Keying*) : L'amplitude varie selon le bit (très vulnérable aux bruits d'amplitude).
* **FSK** (*Frequency Shift Keying*) : Deux fréquences distinctes codent `0` et `1` (meilleure immunité).
* **PSK** (*Phase Shift Keying*) : La phase de la porteuse est modifiée (excellente résistance au bruit).
* **QAM** (*Quadrature Amplitude Modulation*) : Combine amplitude et déphasage de deux porteuses en quadrature (plan complexe $I/Q$ = diagramme de constellation).
  * **16-QAM** = 4 bits/symbole · **64-QAM** = 6 bits/symbole (usages : Wi-Fi, fibre, 5G).

---

## 5️⃣ Détection et correction d'erreurs

* **Typologie :**
  * **Erreur simple :** Un bit isolé altéré (bruit thermique faible).
  * **Erreur en rafale (*burst*) :** Suite de bits consécutifs altérés (impulsions parasites brèves et puissantes).
* **BER (*Bit Error Rate*) :**
  $$\text{BER} = \frac{\text{bits erronés}}{\text{bits transmis}}$$

### Détection : CRC (Contrôle de Redondance Cyclique)
* Division polynomiale en arithmétique **modulo 2** par un polynôme générateur $P(X)$ connu des deux parties.
* **Émetteur :** Divise le message augmenté de bits nuls par $P(X)$ et annexe le reste (**FCS**, *Frame Check Sequence*).
* **Récepteur :** Divise le bloc reçu par $P(X)$. Si **reste = 0** $\Rightarrow$ trame valide ; sinon corruption détectée et trame rejetée.

### Correction : Code de Hamming
* **Auto-correction sans retransmission :** $k$ bits de parité insérés aux positions puissances de 2 ($1, 2, 4, 8\dots$).
* Chaque bit de parité contrôle un sous-ensemble de positions.
* À la réception, le recalcul forme un **syndrome** binaire : `0` = aucune erreur ; $\neq 0$ = **index exact du bit à inverser**.

---

## 6️⃣ Protocoles de liaison de données et contrôle de flux

### Tramage & Bit stuffing
* **Structure d'une trame :** `Fanion | En-tête (MAC source + destination) | Données | Contrôle d'erreur | Fanion`.
* **Bit stuffing :** Insertion automatique d'un `0` après cinq `1` consécutifs dans les données pour ne jamais confondre les données avec le fanion délimiteur.

### Contrôle de flux & ARQ (*Automatic Repeat reQuest*)
* **Stop-and-Wait :** Une seule trame envoyée, attente de l'`ACK` avant la suivante (temporisateur en cas de perte). Sûr mais sous-exploite la bande si la propagation est longue.
* **Fenêtre glissante (taille $W$) :**
  * **Go-Back-N :** Le récepteur n'accepte que l'ordre strict ; après une erreur sur la trame $n$, toutes les trames suivantes sont rejetées et retransmises.
  * **Selective Repeat :** Les trames valides suivantes sont mises en tampon ; seule la trame manquante est retransmise (tampons plus complexes).
* **ARQ complet :** Associe **CRC** + **n° de séquence** (élimine les doublons) + **ACK/NAK** + **temporisateur** $\Rightarrow$ livraison fiable et ordonnée sur canal bruité.

---

## 7️⃣ Multiplexage et techniques de commutation

### Multiplexage (partage d'un support à haut débit)
* **FDM (*Frequency Division Multiplexing*) :** Bande passante divisée en sous-canaux de fréquences attribués en permanence.
* **WDM (*Wavelength Division Multiplexing*) :** Version optique du FDM — plusieurs lasers de longueurs d'onde ($\lambda_1 \dots \lambda_n$) dans une même fibre (capacité $\times 100+$).
* **TDM (*Time Division Multiplexing*) :** Allocation de toute la bande pendant de courts intervalles (*slots*).
  * **TDM synchrone :** Créneaux fixes (gaspillage si trafic sporadique : slots vides).
  * **TDM asynchrone (statistique) :** Créneaux attribués uniquement aux voies prêtes (avec identifiant de voie en en-tête) $\Rightarrow$ aucun slot gaspillé.

### Commutation
* **Commutation de circuits :** Chemin continu réservé toute la session (débit constant, latence fixe, mais sous-optimisé pendant les silences — ex. téléphonie classique).
* **Commutation de paquets :** Messages découpés en blocs autonomes avec adresses IP, acheminés individuellement par les routeurs (flexibilité, tolérance aux pannes — fondement d'Internet).
