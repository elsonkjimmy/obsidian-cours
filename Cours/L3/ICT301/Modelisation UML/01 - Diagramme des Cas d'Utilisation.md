# 01 - Diagramme des Cas d'Utilisation (Use Case)

> **Chapitre :** [[00 - Modelisation UML|Modélisation UML]] | **Matière :** [[ICT301]]

---

## 🎯 Objectifs et Utilisation

Le diagramme des cas d'utilisation est une technique permettant de **capturer les exigences fonctionnelles** d'un système du point de vue de l'utilisateur :
* Passer du flou du cahier des charges à des fonctionnalités exprimées dans le langage du domaine.
* Déterminer les **limites du système** (circonscrit par un rectangle) et **ce qu'il devra faire**.

> [!IMPORTANT]
> **Règle d'or :** Un diagramme de cas d'utilisation **ne représente pas le déroulement** interne d'un système. Il dit **ce qu'il fait** (ou fera), **sans dire comment** il le fait.

---

## 👤 Les Acteurs

Un **acteur** modélise un **rôle** joué par une entité externe (personne, matériel externe ou autre système) qui interagit avec le système :
* **Acteur principal :** Initie le cas d'utilisation par ses sollicitations pour obtenir un résultat observable (le cas lui rend service). **Un seul acteur principal par cas d'utilisation.**
* **Acteur secondaire :** Sollicité par le système au cours d'un scénario pour des informations complémentaires ou pour recevoir des notifications.
* **Représentation :** Un bonhomme (*stickman*) ou un rectangle stéréotypé `<<actor>>`.

### Relation entre acteurs
La **seule** relation possible entre acteurs est la **généralisation** (héritage).
* Si un acteur $A$ est une généralisation d'un acteur $B$ (ex. `Client` $\leftarrow$ `Directeur des ventes`), alors $B$ hérite de tous les cas d'utilisation accessibles à $A$, **mais l'inverse n'est pas vrai**.

---

## 🫧 Les Cas d'Utilisation et leurs Relations

Un **cas d'utilisation** (représenté par une ellipse) est une unité cohérente représentant une fonctionnalité visible de l'extérieur, réalisant un service de bout en bout. *(S'il n'est pas directement relié à un acteur, il est interne.)*

### Les 3 relations entre cas d'utilisation

| Relation | Stéréotype / Symbole | Signification |
| :--- | :--- | :--- |
| **Inclusion** | `<<include>>` (flèche pointillée de A vers B) | **Obligatoire :** Lorsque $A$ est sollicité, $B$ l'est obligatoirement comme une partie de $A$ ($A$ dépend de $B$). Ex. `Retirer de l'argent` `<<include>>` `S'authentifier`. |
| **Extension** | `<<extend>>` (flèche pointillée de A vers B) | **Optionnelle :** $A$ étend $B$ et peut être appelé au cours de $B$, souvent sous condition (note + *extension point*). Ex. `Vérifier solde` `<<extend>>` `Effectuer un virement` *(si montant > 20 €)*. |
| **Généralisation** | Flèche pleine à pointe triangulaire vide | **Spécialisation :** $B$ est un cas particulier de $A$. Ex. `Consulter depuis Internet` spécialise `Consulter comptes`. |

```mermaid
flowchart LR
    ACT(["👤 Internaute"])
    ACT --- RET(["Retirer de l'argent"])
    ACT --- VIR(["Effectuer un virement"])
    ACT --- CON(["Consulter comptes"])

    RET -.->|"&lt;&lt;include&gt;&gt;"| AUTH(["S'authentifier"])
    VIR -.->|"&lt;&lt;include&gt;&gt;"| AUTH
    CON -.->|"&lt;&lt;include&gt;&gt;"| AUTH
    VER(["Vérifier solde"]) -.->|"&lt;&lt;extend&gt;&gt;<br>[montant > 20€]"| VIR
    NET(["Consulter depuis Internet"]) -->|Généralisation| CON
```

---

## 📝 Description Textuelle des Cas d'Utilisation

Pour expliciter un diagramme de cas d'utilisation, on rédige une **fiche textuelle** en **2 parties** :

1. **Identification du cas :**
   * **Nom** (à l'infinitif, ex. *Réceptionner un colis*), **Objectif**, **Acteur principal**, **Acteurs secondaires**, **Dates** (création/mise à jour), **Responsable**, **Version**.
2. **Description du fonctionnement :**
   * **Pré-conditions** (état requis avant le démarrage).
   * **Scénario nominal** (déroulement normal étape par étape).
   * **Scénarios alternatifs** (embranchements valides ou erreurs gérées, ex. `2a`, `5a`, `5b`).
   * **Scénarios d'exception** (arrêts en échec).
   * **Post-conditions** (état garanti à la fin, succès ou échec).

### Exemple : « Retirer de l'argent au DAB »
* **Pré-conditions :** La caisse du DAB n'est pas vide ; la connexion avec le système d'autorisation est opérationnelle.
* **Scénario nominal (extrait) :** (1) Le porteur introduit sa carte $\rightarrow$ (2) Le DAB vérifie la carte $\rightarrow$ (3–5) Saisie et validation du code PIN $\rightarrow$ (6–7) Demande d'autorisation externe et accord $\rightarrow$ (8) Saisie du montant désiré.
* **Alternatives :** `2a` Carte non reconnue $\rightarrow$ éjection et échec. `5a` Code erroné (1re ou 2e fois) $\rightarrow$ message d'erreur et reprise à l'étape 5. `5b` Code erroné (3e fois) $\rightarrow$ confiscation de la carte et information du système d'autorisation.
* **Post-conditions :** La caisse contient moins de billets ; l'opération (succès ou échec) est archivée.

---

## ❓ Questions d'Auto-Évaluation (Flashcards)
1. **Quelle est la différence entre `<<include>>` et `<<extend>>` ?**
   * *Réponse :* `<<include>>` est obligatoire (le cas incluant dépend toujours du cas inclus), tandis que `<<extend>>` est optionnel et généralement soumis à une condition (extension point).
2. **Quelle est la seule relation autorisée entre deux acteurs en UML ?**
   * *Réponse :* La généralisation (héritage), qui permet à l'acteur spécialisé d'accéder à tous les cas d'utilisation de l'acteur général.
3. **Combien d'acteurs principaux peut-il y avoir pour un même cas d'utilisation ?**
   * *Réponse :* Un seul acteur principal par cas d'utilisation (celui qui l'initie et à qui le service est rendu), mais il peut y avoir plusieurs acteurs secondaires.
