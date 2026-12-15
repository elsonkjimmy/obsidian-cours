# 05 - Diagrammes de Composants, Déploiement et Exercices Corrigés

> **Chapitre :** [[00 - Modelisation UML|Modélisation UML]] | **Matière :** [[ICT301]]

---

## 🧩 Le Diagramme de Composants

La classe a une granularité trop faible et des connexions figées pour représenter l'architecture globale et la réutilisation. Le **diagramme de composants** représente l'**architecture logicielle du système** et l'intégration de briques tierces (EJB, .Net, WSDL, etc.).

### Concepts clés
1. **Composant (`<<Component>>`) :** Unité logicielle autonome dont le comportement interne (réalisé par des classes) est **totalement masqué** : seules ses interfaces sont visibles.
2. **Port :** Point de connexion entre un composant et son environnement (petit carré à cheval sur la bordure du composant), généralement associé à une interface.
3. **Interface :** Services fournis (**interface offerte**, `<<realize>>` / symbole « sucette ») ou attendus (**interface requise**, `<<use>>` / symbole « demi-cercle ») par le composant.
4. **Délégation (`<<delegate>>`) :** Connecte un port externe d'un composant composite vers un port interne d'un sous-composant (ex. `SystèmeVoyage` délègue vers `Programmateur` et `GUIVoyage`).

---

## 🖥️ Le Diagramme de Déploiement

Il décrit la **disposition physique des ressources matérielles** du système, la **répartition des composants/artefacts logiciels** sur ces matériels et leurs connexions.

* **Nœud :** Ressource matérielle ou d'exécution représentée par un **cube** (peut contenir des attributs : mémoire, CPU…).
  * Affectation d'un composant à un nœud : soit par imbrication dans le cube, soit par une dépendance `<<support>>` du composant vers le nœud.
* **Artefact (`<<artifact>>`) :** Élément concret du monde réel (exécutable `.jar`, document, script, tables BDD).
  * Déploiement sur un nœud : dépendance stéréotypée **`<<deploy>>`** de l'artefact vers le nœud (ou inclusion directe dans le cube).

```mermaid
flowchart LR
    A1["📄 &lt;&lt;artifact&gt;&gt;<br>Order.jar"] -.->|"&lt;&lt;deploy&gt;&gt;"| N1["🖥️ AppServer"]
    A2["📄 &lt;&lt;artifact&gt;&gt;<br>RequestHandler.jar"] -.->|"&lt;&lt;deploy&gt;&gt;"| N1
    N1 ---|"*"| N2["🗄️ DBServer (1)"]
```

---

## 📝 Exercices d'Application Corrigés (Slides 120–121)

### Exercice 1 : Cas d'Utilisation — Gestion de Stock d'un Magasin
**Énoncé :** Un commerçant dispose d'un système de gestion de stock :
1. Édition de la fiche d'un fournisseur.
2. Ajout d'un nouvel article, qui nécessite d'abord l'édition de la fiche fournisseur ; si le fournisseur n'existe pas, on peut alors le créer.
3. Édition de l'inventaire : depuis cet écran, on peut imprimer l'inventaire, effacer un article ou éditer la fiche d'un article.

