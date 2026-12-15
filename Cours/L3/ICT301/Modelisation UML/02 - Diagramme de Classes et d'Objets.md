# 02 - Diagramme de Classes et Diagramme d'Objets

> **Chapitre :** [[00 - Modelisation UML|Modélisation UML]] | **Matière :** [[ICT301]]

---

## 🏛️ Le Diagramme de Classes (Vue Statique)

C'est le diagramme UML **le plus utilisé et le plus connu**. Il présente la **structure interne statique** du système (sans facteur temporel) en modélisant les concepts du domaine sous forme de **classes** et de **relations**.

### Représentation et Caractéristiques d'une Classe
* **Nom :** Au singulier avec une majuscule au début (ex. `Personne`, `Client`, `Fichier`).
* **3 compartiments :** (1) Nom de la classe, (2) **Attributs** (état), (3) **Opérations / Méthodes** (comportement).
* **Visibilité (Encapsulation) :**
  * `+` **Public :** Visible par tout élément qui voit la classe.
  * `#` **Protected :** Visible par la classe et ses descendants.
  * `-` **Private :** Visible uniquement dans la classe.
  * `~` (ou rien) **Package :** Visible dans le même paquetage.
* **Attributs & Méthodes spéciaux :**
  * **Attribut / Méthode de classe (`static`) :** Valeur unique partagée par toutes les instances, accessible sans instance, **toujours souligné**. Une méthode de classe n'a pas accès aux attributs d'instance.
  * **Attribut dérivé :** Calculé à partir d'autres attributs, précédé d'un **`/`** (ex. `/age`).
  * **Opération surchargée :** Même nom mais paramètres différents (ne peuvent pas se distinguer uniquement par le type de retour).
  * **Déclaration :** `<visibilité> <nom> ([param1, ...]) : [<type_retour>] [{propriétés}]`
* **Classe abstraite & Interface :**
  * **Classe abstraite :** Contient au moins une méthode abstraite (dont on ne connaît que l'en-tête), **non instanciable**, vouée à être spécialisée (peut contenir des méthodes concrètes).
  * **Interface (`<<interface>>`) :** Classe abstraite pure (uniquement des méthodes abstraites). Doit être réalisée par au moins une classe (`<<realize>>`, trait discontinu + triangle vide) et peut être utilisée par une classe cliente (`<<use>>`, dépendance).

---

## 🔗 Relations entre Classes

| Relation | Notation & Caractéristiques |
| :--- | :--- |
| **Association binaire** | Trait plein entre 2 classes (ou **réflexive** sur une même classe). Porte un nom, des **rôles** aux extrémités et des **multiplicités** (`1`, `0..1`, `1..*`, `1..6`, `*` / `0..*`). |
| **Association n-aire ($n>2$)** | **Losange blanc** relié aux $n$ classes. *Remarque :* la multiplicité minimale doit en principe être `0` (car `1` imposerait un lien pour toutes les combinaisons possibles des autres classes). |
| **Navigabilité** | Flèche du côté de la terminaison navigable (par défaut navigable dans les deux sens). |
| **Qualification** | Petit rectangle (**qualificatif**) collé à la classe qualifiée pour restreindre une multiplicité `*` vers `0..1` ou `1` (ex. `{Banque, compte}` $\rightarrow$ `0..2 Personne` ; `{Echiquier, rangée, colonne}` $\rightarrow$ `1 Case`). |
| **Classe d'association** | Reliée par un trait discontinu au milieu d'une association quand l'association porte elle-même des propriétés (ex. `Emploi` avec `date_embauche` et `salaire` entre `Societe` et `Personne`). *Une classe d'association ne peut être reliée qu'à une seule association.* |
| **Agrégation** | **Losange blanc** côté *Tout*. Inclusion structurelle/comportementale faible (la partie peut survivre au tout). |
| **Composition** | **Losange plein** côté *Composite*. Contenance forte : la **destruction du composite entraîne celle des composants** (ex. `Livre` $\blacklozenge$ `Chapitre` $\blacklozenge$ `Page`). Multiplicité côté composite $\le 1$ (`1` ou `0..1`). |
| **Généralisation / Héritage** | Trait plein + flèche triangulaire vide vers la classe mère (ex. `Etudiant`, `Eleve`, `Enseignant` $\rightarrow$ `Personne`). |
| **Dépendance (`<<use>>`)** | Trait discontinu fléché : dépendance sémantique unidirectionnelle (ex. classe passée en paramètre d'une méthode). |

---

## 💻 Implémentation en Java (Traduction du Modèle)

* **Visibilités :** `+` $\rightarrow$ `public`, `#` $\rightarrow$ `protected`, `-` $\rightarrow$ `private`, sans symbole $\rightarrow$ visibilité package.
* **Héritage & Interface :** `class B extends A`, `class A implements Ia`.
* **Association unidirectionnelle 1 $\rightarrow$ 1 :** `A` possède un attribut `private B rb;`, `B` ne connaît pas `A`.
* **Association bidirectionnelle 1 — 1 :** `A` et `B` ont chacun une référence vers l'autre, avec gestion de la cohérence mutuelle dans `addB()` / `addA()` (déconnexion de l'ancien lien si déjà connecté).
* **Association 1 — `*` :** Utilisation d'une collection (`private ArrayList<B> rb;`) côté `A`, avec méthodes `addB(B b)` et `remove(B b)`.

---

## 📦 Le Diagramme d'Objets

Le diagramme d'objets donne une **vue figée (*snapshot*)** de l'état d'un système à un instant donné : il représente des **objets** (instances de classes, nom souligné `nomObjet:Classe`) et leurs **liens** (instances d'associations).

* **Utilité :** Illustrer le diagramme de classes par un exemple concret, préciser des cas particuliers/exceptions. Il **ne montre pas l'évolution dans le temps**.
* **Cohérence :** Tout diagramme d'objets doit respecter les multiplicités du diagramme de classes *(ex. si `Client 1 — * Commande`, un objet `Commande` relié à 2 `Client` est **incohérent**)*.
* **Dépendance d'instanciation (`<<instanceof>>`) :** Flèche discontinue reliant une instance à sa classe (ou un lien à son association).

---

## ❓ Questions d'Auto-Évaluation (Flashcards)
1. **Quelle est la différence fondamentale entre une agrégation et une composition ?**
   * *Réponse :* Dans une composition (losange plein), la destruction de l'objet composite entraîne la destruction de ses composants, et une partie appartient à au plus un composite (multiplicité $\le 1$). Dans une agrégation (losange blanc), les parties peuvent exister indépendamment du tout.
2. **Comment représente-t-on un attribut dérivé et un attribut de classe (`static`) en UML ?**
   * *Réponse :* L'attribut dérivé est précédé d'un `/` (ex. `/age`), tandis que l'attribut de classe (`static`) est souligné.
3. **À quoi sert une qualification sur une association ?**
   * *Réponse :* À restreindre la portée d'une association de multiplicité multiple (`*`) à l'aide d'un ou plusieurs attributs qualificatifs afin d'identifier un sous-ensemble ou un objet cible unique.
4. **Pourquoi un diagramme d'objets montrant une `Commande` liée à deux `Client` est-il invalide si l'association est `Client 1 — * Commande` ?**
   * *Réponse :* Parce que la multiplicité `1` côté `Client` impose qu'une commande soit passée par exactement un seul client.
