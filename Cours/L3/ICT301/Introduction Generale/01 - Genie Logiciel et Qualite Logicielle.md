# 01 - Génie Logiciel, Complexité et Qualité Logicielle

> **Chapitre :** [[00 - Introduction Generale|Introduction Générale]] | **Matière :** [[ICT301]]

---

## 💡 Qu'est-ce qu'un Logiciel ?

Un **logiciel** (*Software*) n'est pas seulement un programme (du code). C'est l'**ensemble des entités nécessaires au fonctionnement d'un processus de traitement automatique de l'information** :

1. **Programmes (Code source + exécutable) :** Les instructions exécutées par la machine.
2. **Données :** Fichiers, bases de données, fichiers de configuration.
3. **Documentation :** Manuel d'utilisateur, documents techniques, `README`, etc.
4. **Procédures :** Règles d'installation, d'exploitation et d'utilisation nécessaires au fonctionnement du système informatique.

```mermaid
flowchart LR
    B["👤 Besoins"] -->|"Gestion de projet<br>Processus & Outils"| P["💿 Produit Logiciel<br>(Code + Données + Doc + Procédures)"]
```

---

## ⚔️ Programme vs Logiciel (Génie Logiciel)

| Critère | Programmer (Script / Petit programme) | Construire un système (Génie Logiciel) |
| :--- | :--- | :--- |
| **Qui ?** | Une seule personne | Une équipe, souvent pluridisciplinaire |
| **Durée de vie** | Quelques heures ou quelques jours | Plusieurs années |
| **Pour qui ?** | Pour soi-même | Pour des utilisateurs et des commanditaires |
| **Question centrale** | *« Ça marche chez moi ? »* | *« Ça répond au besoin, de façon fiable, maintenable et dans les délais ? »* |
| **Traces** | Uniquement le code | Exigences, modèles, code, tests, documentation, historique |
| **Risques** | Faibles | Élevés : coûts, sécurité, voire vies humaines dans certains cas |

---

## 🌪️ Pourquoi le développement logiciel est-il difficile ?

Le développement logiciel se heurte à 7 difficultés structurelles :
* **Immatériel :** On ne le voit pas physiquement, ce qui rend son avancement difficile à mesurer.
* **Usure particulière :** Il ne s'use pas mécaniquement, mais **il se dégrade par accumulation de modifications**.
* **Structure de coût :** Coûteux à concevoir, mais presque gratuit à reproduire.
* **Complexité :** Un grand système compte des millions de lignes de code et d'interactions.
* **Évolution des besoins :** Les besoins, les technologies et les utilisateurs changent continuellement.
* **Travail collectif :** Plusieurs personnes doivent comprendre et modifier le même produit sans se gêner.
* **Contraintes multiples :** Budget, délai, matériel, sécurité, connectivité, etc.

---

## 🛠️ Le Génie Logiciel (*Software Engineering*)

> [!IMPORTANT]
> **Définition :** Le génie logiciel est l'ensemble des **méthodes**, des **techniques** et des **outils** dédiés à la **conception**, à l'**implémentation** et à la **maintenance** des systèmes logiciels de qualité.
> C'est l'application d'une approche **systématique, disciplinée et mesurable** (les méthodes de l'ingénieur : rigueur, processus, mesure) au développement, à l'exploitation et à la maintenance des logiciels.

### Les 4 piliers de cette approche
1. **Systématique :** On suit une méthode éprouvée, on n'improvise pas.
2. **Disciplinée :** Des règles communes sont respectées par toute l'équipe.
3. **Mesurable :** On suit des indicateurs objectifs (délais, défauts, couverture de tests) pour décider.
4. **Cycle complet :** Le travail ne s'arrête pas à la livraison (développement, exploitation, maintenance).

### Objectif du Génie Logiciel
Construire des systèmes logiciels qui **résolvent des problèmes réels de façon correcte** et qui soient de bonne qualité (utilisation facile, faciles à faire évoluer, simples à maintenir, facilement compréhensibles). Pour cela, il faut entre autres :
* Bien comprendre et spécifier les **besoins**.
* Définir une bonne **architecture**.
* Réaliser une bonne **conception** à l'aide de patrons appropriés.
* Écrire un **code propre**.

---

## 🏆 Qualité d'un Logiciel

