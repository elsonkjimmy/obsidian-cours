# 00 - ICT301 : Modélisation UML (MOC)

> **Matière :** [[ICT301]] | **Professeur :** Valéry MONTHE | **Semestre :** S1 (2026-2027) | **Type :** Note Chapeau / Index (MOC)

---

## 💡 Qu'est-ce qu'UML ?

**UML** (*Unified Modelling Language* — Langage de modélisation unifié) est né en **1997** de l'unification de trois modélisations orientées objet : **OMT** (Rumbaugh), **BOOCH** et **OOSE** (Jacobson), puis adopté par l'**OMG** (*Object Management Group*).

UML est à la fois :
* **Une norme** internationale.
* **Un langage de modélisation objet** visuel.
* **Un support de communication** entre les acteurs d'un projet.

> [!WARNING]
> **UML n'est PAS une méthode !**
> $$\text{Méthode} = \text{langage(s)} + \text{démarche} + \text{outils}$$
> UML fournit le **langage**, mais **ne propose pas de démarche de modélisation** (contrairement à des méthodes comme RUP, Scrum, etc.).

---

## 🎯 Objectifs et Classification des Diagrammes UML

UML permet de modéliser un système selon deux grandes familles de vues :

```mermaid
flowchart TD
    UML["📐 Diagrammes UML"]
    UML --> STAT["🏛️ Vues Statiques (Structurelles)"]
    UML --> DYN["⚡ Vues Dynamiques (Comportementales)"]

    STAT --> S1["Cas d'utilisation (Use Case)<br>Limites & fonctions utilisateur"]
    STAT --> S2["Classes<br>Structure statique, associations"]
    STAT --> S3["Objets<br>Instances à un instant t"]
    STAT --> S4["Composants<br>Architecture logicielle"]
    STAT --> S5["Déploiement<br>Implantation physique & matériel"]

    DYN --> D1["États-Transitions<br>Cycle de vie d'un objet"]
    DYN --> D2["Activités<br>Flot de traitements / méthodes"]
    DYN --> D3["Interaction"]
    D3 --> D3a["Communication / Collaboration<br>Organisation structurelle des échanges"]
    D3 --> D3b["Séquence<br>Chronologie verticale des messages"]
```

---

## 📚 Navigation dans les fiches de cours

| Fiche | Titre & Thème | Points Clés abordés |
| :--- | :--- | :--- |
| **[[01 - Diagramme des Cas d'Utilisation\|01]]** | **Cas d'Utilisation (Use Case)** | Acteurs (principal/secondaire), `<<include>>`, `<<extend>>`, généralisation, description textuelle (DAB) |
| **[[02 - Diagramme de Classes et d'Objets\|02]]** | **Classes & Objets** | Visibilité (`+ # - ~`), attributs/méthodes, associations, qualification, agrégation/composition, Java, `<<instanceof>>` |
| **[[03 - Diagrammes Etats-Transitions et Activites\|03]]** | **États-Transitions & Activités** | Événements (signal, call, when, after), transitions externes/internes, points de choix, nœuds & partitions |
| **[[04 - Diagrammes d'Interaction (Sequence et Communication)\|04]]** | **Interaction : Séquence & Communication** | Lignes de vie, messages synchrone/asynchrone/`<<create>>`/`<<destroy>>`, fragments `alt`/`opt`/`loop`/`ref` |
| **[[05 - Diagrammes de Composants, Deploiement et Exercices Corriges\|05]]** | **Composants, Déploiement & Exercices** | `<<Component>>`, ports, interfaces, nœuds, artefacts `<<deploy>>`, exercices corrigés (Stock & Classes) |