**Correction :**
* **Acteur principal :** `Commerçant`.
* **Relations :**
  * `Ajouter un nouvel article` **`<<include>>`** `Éditer fiche fournisseur` *(obligatoire)*.
  * `Créer un fournisseur` **`<<extend>>`** `Éditer fiche fournisseur` *(optionnel, condition : si le fournisseur n'existe pas)*.
  * `Imprimer l'inventaire`, `Effacer un article` et `Éditer la fiche d'un article` **`<<extend>>`** `Éditer l'inventaire` *(actions optionnelles déclenchées depuis l'écran d'inventaire)*.

```mermaid
flowchart LR
    C(["👤 Commerçant"])
    C --- EF(["Éditer fiche fournisseur"])
    C --- AA(["Ajouter nouvel article"])
    C --- EI(["Éditer l'inventaire"])

    AA -.->|"&lt;&lt;include&gt;&gt;"| EF
    CF(["Créer fournisseur"]) -.->|"&lt;&lt;extend&gt;&gt;<br>[fournisseur inexistant]"| EF
    IMP(["Imprimer inventaire"]) -.->|"&lt;&lt;extend&gt;&gt;"| EI
    EFF(["Effacer un article"]) -.->|"&lt;&lt;extend&gt;&gt;"| EI
    EA(["Éditer fiche article"]) -.->|"&lt;&lt;extend&gt;&gt;"| EI
```

---

### Exercice 2 : Diagrammes de Classes (4 Énoncés)

**1. Tout écrivain a écrit au moins une œuvre.**
```mermaid
classDiagram
    class Ecrivain {
        +nom : String
    }
    class Oeuvre {
        +titre : String
    }
    Ecrivain "1..*" -- "1..*" Oeuvre : écrit >
```
*(Un écrivain écrit `1..*` œuvres ; une œuvre est écrite par `1..*` écrivains).*

**2. Les personnes peuvent être associées à des universités en tant qu'étudiants aussi bien qu'en tant que professeurs.**
```mermaid
classDiagram
    class Personne {
        +nom : String
    }
    class Universite {
        +nom : String
    }
    Personne "*" -- "*" Universite : étudie dans (rôle étudiant)
    Personne "*" -- "*" Universite : enseigne dans (rôle professeur)
```
*(Deux associations distinctes entre `Personne` et `Universite`, chacune portant un rôle : `étudiant` et `professeur`).*

**3. Un rectangle a deux sommets qui sont des points. On construit un rectangle à partir des coordonnées de deux points. Il est possible de calculer sa surface et son périmètre, ou encore de le translater.**
```mermaid
classDiagram
    class Point {
        -x : float
        -y : float
    }
    class Rectangle {
        +Rectangle(p1: Point, p2: Point)
        +surface() : float
        +perimetre() : float
        +translater(dx: float, dy: float) : void
    }
    Rectangle "1" *-- "2" Point : sommets
```
*(Composition forte entre `Rectangle` et ses 2 `Point` sommets).*

**4. Les cinémas sont composés de plusieurs salles. Les films sont projetés dans des salles. Les projections correspondantes ont lieu chacune à une heure déterminée.**
```mermaid
classDiagram
    class Cinema {
        +nom : String
    }
    class Salle {
        +numero : int
        +capacite : int
    }
    class Film {
        +titre : String
        +duree : int
    }
    class Projection {
        +heure : Time
    }
    Cinema "1" *-- "1..*" Salle : compose
    Salle "*" -- "*" Film : projette
    Projection .. (Salle, Film)
```
*(Composition `Cinema` $\blacklozenge$ `Salle` ; `Projection` est une **classe d'association** entre `Salle` et `Film` portant l'attribut `heure`).*

---

## ❓ Questions d'Auto-Évaluation (Flashcards)
1. **Quelle est la différence entre un diagramme de composants et un diagramme de déploiement ?**
   * *Réponse :* Le diagramme de composants modélise l'architecture logicielle (composants, ports, interfaces fournies/requises), tandis que le diagramme de déploiement modélise l'architecture physique (nœuds matériels, connexions et déploiement des artefacts logiciels).
2. **Comment représente-t-on le déploiement d'un artefact sur un nœud ?**
   * *Réponse :* Par une flèche de dépendance discontinue stéréotypée `<<deploy>>` partant de l'artefact vers le nœud (ou en plaçant directement l'artefact à l'intérieur du cube du nœud).
3. **Dans le diagramme de composants, que représentent les symboles « sucette » et « demi-cercle » ?**
   * *Réponse :* La « sucette » (cercle plein ou vide relié par un trait) représente une interface **fournie** (`<<realize>>`), et le « demi-cercle » (prise) représente une interface **requise** (`<<use>>`).
