# Correction TD2 : Modélisation UML — Cas d'Utilisation, Classes et Objets (Ex. 1 à 7)

> **Matière :** [[ICT301]] | **Professeur :** Valéry MONTHE | **Type :** Travaux Dirigés Corrigés

---

## ⛽ Exercice 1 : Identification des acteurs (Station-service)

1. **Qui est l'acteur du système : le client, le pistolet ou la gâchette ?**
   * **L'acteur est le Client.** Le pistolet et la gâchette sont des **composants matériels internes** du système (la pompe), pas des entités externes.
2. **Jojo (pompiste) se sert de l'essence pour sa voiture. Doit-on définir un nouvel acteur ?**
   * **Non.** Un acteur représente un **rôle**, pas une personne physique. Quand Jojo prend de l'essence pour sa voiture, il joue exactement le même rôle que n'importe quel **Client**. On ne crée donc pas d'acteur `Jojo`.
3. **Jojo vient avec son camion-citerne remplir les cuves. Est-il un nouvel acteur ?**
   * **Oui.** Ici, il interagit avec le système pour une autre fonction (remplir les cuves). Il joue un nouveau rôle : l'acteur **Pompiste** (ou *Livreur*).
4. **Certains pompistes sont aussi réparateurs (opérations de maintenance). Comment modéliser cela ?**
   * Par une relation de **généralisation entre acteurs** : `Réparateur` **hérite** de `Pompiste` (flèche triangulaire vide de `Réparateur` vers `Pompiste`). Ainsi, le `Réparateur` a accès aux cas d'utilisation du `Pompiste` (remplir cuves) **plus** ses propres cas (maintenance).

---

## 🛒 Exercice 2 : Diagramme de cas d'utilisation — Caisse enregistreuse

