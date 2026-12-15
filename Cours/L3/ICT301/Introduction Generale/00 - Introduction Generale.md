# 00 - ICT301 : Introduction Générale (MOC)

> **Matière :** [[ICT301]] | **Professeur :** Valéry MONTHE | **Semestre :** S1 (2026-2027) | **Type :** Note Chapeau / Index (MOC)

---

## 📋 Organisation, Règles & Évaluations

### Déroulement & Outils
* **CM :** Séances de **3h** (salle de cours et en ligne).
* **TD / TP :** Séances de **2h** (salle de cours).
* **TPE :** Lectures personnelles.
* **Outils :** Supports de cours, cahier de cours et TD, ordinateurs personnels, outils de modélisation, langages de programmation.

### Règles du cours
> [!WARNING]
> - **Accès :** Plus d'entrées possibles après **15 minutes**.
> - **Discipline :** Respect, courtoisie, ponctualité et assiduité.
> - **Mails (`valery.monthe@facsciences-uy1.cm`) :** Commencer l'objet par **`[ICT301]`** (ex. `[ICT301] : remise du TP N°3`).
> - **Remise de travaux :** Pénalité de **10% par jour de retard**.

### Évaluations
| Composante | Pondération | Modalités |
| :--- | :---: | :--- |
| **TD** | Inclus | Contrôle des exercices faits à domicile + petites évaluations sur la fiche de TD |
| **CC** | **20%** | Contrôle continu écrit |
| **TP** | **40%** | TP individuels + Projets en groupes |
| **Examen** | **40%** | Examen écrit en salle |

---

## 🎯 Objectifs du cours
À l'issue de ce cours, l'apprenant doit être capable de :
1. Expliquer le **processus complet de développement d'un logiciel** : des besoins au déploiement.
2. Décrire les **métiers du domaine** : architecte logiciel, tech lead, product owner, etc.
3. Expliquer les **différents concepts liés à l'architecture logicielle**.
4. Expliquer les **principales familles d'architectures logicielles**.
5. **Recueillir, analyser et spécifier les besoins** pour un système donné.
6. **Choisir et justifier les styles architecturaux**, proposer une architecture et une conception pour répondre aux besoins.
7. **Évaluer la qualité** d'une architecture ou d'une conception logicielle.
8. **Mettre en œuvre un projet logiciel** de bout en bout.

---

## 🗺️ Carte Mentale de l'Introduction Générale

```mermaid
flowchart TD
    ROOT["🏗️ ICT301 — Support 1<br>Introduction Générale"]

    ROOT --> F1["01. Génie Logiciel & Qualité"]
    F1 --> F1_1["Logiciel vs Programme"]
    F1 --> F1_2["Approche systématique, disciplinée, mesurable"]
    F1 --> F1_3["Qualité ISO/IEC 25010 (8 critères)"]

    ROOT --> F2["02. Cycle de Vie & Développement"]
    F2 --> F2_1["5 notions fondamentales"]
    F2 --> F2_2["Pré-dev, Dev, Post-dev, V&V"]
    F2 --> F2_3["8 phases : Besoins ➔ Maintenance"]

    ROOT --> F3["03. Architecture & Architecte"]
    F3 --> F3_1["Composants, Relations, Connecteurs"]
    F3 --> F3_2["6 piliers d'utilité (Garlan 2000)"]
    F3 --> F3_3["Chef d'orchestre & Analogie Maison"]

    ROOT --> F4["04. Architecture vs Conception"]
    F4 --> F4_1["Quoi ? (Abstrait) vs Comment ? (Concret)"]
    F4 --> F4_2["Exercice corrigé : GoPartage"]
```

---

## 📚 Navigation dans les fiches de cours

| Fiche | Titre & Thème | Points Clés abordés |
| :--- | :--- | :--- |
| **[[01 - Genie Logiciel et Qualite Logicielle\|01]]** | **Génie Logiciel & Qualité** | Logiciel vs Programme, difficultés du dev, ISO/IEC 25010, exemple UniShare |
| **[[02 - Cycle de Vie et Cycle de Developpement\|02]]** | **Cycle de Vie & Développement** | 5 notions, Pré/Post-dev, 8 étapes (entrées/activités/sorties), tests & maintenance |
| **[[03 - Architecture Logicielle et Role de l'Architecte\|03]]** | **Architecture & Architecte** | Composants/Connecteurs, Garlan (2000), rôle de chef d'orchestre, analogie maison |
| **[[04 - Architecture vs Conception et Cas Pratique GoPartage\|04]]** | **Architecture vs Conception** | Différences fondamentales, critères de classement, cas pratique GoPartage corrigé |

---

## 📖 Bibliographie et ressources du cours
* **Ouvrages recommandés :**
  * Sommerville, I. (2000). *Software Engineering* (6th Edition). Addison-Wesley.
  * Bass, L., Clements, P., & Kazman, R. (2012). *Software Architecture in Practice* (3e édition). Addison-Wesley.
  * Printz, J. *Architecture logicielle : Concevoir des applications simples, sûres et adaptables* (2e édition). Dunod.
* **Autres ressources utilisées :**
  * *LOG4430 : Architecture logicielle et conception avancée* & *SOEN6461 : Software Design Methodologies* — Yann-Gaël Guéhéneuc.
  * *Architectures logicielles : Livre blanc* — Vincent Composieux.
  * *[GLO-3001] : Architecture logicielle* — Luc Lamontagne.
