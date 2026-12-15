# 01 — Fondations, Théorie du Signal et Supports Physiques

> **Matière :** [[ICT303]] | **Module :** [[00 - Presentation du Cours et Syllabus|Séance 00 — Vue d'ensemble]] | **Parties :** 1, 2 & 3

---

## 1️⃣ Fondations des communications de données

### Modèle général d'un système de communication
Toute transmission repose sur cinq maillons reliés par un **protocole** (ensemble formel de règles : *syntaxe*, *sémantique*, *synchronisation*) :

```mermaid
flowchart LR
    S["Source<br>Message binaire/analogique"] --> E["Émetteur<br>Convertit en signal"]
    E --> C["Canal<br>Support + perturbations"]
    C --> R["Récepteur<br>Filtre & reconstitue"]
    R --> D["Destinataire<br>Reçoit le message"]
```

### Sens de transmission et modes de flux
| Mode | Sens | Caractéristiques | Exemples |
| :--- | :--- | :--- | :--- |
| **Simplex** | Unidirectionnel strict ($A \to B$) | Rôles fixes en permanence | Radiodiffusion, affichage passif |
| **Half-duplex** | Bidirectionnel alterné ($A \leftrightarrow B$) | Un seul sens à la fois sur canal partagé | Talkie-walkie |
| **Full-duplex** | Bidirectionnel simultané ($A \rightleftarrows B$) | Fréquences séparées ou liaisons distinctes, débit maximal | Téléphonie, Ethernet commuté |

### Architectures normalisées : OSI (7 couches) & TCP/IP (4 couches)
* **Modèle OSI (ISO) :** 7 couches théoriques favorisant l'interopérabilité (*7. Application, 6. Présentation, 5. Session, 4. Transport, 3. Réseau, 2. Liaison de données, 1. Physique*).
* **Modèle TCP/IP :** 4 couches opérationnelles (*Application, Transport, Internet, Accès réseau*).
* **Périmètre ICT303 :** Couche **1 (Physique : bits et signaux)** et Couche **2 (Liaison de données : trames et contrôle d'erreurs)**.

---

## 2️⃣ Théorie mathématique du signal et capacité du canal

* **Signal analogique :** Variation continue, infinité d'amplitudes ; sinusoïde caractérisée par amplitude $A$, fréquence $f$ (Hz) et phase $\varphi$ (rad).
* **Signal numérique :** Onde discrète à nombre fini de niveaux de tension.
* **Bande passante $B$ :** Largeur du spectre transmis sans atténuation excessive :
  $$B = F_{\max} - F_{\min}$$
* **Dégradations :**
  * **Atténuation :** Dissipation d'énergie avec la distance (nécessite amplificateurs ou répéteurs).
  * **Distorsion :** Déformation du signal dans le canal.
  * **Bruit :** Signal parasite ajouté (thermique, impulsif). On mesure la qualité par le **SNR** (*Signal-to-Noise Ratio* $= P_{\text{signal}} / P_{\text{bruit}}$).

### Théorèmes limites
* **Théorème de Nyquist (canal idéal sans bruit) :**
  $$D_{\max} = 2 \cdot B \cdot \log_2(V)$$
  où $V$ est le nombre de niveaux de tension et $2B$ la rapidité de modulation maximale (en bauds).
* **Théorème de Shannon-Hartley (canal réel bruité) :**
  $$C = B \cdot \log_2(1 + \text{SNR})$$
  Limite absolue qu'aucun codage ne peut dépasser : augmenter indéfiniment $V$ est inutile car le bruit confond les niveaux voisins.

> [!NOTE] Approfondissement
> Tous les détails mathématiques, exercices et calculs en décibels sont traités dans la [[00 - Seance 02 - Vue d'ensemble|Séance 2 — Théorie du signal et capacité des canaux]].

---

## 3️⃣ Supports physiques de transmission

### Supports guidés en cuivre
* **Paire torsadée :** Deux conducteurs isolés enroulés en hélice pour annuler les interférences externes et réduire la diaphonie.
  * **UTP** (*Unshielded Twisted Pair*) : économique mais sensible aux bruits.
  * **STP** (*Shielded Twisted Pair*) : écran métallique pour milieux industriels.
* **Câble coaxial :** Structure concentrique (*conducteur central, isolant diélectrique, blindage en tresse, gaine extérieure*) offrant une excellente immunité haute fréquence.

### Supports optiques (Fibre optique)
* **Principe :** Impulsions lumineuses guidées par **réflexion totale interne** dans un cœur de silice très pur.
* **Atouts :** Bande passante considérable, atténuation très faible, insensibilité totale aux interférences électromagnétiques.
* **Types :**
  * **Multimode :** Cœur large, plusieurs modes lumineux $\Rightarrow$ *dispersion modale* limitant la distance.
  * **Monomode :** Cœur très étroit, un seul rayon $\Rightarrow$ liaisons de plusieurs dizaines de km.

### Supports non guidés (Sans fil)
* **Ondes radio :** Basses fréquences, **omnidirectionnelles**, franchissent les obstacles, large couverture mobile.
* **Micro-ondes :** Très hautes fréquences, **visibilité directe (LOS)** entre antennes paraboliques alignées ; hauts débits mais sensibles à la pluie et au relief.
