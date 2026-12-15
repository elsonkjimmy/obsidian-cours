# 02 - Cycle de Vie et Cycle de Développement (Rappels)

> **Chapitre :** [[00 - Introduction Generale|Introduction Générale]] | **Matière :** [[ICT301]]

---

## 🔑 Cinq Notions Fondamentales à Distinguer

1. **Cycle de vie logiciel :** Quelles sont les grandes étapes / phases de la vie d'un logiciel (de l'idée au retrait) ?
2. **Modèle de cycle de vie :** Comment sont organisées et enchaînées ces phases (ex. Cascade, V, Spirale, Agile) ?
3. **Cycle de développement logiciel :** Se focalise spécifiquement sur les étapes de **réalisation** du logiciel (passer du besoin à un logiciel opérationnel).
4. **Processus de développement logiciel :** Organisation concrète : activités, acteurs, responsabilités, livrables, dépendances, etc.
5. **Méthodes de développement logiciel :** Démarches, principes, techniques et pratiques utilisés pour réaliser concrètement le logiciel.

---

## 🔄 Décomposition du Cycle de Vie du Logiciel

Le cycle de vie complet se décompose en 3 grandes périodes et des activités transversales :

1. **Pré-développement :** Précède le développement proprement dit.
   * *Questions :* Pourquoi faut-il réaliser le logiciel ? Quelles ressources sont nécessaires (budget, personnel, matériel) ? Quels délais et planification ?
   * *Sortie :* **Cahier des charges du projet** (ou spécification du projet).
2. **Développement :** Contient les différentes activités techniques de réalisation, de l'analyse des besoins jusqu'au test d'acceptation.
3. **Post-développement :** Installation, exploitation, maintenance et support, puis retrait du logiciel.
4. **Autres activités (transversales) :** Vérification & Validation (V & V), gestion de la configuration, documentation, formation.

---

## 🚀 Les 8 Étapes du Cycle de Développement & Post-Développement

```mermaid
flowchart LR
    E1["1. Recueil<br>des besoins"] --> E2["2. Analyse<br>des besoins"]
    E2 --> E3["3. Spécification<br>du système"]
    E3 --> E4["4. Conception<br>(Arch. & Dét.)"]
    E4 --> E5["5. Implémentation"]
    E5 --> E6["6. Vérification<br>& Validation"]
    E6 --> E7["7. Déploiement"]
    E7 --> E8["8. Maintenance"]
```

### 1. Recueil des besoins
* **Objectif :** Comprendre clairement ce que veut le client (besoin brut / besoin client) : que devra faire le logiciel, comment fonctionnera-t-il, quel est son périmètre ? Recueillir les exigences fonctionnelles et non fonctionnelles.
* **Activités :** Collecter les informations auprès des utilisateurs (entretiens, observations, questionnaires), identifier les acteurs et objectifs du système, définir les parties prenantes et le périmètre.
* **Sortie :** Document de présentation du projet ou **Cahier de charge du projet**.

### 2. Analyse des besoins
* **Objectif :** Examiner et clarifier les besoins, définir précisément les fonctionnalités attendues et les contraintes d'exécution/développement.
* **Questions clés :** À qui l'application est-elle destinée ? Quels services rendre à chaque utilisateur ? Comment sera-t-elle utilisée (organisation des écrans, interactions $\Rightarrow$ **Maquettage des IHM**) ?
* **Sortie :** Document de spécification des besoins (**Cahier de charge fonctionnelle**), plan de contrôle et d'assurance qualité, plan de recette.

### 3. Spécification du système
* **Objectif :** Transformer les besoins en modèles et spécifications détaillées, décrire la structure du système, spécifier les règles métier et identifier les entités/objets métiers (structure, relations, comportement).
* **Modélisation du SI existant :**
  * *Processus métiers :* qui fait quoi, quand et où dans le métier.
  * *Domaine :* concepts fondamentaux du domaine.
  * *Application :* aspects informatiques de l'application.