La **qualité d'un logiciel** est son aptitude à **satisfaire les besoins exprimés et implicites** de ses utilisateurs et de ses commanditaires.

> [!WARNING]
> **Qualité ≠ « zéro bug » :** Un logiciel sans aucun défaut technique mais inutile aux utilisateurs est un logiciel de **mauvaise qualité**.

### Trois points de vue complémentaires
* **Utilisateur :** Veut un outil utile, simple à utiliser et rapide.
* **Développeur :** Veut un code lisible, testable et facile à modifier.
* **Client (Commanditaire) :** Veut un produit livré dans les délais et le budget, avec une valeur claire.

---

## 📐 Critères de Qualité : Norme ISO/IEC 25010

La norme **ISO/IEC 25010** classe la qualité logicielle en **8 caractéristiques** (regroupées en qualité fonctionnelle/technique et critères de maintenance/évolution) :

| Caractéristique | Question posée | Exemple : **UniShare** *(partage de cours entre étudiants)* |
| :--- | :--- | :--- |
| **1. Adéquation / Conformité fonctionnelle** | Le logiciel fait-il ce qu'il doit faire, correctement ? | La recherche de support de cours renvoie bien les documents de la matière choisie. |
| **2. Efficacité de performance** | Est-il assez rapide et économe en ressources (temps, RAM, CPU) ? | La page se charge correctement même sur une connexion lente. |
| **3. Compatibilité / Interopérabilité** | Fonctionne-t-il et échange-t-il avec d'autres environnements/systèmes ? | L'application s'affiche correctement sur différents navigateurs et sur téléphone. |
| **4. Utilisabilité (Ergonomie)** | Est-il facile à apprendre, intuitif, accessible et agréable à utiliser ? | Un étudiant de L1 peut déposer un document sans aide. |
| **5. Fiabilité (Résilience)** | Reste-t-il disponible sans panne sur une période donnée et récupère-t-il ses données ? | Un dépôt interrompu par une coupure de connexion ne corrompt pas les données. |
| **6. Sécurité** | Protège-t-il les données contre les accès non autorisés et cyberattaques ? | Mots de passe protégés, gestion des droits différents selon le rôle. |
| **7. Maintenabilité** | Est-il facile à corriger, modifier et faire évoluer ? | Code découpé en modules testés, documentation à jour. |
| **8. Portabilité** | Peut-on le transférer vers un autre environnement (OS, hébergeur) sans réécriture ? | Migration vers un nouvel hébergeur sans réécrire le code. |

---

## 🧠 À retenir pour l'examen
> [!IMPORTANT]
> - Un **logiciel** = Programmes (source + exécutable) + Données + Documentation + Procédures.
> - Le **génie logiciel** applique une approche **systématique, disciplinée et mesurable**.
> - La **qualité** dépend du point de vue (Utilisateur, Développeur, Client) et se mesure via les **8 critères de la norme ISO/IEC 25010**.

---

## ❓ Questions d'Auto-Évaluation (Flashcards)
1. **Pourquoi dit-on qu'un logiciel n'est pas seulement du code ?**
   * *Réponse :* Parce qu'un logiciel regroupe les programmes (code source et exécutable), les données (fichiers, bases de données, configurations), la documentation (manuels, Readme) et les procédures nécessaires au fonctionnement du système.
2. **Un logiciel sans aucun bug est-il forcément un logiciel de bonne qualité ?**
   * *Réponse :* Non. La qualité est l'aptitude à satisfaire les besoins exprimés et implicites. Un logiciel sans défaut technique mais inutile ou inadapté au besoin est un logiciel de mauvaise qualité.
3. **Quels sont les trois adjectifs clés qui caractérisent l'approche du Génie Logiciel ?**
   * *Réponse :* Une approche **systématique** (on suit une méthode), **disciplinée** (règles communes à l'équipe) et **mesurable** (suivi d'indicateurs comme les délais, défauts, couverture de tests).
4. **Citez les 8 critères de qualité de la norme ISO/IEC 25010.**
   * *Réponse :* Conformité (adéquation) fonctionnelle, Efficacité de performance, Compatibilité (interopérabilité), Utilisabilité (ergonomie), Fiabilité, Sécurité, Maintenabilité et Portabilité.
