# 04 - Diagrammes d'Interaction (Séquence & Communication)

> **Chapitre :** [[00 - Modelisation UML|Modélisation UML]] | **Matière :** [[ICT301]]

---

## 🤝 Vue d'Ensemble des Diagrammes d'Interaction

Alors que le diagramme d'états-transitions se focalise sur **un seul objet**, les diagrammes d'interaction font intervenir une **collection d'objets qui coopèrent** pour réaliser une fonctionnalité (un cas d'utilisation ou une opération). Ils font le lien entre le **diagramme de cas d'utilisation** et le **diagramme de classes**.

Il existe deux types complémentaires de diagrammes d'interaction :
1. **Diagramme de communication (ou collaboration) :** Met l'accent sur l'**organisation structurelle** des objets qui échangent des messages (valide les associations du diagramme de classes).
2. **Diagramme de séquence :** Met l'accent sur la **chronologie** de l'envoi des messages (le temps s'écoule de **haut en bas**).

---

## 🔗 1. Diagramme de Communication (Collaboration)

* **Participants :** Rectangles contenant `[<nom_du_rôle>] : [<Nom_du_type>]` *(au moins un des deux doit être spécifié)*.
* **Connecteurs :** Traits pleins reliant les participants (support de transmission des messages).
* **Messages :** Ordonnés par un **numéro de séquence** hiérarchique (`1`, `1.1`, `1.2`, `3.1.1`…).
  $$\text{Syntaxe : } [\text{'['<cond>']'}] \; [\text{<séq> :}] \; [\text{<var> :=}] \; \text{<msg>}([\text{<par>}])$$
  * `<cond>` : condition booléenne entre crochets.
  * `<séq>` : numéro de séquence (envois et sous-envois séparés par des points).
  * `<var>` : valeur de retour mémorisée.
  * `<msg>(<par>)` : nom du message et paramètres optionnels.

---

## ⏱️ 2. Diagramme de Séquence

* **Ligne de vie :** Rectangle `[<rôle>] : [<Type>]` prolongé vers le bas par une ligne verticale pointillée (le temps s'écoule de haut en bas).
* **Types de messages :**
  * **Message asynchrone :** Trait plein à **extrémité ouverte** (`->`). N'attend pas de réponse et ne bloque pas l'émetteur (ex. signal).
  * **Message synchrone :** Trait plein à **extrémité pleine** (`->>`). L'émetteur reste bloqué le temps du traitement ; généralement suivi d'un **message de réponse** en pointillé (`-->>`).
  * **Création d'instance (`<<create>>`) :** Flèche pointant directement sur le sommet (rectangle) de la ligne de vie créée.
  * **Destruction d'instance (`<<destroy>>`) :** Flèche pointant sur une croix (`X`) marquant la fin de la ligne de vie.
* **Syntaxe des messages et réponses :**
  `[<attribut> =] message [: <valeur_de_retour>]` *(ex. `chercher("Tintin")` $\rightarrow$ `nombreLivres = chercher("Tintin") : 42`)*.

### Fragments d'Interaction Combinés
Un fragment combiné (rectangle avec un pentagone en haut à gauche contenant l'**opérateur d'interaction**, opérandes séparés par une ligne pointillée) structure les choix et boucles. Parmi les 12 opérateurs existants :

| Opérateur | Rôle et syntaxe |
| :--- | :--- |
| **`alt`** | **Alternative** (équivalent `if / else if / else` ou `switch`) : plusieurs opérandes avec conditions entre crochets (`[minée]`, `[numérotée]`, `[vide]`). Un seul opérande vrai est exécuté. |
| **`opt`** | **Option** (équivalent `if`) : 1 seul opérande exécuté uniquement si sa condition de garde est vraie. |
| **`loop`** | **Boucle** : `loop[(<minInt> [, <maxInt>])]` avec condition de garde sur la ligne de vie. Répétée au moins `minInt` fois puis tant que la garde est vraie (au plus `maxInt` fois). |
| **`break`** | **Rupture** : interrompt l'interaction englobante si la garde est vraie. |
| **`ref`** | **Référence** : permet de **réutiliser** un autre diagramme d'interaction (ex. `ref S'authentifier`, `ref Payer`). |

```mermaid
sequenceDiagram
    actor J as Joueur
    participant C as :Case
    participant V as voisines[i]:Case
    participant P as :Partie

    J->>+C: dévoiler()
    alt minée
        C->>P: perdre()
    else numérotée
        C->>P: testGagner()
    else vide
        loop i = voisines
            C->>V: decrouvrir()
        end
    end
    deactivate C
```

---

## ❓ Questions d'Auto-Évaluation (Flashcards)
1. **Quelle est la différence principale entre un diagramme de communication et un diagramme de séquence ?**
   * *Réponse :* Le diagramme de communication met l'accent sur l'organisation structurelle des objets et leurs connecteurs (ordre via numérotation `1.1`, `1.2`), tandis que le diagramme de séquence met l'accent sur la chronologie temporelle (axe vertical de haut en bas).
2. **Comment distingue-t-on graphiquement un message synchrone d'un message asynchrone dans un diagramme de séquence ?**
   * *Réponse :* Le message synchrone a une flèche à extrémité pleine (l'émetteur est bloqué en attendant la réponse en pointillé), alors que le message asynchrone a une flèche à extrémité ouverte (l'émetteur n'est pas bloqué).
3. **À quoi servent les opérateurs `alt`, `opt`, `loop` et `ref` dans les fragments combinés ?**
   * *Réponse :* `alt` modélise un choix multiple (`switch/if-else`), `opt` une exécution optionnelle (`if`), `loop` une boucle (`minInt..maxInt`) et `ref` la réutilisation d'une autre interaction.