### Acteurs identifiés
* **Acteurs principaux :** `Caissier`, `Responsable du magasin` (initialisation), `Client` (présente articles/coupons, choisit paiement, reçoit ticket — souvent modélisé comme acteur secondaire ou principal selon qu'il interagit directement, ici le `Caissier` opère la caisse).
* **Acteurs secondaires (systèmes externes) :** `Centre d'autorisation multi-banques`, `Système de gestion des stocks`.
*(Note : Le terminal bancaire fait partie de la caisse, il n'est donc pas un acteur externe.)*

### Cas d'utilisation et relations
* `Initialiser les caisses` (relié à `Responsable du magasin`).
* `Enregistrer une vente` (relié à `Caissier` et au système externe `Système de gestion des stocks`).
  * **`<<include>>`** `Enregistrer les articles` (obligatoire).
  * **`<<include>>`** `Effectuer le paiement` (obligatoire).
  * **`<<extend>>`** `Appliquer coupons de réduction` *(optionnel, avant le paiement)*.
* **Généralisation** de `Effectuer le paiement` en 3 cas spécialisés :
  * `Payer en liquide`
  * `Payer par chèque`
  * `Payer par carte de crédit` (relié à l'acteur secondaire `Centre d'autorisation multi-banques`).

```mermaid
flowchart LR
    RESP(["👤 Responsable"]) --- INIT(["Initialiser les caisses"])
    CAIS(["👤 Caissier"]) --- VENTE(["Enregistrer une vente"])
    VENTE -.->|"&lt;&lt;include&gt;&gt;"| ART(["Enregistrer les articles"])
    VENTE -.->|"&lt;&lt;include&gt;&gt;"| PAY(["Effectuer le paiement"])
    COUP(["Appliquer coupons"]) -.->|"&lt;&lt;extend&gt;&gt;"| VENTE
    VENTE --- STOCK(["🖥️ Gestion des stocks"])

    LIQ(["Payer en liquide"]) --> PAY
    CHQ(["Payer par chèque"]) --> PAY
    CB(["Payer par carte"]) --> PAY
    CB --- BANQ(["🖥️ Centre autorisation"])
```

---

## 📐 Exercice 3 : Relations entre classes (4 énoncés)

1. **Tout écrivain a écrit au moins une œuvre :**
   `Ecrivain` `1..*` —— `écrit` —— `1..*` `Oeuvre` *(un écrivain a écrit au moins 1 œuvre ; une œuvre est écrite par au moins 1 écrivain)*.
2. **Personnes associées à des universités en tant qu'étudiants ou professeurs :**
   Deux associations distinctes entre `Personne` (`*`) et `Universite` (`*`) : une avec le rôle `étudiant`, l'autre avec le rôle `professeur`.
3. **Rectangle et deux sommets (Points) :**
   Composition `Rectangle` `1` $\blacklozenge$—— `2` `Point`. Méthodes de `Rectangle` : `+Rectangle(p1: Point, p2: Point)`, `+surface(): float`, `+perimetre(): float`, `+translater(dx: float, dy: float): void`.
4. **Cinémas, Salles, Films et Projections :**
   * Composition : `Cinema` `1` $\blacklozenge$—— `1..*` `Salle`.
   * Association `Salle` `*` —— `*` `Film` avec une **classe d'association** `Projection` contenant l'attribut `heure : Time`.

---

## 🎓 Exercice 4 : Gestion académique (Héritage & Interfaces)

1. **Étudiants et enseignants sont deux sortes d'individu :**
   Classe mère `Individu` (abstraite ou concrète, attributs `-nom: String`, `-prenom: String`). `Etudiant` et `Enseignant` héritent de `Individu`.
2. **Un assistant est un étudiant qui assure des enseignements :**
   `Assistant` hérite d'`Etudiant` **et** d'`Enseignant` (héritage multiple en UML), ou bien `Assistant` hérite d'`Etudiant` et implémente une interface `<<interface>> Enseignement` (avec `+calculerSalaire(): float`) également implémentée par `Enseignant` *(solution la plus propre en Java/POO)*.
3. **Inscriptions et salaires :**
   * Dans `Etudiant` (hérité par `Assistant`) : `+sinscrire(): void`, `+modifierInscription(): void`.
   * Dans `Enseignant` et `Assistant` : `+calculerSalaire(): float`.

---

## 🌐 Exercice 5 : Modélisation d'un réseau informatique

### 1. Diagramme de classes
* Classe abstraite **`Noeud`** : `-nom: String`, association réflexive `0..1` $\rightarrow$ `suivant 0..1` (`Noeud`).
  * `+envoyer(p: Paquet): void` *(concret, identique pour tous les nœuds)*.
  * `+recevoir(p: Paquet): void` *(méthode **abstraite**, redéfinie selon le type de nœud)*.
* 3 sous-classes héritant de `Noeud` :
  * **`StationTravail`** : `+recevoir(p: Paquet): void`
  * **`Imprimante`** : `+recevoir(p: Paquet): void`, `+imprimer(p: Paquet): void`
  * **`Serveur`** : `+recevoir(p: Paquet): void`, `+sauvegarder(p: Paquet): void`
* Classe **`Paquet`** : `-contenu: String`, avec associations vers `Noeud` : `origine (1)` et `destinataire (1)`.
* Classe **`Reseau`** : agrégation/composition de `1..*` `Noeud` et `Canal` (reliant les nœuds).

### 2. Diagramme d'objets (Exemple d'instance)
* `s1 : StationTravail` (`nom="PC1"`) $\xrightarrow{\text{suivant}}$ `imp1 : Imprimante` (`nom="HP-Laser"`) $\xrightarrow{\text{suivant}}$ `srv1 : Serveur` (`nom="Srv-Fichiers"`).
* `pkt1 : Paquet` (`contenu="Rapport.pdf"`, `origine=s1`, `destinataire=imp1`).

---

## 🏨 Exercice 6 : Gestion d'un hôtel

### 1. Diagramme de classes
* **`Hotel`** : `-adresse: String`, `-nbPieces: int`, `-categorie: String`.
  * Composition `1` $\blacklozenge$—— `2..*` **`Chambre`** *(« au moins deux chambres »)*.
  * Association `1` —— `1` **`Personne`** (rôle `directeur` — *« impérativement dirigé par un directeur »*).
  * Association `1` —— `0..*` **`Adulte`** (rôle `employé` — *car faire travailler des enfants est interdit !*).
  * Association `0..1` —— `*` **`Personne`** (rôle `héberge`).
  * Méthode : `+calculerChiffreAffaires(d1: Date, d2: Date): float`.
* **`Chambre`** : `-nbLits: int`, `-prix: float`, `-numero: int`.
  * Composition `1` $\blacklozenge$—— `1` **`SalleEau`** (ou attribut/spécialisation `Douche` / `Baignoire`).
  * Méthode : `+calculerLoyer(date: Date): float` *(retourne `0` si inoccupée, sinon `prix`)*.
* **`Personne`** : `-nom: String`, `-prenom: String`. Deux sous-classes : **`Enfant`** et **`Adulte`**.
* **Classe d'association `Occupation`** entre `Chambre` (`*`) et `Personne` (`*`) avec attribut `-date: Date` *(permet de savoir qui occupe quelle chambre à quelle date)*.

### 2. Diagramme d'objets (Exemple)
* `h1 : Hotel` (`adresse="Yaoundé Centre"`, `nbPieces=20`, `categorie="4 étoiles"`) composé de `ch101 : Chambre` (`numero=101`, `prix=35000`, `nbLits=2`) et `ch102 : Chambre` (`numero=102`, `prix=25000`, `nbLits=1`).
* `dir : Adulte` (`nom="Kamga"`, `prenom="Paul"`) lié en tant que `directeur` de `h1`.
* `occ1 : Personne` lié à `ch101` via `Occupation` (`date=14/12/2026`).

---

## 🔗 Exercice 7 : Retrouver le diagramme de classes depuis le diagramme d'objets

Sur le schéma du TD2 :
* On observe 1 instance `l1 : Liste` et 4 instances `p1, p2, p3, p4 : Element`.
* `l1` a deux liens unidirectionnels/nommés : `premier` (vers `p1`) et `dernier` (vers `p4`).
* Chaque `Element` est relié à un autre `Element` par un lien `suivant` (`p1 -> p2 -> p4 -> p3` ou en chaîne).

**Diagramme de classes correspondant :**
* Deux classes : **`Liste`** et **`Element`**.
* Entre `Liste` et `Element`, **deux associations** :
  1. `Liste` (`0..1`) —— `premier` (`0..1`) `Element`
  2. `Liste` (`0..1`) —— `dernier` (`0..1`) `Element`
  *(+ éventuellement une composition/agrégation `Liste` `1` $\diamond$—— `*` `Element`)*.
* Sur `Element`, une **association réflexive** :
  * `Element` (`0..1`) —— `suivant` (`0..1`) `Element`.
