# 04 - Architecture vs Conception & Cas Pratique « GoPartage »

> **Chapitre :** [[00 - Introduction Generale|Introduction Générale]] | **Matière :** [[ICT301]]

---

## ⚖️ Architecture vs Conception : La Distinction Clé

> [!IMPORTANT]
> **Règle d'inclusion :**
> * L'**architecture** **est** une forme de conception.
> * Mais les **conceptions ne sont pas toutes architecturales** ! Plusieurs détails de bas niveau (choix d'une structure de données ou d'un algorithme) ne relèvent pas de l'architecture.

| Critère | 🏛️ Architecture | 🧩 Conception (*Design*) |
| :--- | :--- | :--- |
| **Question centrale** | Répond à **« Quoi ? »** (et un peu de *« Comment ? »*) | Répond à **« Comment ? »** (comment implémenter l'architecture) |
| **Niveau d'abstraction** | Niveau modèle, abstrait (paquetages, composants, relations) | Éléments concrets (classes, méthodes/fonctions, tables de données) |
| **Exigences ciblées** | Pertinente pour les **objectifs opérationnels** et les **exigences non-fonctionnelles** (scalabilité, sécurité, disponibilité…) | Pertinente pour les **exigences fonctionnelles** |
| **Coût du changement** | Décisions prises **à l'avance**, **très coûteuses à changer** pendant le développement | Éléments pouvant être **modifiés pendant le développement ou la maintenance** (refactoring, évolution, adaptation) |
| **Périmètre concret** | Modules/services, choix des bases/technologies de données, environnement d'exécution et de déploiement, protocoles de communication | Classes, attributs, signatures de méthodes, héritage, patrons de conception (*Design Patterns*), algorithmes |
| **Focus** | Mise sur la **structure globale** et moins sur le domaine d'application | Mise sur les **détails d'implémentation** du domaine |

---

## 🚗 Exercice d'Application Corrigé : « GoPartage »

### Contexte
Vous devez créer une application mobile et web de réservation de covoiturage (**GoPartage**) permettant à des particuliers de partager leurs trajets en voiture. L'application doit gérer la création de trajets, la recherche en temps réel, la réservation, le paiement en ligne et la messagerie entre utilisateurs.

### Énoncé
Voici 8 décisions techniques prises par l'équipe projet. Classez chacune dans la catégorie **Architecture** ou **Conception**, et justifiez votre choix en une phrase.

### Correction Détaillée

| # | Décision technique | Catégorie | Justification |
| :---: | :--- | :---: | :--- |
| **1** | Choisir d'utiliser une base de données relationnelle (**PostgreSQL**) pour les paiements et une base NoSQL (**Redis**) pour la géolocalisation en temps réel. | 🏛️ **Architecture** | Il s'agit d'un choix structurant de technologies de persistance des données pour répondre à des exigences non-fonctionnelles (cohérence transactionnelle vs performance temps réel), très coûteux à changer par la suite. |
| **2** | Créer une classe `Utilisateur` avec les attributs `nom`, `email`, `noteMoyenne` et la méthode `calculerNote()`. | 🧩 **Conception** | C'est une décision concrète de bas niveau portant sur la modélisation objet (classes, attributs et méthodes) pour implémenter une fonctionnalité métier. |
| **3** | Découper l'application en trois services indépendants : « Gestion des trajets », « Paiement » et « Messagerie ». | 🏛️ **Architecture** | Cette décision définit l'organisation globale du système et sa décomposition en composants/services majeurs ainsi que leurs frontières. |
| **4** | Utiliser le patron de conception (*Design Pattern*) **Observer** pour envoyer une notification quand un passager réserve une place. | 🧩 **Conception** | Le choix d'un *Design Pattern* précis relève de la conception détaillée (comment structurer l'interaction interne entre classes pour un besoin fonctionnel). |
| **5** | Héberger l'application sur le cloud (**AWS**) avec un répartiteur de charge (*Load Balancer*) pour supporter 50 000 utilisateurs simultanés. | 🏛️ **Architecture** | Elle définit l'environnement d'exécution et de déploiement du système pour satisfaire une exigence non-fonctionnelle de scalabilité et de disponibilité. |
| **6** | Définir la signature de la méthode `reserverPlace(idTrajet: int, idPassager: int) : boolean`. | 🧩 **Conception** | La définition exacte des signatures de méthodes et de leurs types de paramètres est un détail d'implémentation interne aux modules. |
| **7** | Imposer que toutes les communications entre le mobile et le serveur passent par une **API REST sécurisée en HTTPS**. | 🏛️ **Architecture** | Elle spécifie le mode d'interaction et le connecteur global entre les composants client et serveur ainsi que la contrainte transversale de sécurité. |
| **8** | Décider que la classe `Conducteur` et la classe `Passager` héritent toutes deux de la classe `Utilisateur`. | 🧩 **Conception** | L'organisation de la hiérarchie d'héritage entre classes concrètes relève de la conception orientée objet détaillée. |

---

## ❓ Questions d'Auto-Évaluation (Flashcards)
1. **Toutes les décisions de conception sont-elles architecturales ?**
   * *Réponse :* Non. L'architecture est une forme de conception, mais les détails de bas niveau (classes, signatures de méthodes, algorithmes, structures de données, Design Patterns) relèvent de la conception détaillée et non de l'architecture.
2. **À quel type d'exigences l'architecture s'intéresse-t-elle principalement ?**
   * *Réponse :* Aux objectifs opérationnels et aux exigences non-fonctionnelles (performance, sécurité, scalabilité, maintenabilité, environnement de déploiement).
3. **Pourquoi le choix d'une base de données (SQL vs NoSQL) ou d'un découpage en services est-il une décision d'architecture ?**
   * *Réponse :* Parce que c'est une décision structurante prise en amont qui engage l'organisation globale du système et qui est très coûteuse à modifier en cours de développement.
