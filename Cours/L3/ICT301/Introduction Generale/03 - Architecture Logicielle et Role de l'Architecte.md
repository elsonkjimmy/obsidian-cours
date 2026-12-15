# 03 - Architecture Logicielle et Rôle de l'Architecte

> **Chapitre :** [[00 - Introduction Generale|Introduction Générale]] | **Matière :** [[ICT301]]

---

## 🏗️ Qu'est-ce que l'Architecture Logicielle ?

L'**architecture logicielle** est le **plan de conception globale d'un système**, une **abstraction d'un logiciel**.
Selon *Bass, Clements et Kazman (1998)*, c'est la **structure des structures (modules) d'un système**, qui inclut :
1. **Les composants logiciels** (*Collection de composantes* : client, serveur, filtre, couche, contrôleur, agent).
2. **Les propriétés externes visibles** de ces composants.
3. **Les relations entre ces composants** (*Topologie* : agrégation, classification, généralisation, association).
4. **Les interactions entre les composantes** : via des **connecteurs** (interfaces, services offerts, propriétés) et un **mode d'interaction** (ex. RPC, partage de mémoire, etc.).

```mermaid
flowchart LR
    A["📦 Composant A<br>(Interface / Connecteur)"] -->|"Mode d'interaction<br>(ex: RPC, REST, Mémoire partagée)"| B["📦 Composant B<br>(Interface / Connecteur)"]
    B --> C["📦 Composant C"]
```

### Composantes selon le paradigme
* **En Orienté Objet :** Un module (*package*, librairie), un groupe de classes, l'encapsulation des méthodes.
* **En Procédural :** Un groupe de fonctions et de structures de données.
* **Connecteurs :** La **signature** des composantes (interfaces et services offerts, fonctions et propriétés visibles).

---

## 📝 Décrire une Architecture Logicielle

Définir une architecture logicielle, c'est :
* Décrire l'**organisation générale** d'un système et sa **décomposition** en sous-systèmes ou composants.
* Déterminer les **interfaces** entre les sous-systèmes.
* Décrire les **interactions** et le **flot de contrôle** entre les sous-systèmes.
* Décrire les **composants utilisés** pour implanter les fonctionnalités :
  * Leurs propriétés.
  * Leur contenu (ex. classes, sous-composants).
  * Les **machines ou dispositifs matériels** sur lesquels ces modules seront déployés.

---

## 🎯 Utilité d'une Architecture Logicielle [Garlan, 2000]

De manière générale, définir une architecture permet de mieux comprendre le système, de permettre aux développeurs de travailler en isolation sur des parties individuelles, de préparer les extensions et de faciliter la réutilisation. David Garlan (2000) formalise **6 piliers d'utilité** :

| Pilier | Rôle et apport concret |
| :--- | :--- |
| **1. Compréhension** | Donne une vue de haut niveau de la structure et des contraintes des grands systèmes complexes, en mettant en évidence les motivations des choix de conception. |
| **2. Réutilisation** | Favorise l'identification d'éléments réutilisables (parties de conception, composants, caractéristiques, fonctions ou données communes). |
| **3. Construction** | Fournit un plan de haut niveau du développement et de l'intégration des modules en montrant composants, interactions et dépendances. |
| **4. Évolution** | Met en évidence les points où le système peut être modifié et étendu ; la séparation composant/connecteur facilite une approche *« plug-and-play »*. |
| **5. Analyse** | Offre une base pour l'analyse approfondie de la conception, la vérification de cohérence, les tests de conformité et l'analyse des dépendances. |
| **6. Gestion** | Permet à toutes les parties prenantes de visualiser l'agencement des morceaux ; l'identification des dépendances aide à anticiper les délais et planifier le projet. |

---

## 🎼 L'Architecte Logiciel : Un Chef d'Orchestre

L'architecte se situe au carrefour de toutes les équipes du projet pour aligner les contraintes métier, techniques et opérationnelles :

```mermaid
flowchart TD
    ARCH(("🎼 ARCHITECTE<br>LOGICIEL"))
    PROJ["👥 Équipe Projet<br>(Ingénieurs, Tech Leads)"]
    METIER["💼 Équipe Métier<br>(Product Owners, Services)"]
    OPS["⚙️ Équipe Opérationnelle<br>(Architectes, Ingénieurs Ops)"]
    AUTRES["🌐 Autres Équipes"]

    ARCH <--> PROJ
    ARCH <--> METIER
    ARCH <--> OPS
    ARCH <--> AUTRES
```

### Analogie de l'Architecte d'une Maison vs Architecte Logiciel

| Rôle pour une maison | Équivalent en Architecture Logicielle |
| :--- | :--- |
| Satisfaire les besoins du propriétaire | Choisir le modèle architectural pour satisfaire le besoin |
| Assurer la longévité (charpente, catastrophe, revente) | **Robustesse** et stabilité du système |
| Planifier les extensions possibles | **Modifiabilité** (préparer les évolutions futures) |
| Faciliter l'entretien | **Maintenabilité** (maintenance relativement facile) |
| Offrir un bon confort | **Utilisabilité** |
| Contenir les coûts | **Gestion du projet** (maîtrise des coûts et complications) |
| Guider les travailleurs qui construisent | **Suivi du projet** (guider les développeurs dans leur travail) |

---

## ❓ Questions d'Auto-Évaluation (Flashcards)
1. **Quels sont les 3 éléments principaux définis par une architecture logicielle selon Bass, Clements et Kazman (1998) ?**
   * *Réponse :* Les composants logiciels, leurs propriétés externes visibles et les relations/interactions entre ces composants.
2. **Citez les 6 utilités d'une architecture logicielle selon Garlan (2000).**
   * *Réponse :* Compréhension, Réutilisation, Construction, Évolution, Analyse et Gestion.
3. **Comment la séparation composant/connecteur facilite-t-elle l'évolution d'un système ?**
   * *Réponse :* Elle permet de remplacer ou d'étendre des composants de manière modulaire (approche *« plug-and-play »*) sans casser le reste du système, tant que les interfaces des connecteurs sont respectées.
4. **Dans l'analogie de la maison, à quels critères logiciels correspondent « assurer la longévité », « planifier les extensions » et « faciliter l'entretien » ?**
   * *Réponse :* Respectivement à la **Robustesse**, la **Modifiabilité** et la **Maintenabilité**.
