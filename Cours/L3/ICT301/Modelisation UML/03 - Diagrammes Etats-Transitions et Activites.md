# 03 - Diagrammes d'États-Transitions et d'Activités

> **Chapitre :** [[00 - Modelisation UML|Modélisation UML]] | **Matière :** [[ICT301]]

---

## 🔄 Le Diagramme d'États-Transitions (Automate à États Finis)

Il décrit le **comportement interne d'un objet** (d'une classe à comportement dynamique important) sous forme d'un automate à états finis : séquences d'états et d'actions au cours de son cycle de vie en réaction à des événements.

### Éléments de base
* **État :** Période dans la vie d'un objet pendant laquelle il attend un événement ou accomplit une activité (rectangle aux coins arrondis).
* **État initial & final :** Pseudo-états (disque plein pour l'état initial ; cercle entourant un disque plein pour l'état final).

### Les 4 Types d'Événements
Un événement se produit à un instant précis et est dépourvu de durée :
1. **Signal (`signal`) :** Communication asynchrone — `<nom_événement>([param : type; ...])`.
2. **Appel (`call`) :** Réception de l'appel d'une opération (méthode) déclarée dans la classe.
3. **Changement (`change`) :** Passage de faux à vrai d'une condition booléenne sur des attributs — `when (<condition_booléenne>)`.
4. **Temporel (`after` ou `when`) :** Écoulement du temps, relatif (`after(<durée>)` dès l'entrée dans l'état) ou absolu (`when(<date>)`).

### Transitions et Effets
* **Transition externe :** Modifie l'état actif.
  $$\text{Syntaxe : } [\text{<événement>}] \; [\, '\text{[}' \text{<garde>} \text{']}' \,] \; [\, \text{'/'} \text{<activité>} \,]$$
  *(Plusieurs transitions quittant un même état pour un même événement doivent avoir des conditions de garde différentes.)*
* **Transition d'achèvement :** Dépourvue d'événement déclencheur ; se déclenche automatiquement dès la fin de l'activité de l'état source (ex. sortie de l'état initial).
* **Transition interne :** Ne possède pas d'état cible (l'état actif reste le même), écrite dans un compartiment de l'état avec des déclencheurs prédéfinis :
  * `entry/` : exécutée à l'entrée de l'état.
  * `exit/` : exécutée à la sortie de l'état.
  * `do/` : commence dès que `entry` est terminée (pendant l'état).
  * `include/` : invoque un sous-diagramme d'états-transitions.
  * `on env/` : lors de la réception d'un événement au sein de l'état.
* **Points de choix :**
  * **Point de jonction** (petit cercle plein) : factorise plusieurs transitions entrantes et sortantes (sans déclencheurs d'événements en sortie).
  * **Point de décision** (losange) : 1 entrée et au moins 2 sorties, gardes évaluées dynamiquement au moment où le point est atteint.

```mermaid
stateDiagram-v2
    [*] --> Disponible
    Disponible --> Emprunté : [dateEmprunt > jour - delaiMax]
    Emprunté --> Non_rendu : [dateEmprunt <= jour - delaiMax]
    Non_rendu --> Disponible : retour / reinitialiserDate()
    Non_rendu --> [*]
```

---

## ⚙️ Le Diagramme d'Activités

Contrairement au diagramme d'états-transitions, le diagramme d'activités **n'est pas rattaché à une classe particulière** : il met l'accent sur les **traitements** (comportement d'une méthode ou déroulement d'un cas d'utilisation).

### Concepts utilisés
* **Action :** Plus petit traitement exprimable en UML (affectation, création d'objet, calcul arithmétique, émission/réception de signal).
* **Activité :** Séquencement organisé de nœuds reliés par des arcs (**transitions** automatiques dès que le nœud source est terminé).
* **3 familles de nœuds d'activité :**
  1. **Nœuds d'exécution :** nœud d'action (rectangle aux bords très arrondis).
  2. **Nœuds d'objets :** rectangle représentant un objet généré par une action et utilisé par une autre (ex. `Devis`, `Facture [émise]`).
  3. **Nœuds de contrôle :**
     * **Nœud initial** ($\bullet$) et **Nœud final d'activité** ($\odot$) / **Nœud final de flot** ($\otimes$).
     * **Nœud de décision / fusion** (losange $\diamond$) : branchements conditionnels (`[modifier]`, `[valider]`, `[annuler]`).
     * **Nœud de bifurcation (fork) / union (join)** (barre noire épaisse) : exécution parallèle de plusieurs branches et synchronisation.
* **Partitions (*couloirs d'activités* ou *lignes d'eau*) :** Lignes continues regroupant les nœuds par responsabilité (ex. `Client` | `Service comptable` | `Service livraison`). Les transitions peuvent traverser les frontières des partitions.

---

## ❓ Questions d'Auto-Évaluation (Flashcards)
1. **Quelle est la syntaxe complète d'une transition externe dans un diagramme d'états-transitions ?**
   * *Réponse :* `[<événement>] [<garde>] [/ <activité>]`.
2. **Quelle est la différence entre `entry/`, `do/` et `exit/` dans une transition interne ?**
   * *Réponse :* `entry/` s'exécute à l'entrée dans l'état, `do/` démarre juste après `entry` pendant que l'objet reste dans l'état, et `exit/` s'exécute à la sortie de l'état.
3. **Quelle est la différence majeure entre un diagramme d'états-transitions et un diagramme d'activités ?**
   * *Réponse :* Le diagramme d'états-transitions modélise le cycle de vie d'un objet (rattaché à une classe) en réaction à des événements, alors que le diagramme d'activités modélise un flot de traitements (indépendant d'une classe) en mettant l'accent sur les actions et le parallélisme.
4. **À quoi sert une barre noire épaisse (fork/join) dans un diagramme d'activités ?**
   * *Réponse :* À modéliser la bifurcation (lancement de plusieurs flots en parallèle) et l'union (synchronisation avant de poursuivre).
