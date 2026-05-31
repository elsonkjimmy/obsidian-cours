# ICT208 — Architecture des Ordinateurs
## Chapitre 1 : Étude des composants de l'ordinateur

> **Professeur :** LONTCHI | **Semestre 2** | 2025-2026

---

## 🎯 Objectifs du chapitre

À la fin de cette leçon, l'étudiant doit être capable de :
- Rappeler en quelques lignes l'historique des ordinateurs
- Étudier les composants de l'ordinateur *(cas du microprocesseur)*

---

## I — Historique

L'évolution des ordinateurs peut être subdivisée en **3 grandes époques** :

| Époque | Nom | Caractéristiques |
|--------|-----|-----------------|
| 1ère | Époque mécanique | Machines entièrement mécaniques |
| 2ème | Époque électro-mécanique | Machines analogiques et numériques |
| 3ème | Époque électronique | Apparition des générations de machines |

> C'est dans la **3ème époque** que l'on parle de générations de machines.

---

### Les générations de machines

#### 1ère génération — Tubes électroniques *(tubes à vide)*
- **Inconvénients :** encombrement, mauvaise fiabilité, grande consommation d'énergie

#### 2ème génération — Semi-conducteurs *(diodes, transistors...)*
- **Inconvénients :** coût élevé, performances limitées, excès de chaleur

#### 3ème génération — Circuits imprimés
- Miniaturisation des composants, meilleure fiabilité

#### 4ème génération — Microprocesseurs / Micro-informatique
- Apparition de la micro-informatique grand public

> **Conclusion :** L'apport d'une génération par rapport à la précédente
> est toujours **l'amélioration des performances**.

---

## II — Étude du microprocesseur

### Définition

Un **microprocesseur** est un circuit intégré complexe, caractérisé par
une très grande intégration et doté des facultés d'interprétation et
d'exécution des instructions d'un programme.

### Rôle

Il est chargé d'organiser les tâches précisées par le programme.
Il est conçu autour de **deux éléments principaux** :

| Élément | Rôle |
|---------|------|
| **Unité de commande** | Séquence et contrôle l'exécution des instructions |
| **Unité de traitement** | Associée à des registres, elle traite les données |

---

### A — L'unité de commande

*Aussi appelée : unité de contrôle*

Elle assure les fonctions suivantes :

1. **Séquencer** le déroulement des instructions
2. **Rechercher** en mémoire les instructions à exécuter
3. **Décoder** les instructions *(toute instruction est codée en binaire)*
4. **Exécuter** l'instruction décodée
5. **Préparer** l'instruction suivante
6. **Le compteur de programme** encore appelé *compteur ordinal*  (**CO**) , IL contieent l'adresse de la prochaine instruction 
7. Le registre de traitement , il contient 
### B — L'unité de traitement

C'est le **cœur du microprocesseur**. Elle regroupe les circuits qui
assurent les traitements nécessaires à l'exécution des instructions.

Elle est composée de **3 principales unités d'exécution** :

---

#### 1. UAL — Unité Arithmétique et Logique

C'est le composant qui effectue tous les **calculs** du processeur.

Elle est composée de circuits logiques tels que :
- Les **additionneurs** *(addition binaire)*
- Les **soustracteurs** *(soustraction binaire)*
- Les **comparateurs logiques** *(comparaison de valeurs)*

Ces circuits logiques ont pour rôle d'effectuer :

| Type d'opération | Exemples |
|-----------------|---------|
| **Opérations arithmétiques** | Addition, soustraction, multiplication, division |
| **Opérations logiques** | ET, OU, NON, XOR *(les portes logiques vues au chapitre 0 !)* |
| **Opérations de comparaison** | Égalité, supériorité, infériorité |

> 💡 **Lien avec le cours précédent :** Les circuits de l'UAL sont
> construits à partir des portes logiques étudiées au rappel 0 !

---

#### 2. UFP — Unité de calcul en Virgule Flottante
*(aussi appelée FPU — Floating Point Unit)*

Elle est spécialisée dans le **traitement des nombres décimaux**
*(nombres à virgule)*, que les processeurs représentent en virgule
flottante selon la norme IEEE 754.

Elle est utilisée notamment pour :
- Les calculs scientifiques
- Le rendu graphique 3D
- Le traitement audio et vidéo

---

#### 3. Les Registres

Ce sont de petites **mémoires internes** au microprocesseur, très
rapides, chargées de stocker temporairement les données en cours
de traitement.

| Type de registre | Rôle |
|-----------------|------|
| **Registre accumulateur** | Stocke les résultats intermédiaires de l'UAL |
| **Compteur ordinal (PC)** | Contient l'adresse de la prochaine instruction |
| **Registre d'instruction (RI)** | Contient l'instruction en cours d'exécution |
| **Registre d'état** | Indique l'état du processeur après une opération |

---

> ⚠️ **Note :** La suite de ce cours sera complétée à la prochaine
> séance. Penser à demander au professeur de reprendre à partir
> de l'unité de calcul en virgule flottante.

---

## 📚 À réviser — Chapitre 1 complet

- [ ] Connaître les 3 époques et les 4 générations
- [ ] Définir le microprocesseur
- [ ] Distinguer unité de commande et unité de traitement
- [ ] Citer les 3 unités d'exécution de l'unité de traitement
- [ ] Expliquer le rôle de l'UAL et ses types d'opérations
- [ ] Comprendre le rôle des registres

## 🔗 Liens
[[ICT208]] | [[ICT208-Chapitre1]]
---

## 📚 À réviser
- [ ] Connaître les 3 époques et les 4 générations par cœur
- [ ] Savoir définir un microprocesseur
- [ ] Distinguer unité de commande et unité de traitement
- [ ] Comprendre le cycle : chercher → décoder → exécuter

## 🔗 Liens
[[ICT208]]