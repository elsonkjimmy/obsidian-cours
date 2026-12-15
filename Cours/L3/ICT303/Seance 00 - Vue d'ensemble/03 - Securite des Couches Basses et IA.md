# 03 — Sécurité des Couches Basses et Apports de l'IA

> **Matière :** [[ICT303]] | **Module :** [[00 - Presentation du Cours et Syllabus|Séance 00 — Vue d'ensemble]] | **Partie :** 8

---

## 1️⃣ Menaces et sécurisation des couches 1 et 2

> [!WARNING] Point critique
> Les couches basses (Physique et Liaison) peuvent être compromises **avant toute analyse applicative** (pare-feu, IDS de couche 7).

| Couche | Menaces principales | Parades |
| :--- | :--- | :--- |
| **Couche 1 · Physique** | • **Écoute passive** (captation du rayonnement des câbles)<br>• **Jamming** (brouillage par injection de bruit)<br>• **Coupure physique** des liaisons optiques | **Chiffrement matériel** |
| **Couche 2 · Liaison** | • **Spoofing MAC** (usurpation d'adresse)<br>• **Saturation des tables** des commutateurs (MAC flooding) | **Contrôle d'accès IEEE 802.1X** |

---

## 2️⃣ Intelligence artificielle et détection d'anomalies

L'IA analyse en temps réel des flux massifs de métriques issues des couches physique et liaison selon une boucle autonome :

```mermaid
flowchart LR
    C["1. Collecte<br>Métriques L1/L2 temps réel"] --> A["2. Apprentissage<br>Modèles ML du trafic normal"]
    A --> D["3. Détection<br>Déviations, DoS, trames corrompues"]
    D --> I["4. Isolement<br>Quarantaine autonome des ports"]
```

* **Apprentissage :** Les modèles de Machine Learning apprennent la ligne de base (*baseline*) du trafic normal et repèrent immédiatement les déviations suspectes.
* **Détection précoce :** Repère les attaques **DoS** (déni de service) ou l'injection de trames corrompues bien avant la saturation des équipements.
* **Réaction autonome :** Le réseau isole automatiquement les ports compromis.

---

## 3️⃣ Maintenance prédictive et optimisation des liaisons par IA

* **Anticipation :** L'IA surveille en continu trois indicateurs clés :
  1. Dégradation progressive du **BER** (*Bit Error Rate*)
  2. Variations d'**atténuation optique**
  3. **Température** des transcepteurs
* **Alertes :** Une API d'analyse remonte des alertes aux administrateurs dès qu'un seuil critique approche (avant la panne franche).
* **Optimisation dynamique :** Ajustement en temps réel de la **modulation QAM** et de la **puissance d'émission** en fonction du **SNR mesuré** $\Rightarrow$ débit utile maximal sans perte de paquets.

> [!TIP] Analogie
> Cette maintenance fonctionne comme un ordinateur de bord qui signale de remplacer une pièce d'usure bien avant la panne du moteur sur l'autoroute.
