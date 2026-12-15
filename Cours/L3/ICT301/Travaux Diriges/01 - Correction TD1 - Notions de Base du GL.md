# Correction TD1 : Concepts et Notions de base du Génie Logiciel

> **Matière :** [[ICT301]] | **Professeur :** Valéry MONTHE | **Type :** Travaux Dirigés Corrigés

---

## 📝 Exercice 1 : Associer les descriptions aux étapes du cycle de vie

**Question :** Associer chacune des descriptions suivantes à l'étape correspondante du cycle de développement :

1. **Assembler le code source du logiciel** $\rightarrow$ **Implémentation** (plus précisément l'intégration des modules selon l'architecture définie).
2. **Étudier la faisabilité du projet, ses contraintes techniques (coût, temps, qualité) et les alternatives possibles** $\rightarrow$ **Pré-développement** (étude de faisabilité / cahier des charges du projet).
3. **Décrire ce que doit faire le logiciel** $\rightarrow$ **Analyse des besoins et Spécification du système** (on définit les fonctionnalités attendues sans encore dire *comment* les coder).

---

## 📊 Exercice 2 : Phase(s) de production des livrables

| Élément produit | Phase(s) correspondante(s) |
| :--- | :--- |
| **1. Description de l'environnement technique du logiciel** | **Conception architecturale** *(choix des technologies, BDD, serveurs, OS)* et **Déploiement** *(configuration sur l'environnement cible)* |
| **2. Plan d'assurance qualité** | **Analyse des besoins** *(plan de contrôle et d'assurance qualité)* |
| **3. Code source** | **Implémentation** *(écriture et documentation du code dans le langage cible)* |
| **4. Estimation des coûts** | **Pré-développement** *(évaluation des ressources nécessaires : budget, personnel, matériel, délais)* |
| **5. Rapport des Tests** | **Vérification et Validation (V & V)** *(suite aux tests unitaires, d'intégration, de non-régression, système/alpha et validation/beta)* |

---

## 📋 Exercice 3 : Activités du cycle de vie (Tableau à 4 colonnes)

> [!TIP]
> **Astuce examen :** Pour chaque phase, retenez la logique **Entrée $\rightarrow$ Activité $\rightarrow$ Sortie**. La sortie d'une étape devient l'entrée de la suivante !

| Activité (Phase) | Description / Objectifs | Entrées | Sorties (Livrables) |
| :--- | :--- | :--- | :--- |
| **0. Pré-développement** | Étudier pourquoi réaliser le logiciel, sa faisabilité, le budget, les ressources et les délais. | Idée / Besoin initial du client, contraintes budgétaires | **Cahier des charges du projet** (ou spécification du projet), planification |
| **1. Recueil des besoins** | Comprendre le besoin brut du client, identifier acteurs, parties prenantes et périmètre. | Cahier des charges initial, entretiens, questionnaires | Document de présentation du projet / **Cahier de charge du projet** |
| **2. Analyse des besoins** | Clarifier les besoins, définir fonctionnalités attendues, contraintes et maquettes IHM. | Cahier de charge du projet | **Cahier de charge fonctionnel** (spec des besoins), maquettes IHM, plan AQ, plan de recette |
| **3. Spécification du système** | Transformer les besoins en modèles (processus métiers, domaine, application) et règles métier. | Cahier de charge fonctionnel | Modèles d'analyse, dictionnaire de données, **SFD** (*Spécification Fonctionnelle Détaillée*), plan de validation |
| **4. Conception** | *Générale :* découper en modules/couches (architecture). *Détaillée :* algorithmes, patterns, données. | SFD, modèles d'analyse | Modèles de conception, **Dossier de conception technique**, plan de test global et par module |
| **5. Implémentation** | Écrire le code dans le langage cible, intégrer les modules et documenter. | Dossier de conception technique | **Code source documenté**, modules testables, scripts d'installation |
| **6. Vérification & Validation** | Tester isolément puis en assemblage (unitaire, intégration, non-régression, alpha, beta). | Code source, modules testables, plans de test | **Rapport de tests**, application validée, manuels d'utilisateurs, guide d'installation |
| **7. Déploiement** | Livrer, installer (préprod $\rightarrow$ prod), configurer serveurs/BDD et former les utilisateurs. | Application validée, guides d'installation | Version finale en production, **procès-verbal (PV) de recette** |
| **8. Maintenance** | Gérer les anomalies, demandes de modification et extensions (corrective, perfective, adaptative). | Version déployée, retours utilisateurs (*bug/change/feature requests*) | Correctifs, nouvelles versions / mises à jour |

---

## 🧠 Exercice 4 : Approches de conception et rédaction de spécifications

### 1. Approches de conception : Forces et Faiblesses
On distingue principalement deux grandes approches de conception :

* **Approche fonctionnelle (ou structurée / descendante) :** Découpe le système en **fonctions / traitements** (procédures) qui manipulent des données séparées (ex. langage C, méthode Merise/SADT).
  * *Forces :* Simple à comprendre pour des problèmes purement algorithmiques, découpage hiérarchique clair des tâches.
  * *Faiblesses :* Forte dépendance aux structures de données (si une donnée change, beaucoup de fonctions doivent être modifiées), faible réutilisabilité, maintenance difficile sur les grands systèmes.
* **Approche orientée objet (OO) :** Découpe le système en **objets** autonomes qui encapsulent à la fois leurs **données (attributs)** et leurs **traitements (méthodes)** (ex. Java, C++, UML).
  * *Forces :* Forte modularité, réutilisabilité (héritage, polymorphisme), maintenabilité facilitée (encapsulation), proche du monde réel.
  * *Faiblesses :* Courbe d'apprentissage plus élevée, conception initiale plus longue, légère surcharge mémoire/performance possible par rapport au procédural pur.

### 2. Principales différences : Approche fonctionnelle vs Approche orientée objet

| Critère | Approche Fonctionnelle | Approche Orientée Objet |
| :--- | :--- | :--- |
| **Unité de base** | La **fonction** (traitement) | L'**objet** (données + comportement) |
| **Données et traitements** | **Séparés** (données globales ou passées en paramètre) | **Encapsulés** ensemble dans une classe |
| **Évolution / Maintenance** | Difficile (modifier une structure de données impacte tout le code) | Facilitée (l'encapsulation isole les changements internes) |
| **Réutilisation** | Limitée (copier/adapter des fonctions) | Élevée (héritage, composition, interfaces, Design Patterns) |

### 3. Ces phrases devraient-elles apparaître dans un document de spécification ?

> [!IMPORTANT]
> **Règle d'or d'une bonne spécification :** Une exigence dans un document de spécification doit être **précise, vérifiable (testable / mesurable)** et **ne doit pas imposer de choix d'implémentation technique** prématuré.

* **a. « L'application mobile doit être développée à un coût raisonnable »**
  * **Réponse : NON.**
  * **Justification :** D'une part, le terme *« raisonnable »* est **vague, subjectif et non mesurable/vérifiable** (on doit indiquer un budget précis chiffré). D'autre part, le coût du projet relève de la **gestion de projet / pré-développement** (contrat), pas d'une exigence fonctionnelle ou technique du logiciel dans la spécification.
* **b. « Le logiciel doit être implémenté dans le langage de programmation le plus sûr »**
  * **Réponse : NON.**
  * **Justification :** D'abord, *« le plus sûr »* est **ambigu et non testable** (aucun critère objectif ne définit un langage universellement "le plus sûr"). Ensuite, le choix du langage de programmation est une **décision de conception / d'implémentation**, qui ne doit pas figurer dans une spécification (sauf contrainte client explicite et nommée, ex. *« compatible avec la JVM Java 17 »*). La spécification doit plutôt exprimer le besoin de sécurité réel (ex. *« les données doivent être chiffrées en AES-256 »*).