* **Sortie :** Modèles d'analyse, dictionnaire de données, **Document de Spécification Fonctionnelle Détaillée (SFD)**, plan de validation.

### 4. Conception (Générale & Détaillée)
* **Conception architecturale (ou générale) :**
  * Concevoir l'architecture du système (organisation globale, composants et interactions).
  * Établir le schéma général du système et ses interactions avec d'autres systèmes.
  * Découper en modules et en **couches** (présentation, métier, persistance, etc.).
* **Conception détaillée :**
  * Détailler le fonctionnement interne des composants (modules).
  * Définir et structurer les données, choisir les **patterns de conception**, écrire les algorithmes.
* **Sortie :** Modèles de conception, **Dossier de conception (technique)** + plan de test global et par module.

### 5. Implémentation
* **Activités :** Écriture du code dans le(s) langage(s) cible(s), intégration des modules selon l'architecture définie, documentation du code.
* **Sortie :** Code source documenté + modules testables + scripts d'installation.

### 6. Vérification et Validation (V & V)
* **Objectif :** Vérifier que le logiciel fonctionne correctement et répond aux besoins, en testant les composants isolément puis progressivement leur assemblage.
* **Les 5 niveaux de tests :**
  1. **Test unitaire :** Chaque composant séparément.
  2. **Test d'intégration :** Assemblage progressif entre modules.
  3. **Test de non-régression :** S'assurer qu'une modification n'a pas altéré les fonctionnalités déjà vérifiées.
  4. **Test système (fonctionnel) / Test Alpha :** Test en grandeur nature du système complet par l'équipe.
  5. **Test de validation / Test Beta :** Test chez le client par des utilisateurs sélectionnés.
* **Sortie :** Rapport de tests + application validée prête à la livraison + manuels d'utilisateurs + guide d'installation.

### 7. Déploiement *(Post-développement)*
* **Activités :** Mettre le logiciel à disposition des utilisateurs finaux, livraison sur les sites concernés, mise en **préproduction puis en production**, installation (manuelle ou automatisée), configuration (serveurs, bases de données), formation des utilisateurs.
* **Sortie :** Version finale du logiciel + guide d'installation et d'utilisation + **procès-verbal de recette**.

### 8. Maintenance *(Post-développement)*
Commence dès que l'application est déployée. Gère le flux des remontées utilisateurs : **rapports d'anomalie** (*bug reports*), **demandes de modification** (*change requests*) et **demandes d'extension** (*feature requests*).

> [!NOTE]
> **Les 3 formes principales de maintenance :**
> 1. **Maintenance corrective :** Identifier et corriger les erreurs détectées.
> 2. **Maintenance perfective :** Améliorer les performances ou ajouter de nouvelles fonctionnalités.
> 3. **Maintenance adaptative :** Adapter l'application aux changements de son environnement (environnement d'exécution, OS, formats de données, etc.).

---

## ❓ Questions d'Auto-Évaluation (Flashcards)
1. **Quelle est la différence entre le cycle de vie et le cycle de développement d'un logiciel ?**
   * *Réponse :* Le cycle de vie couvre toutes les phases de l'existence du logiciel (pré-développement, développement, post-développement/retrait), tandis que le cycle de développement se focalise uniquement sur les étapes de réalisation, du besoin jusqu'au logiciel opérationnel.
2. **Quel est le livrable principal de la phase de Spécification du système ?**
   * *Réponse :* Le Document de Spécification Fonctionnelle Détaillée (SFD), accompagné des modèles d'analyse, du dictionnaire de données et du plan de validation.
3. **Quelle est la différence entre un test Alpha et un test Beta ?**
   * *Réponse :* Le test Alpha est un test système complet réalisé en interne par l'équipe de développement, tandis que le test Beta (test de validation) est effectué chez le client par des utilisateurs sélectionnés.
4. **Citez et définissez les 3 formes de maintenance logicielle.**
   * *Réponse :* Corrective (corriger les bugs), Perfective (améliorer les performances ou ajouter des fonctionnalités) et Adaptative (adapter le logiciel aux évolutions de son environnement technique ou réglementaire).
