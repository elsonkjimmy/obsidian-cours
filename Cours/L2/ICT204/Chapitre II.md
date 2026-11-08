# ICT 204 — Chapitre 3 : Les Systèmes d'Exploitation

> **Tags :** #ict204 #os #systemes #classification

---

## I. Définition

Le système d'exploitation est le logiciel de base qui permet :

- De faire fonctionner un ordinateur
- De servir d'intermédiaire entre l'utilisateur et la machine
- De gérer les ressources matérielles et logicielles du PC

---

## II. Classification des systèmes d'exploitation

La classification repose sur plusieurs critères :

- Le nombre d'utilisateurs
- Le nombre de tâches
- La localisation

---

### A. Selon le nombre d'utilisateurs

#### 🔹 Systèmes mono-utilisateur

Permet à **un seul utilisateur** d'accéder aux ressources du PC à un instant donné.

**Caractéristiques :**
- Un seul utilisateur à la fois
- Gestion simplifiée
- Sécurité limitée

#### 🔹 Systèmes multi-utilisateurs

Permet à **plusieurs utilisateurs** d'utiliser les ressources du même PC simultanément.

**Caractéristiques :**
- Gestion des comptes utilisateurs
- Partage des ressources
- Protection des données

> **Exemples :** Windows Server, Linux Server, Windows 10

---

### B. Selon le nombre de tâches

#### 🔹 Systèmes mono-tâche

Exécute **un seul programme** à la fois.

> **Exemple :** MS-DOS

#### 🔹 Systèmes multi-tâches

Exécute **plusieurs programmes simultanément**. Il en existe deux types :

| Type                        | Fonctionnement                                                                |
| --------------------------- | ----------------------------------------------------------------------------- |
| **Multi-tâches coopératif** | Ce sont les programmes eux-mêmes qui libèrent le processeur                   |
| **Multi-tâches préemptif**  | C'est le système d'exploitation qui contrôle et gère le partage du processeur |



---

## Chapitre : Notion de Processus

### I. Définition d'un processus

Un **processus** est un programme en cours d'exécution.

**Différence entre un programme et un processus :**

| | Programme | Processus |
|---|---|---|
| **Nature** | Entité passive, statique | Entité active, dynamique |
| **Localisation** | Sur le disque | Exécuté en RAM |
| **Définition** | Ensemble d'instructions | Programme en fonctionnement |

---

### II. Caractéristiques d'un processus

Chaque processus possède :

- Un identifiant appelé **PID** (Process Identifier)
- Un **état** : prêt à l'exécution, bloqué ou terminé
- Une **priorité** : indique l'importance d'un processus par rapport aux autres
- Un **espace mémoire** : chaque processus dispose de sa propre mémoire
- Des **ressources** : fichiers, périphériques, etc., qui lui sont alloués

---

### III. Structure d'un processus

Un processus est constitué de plusieurs parties :

- **Le segment de code** : contient les instructions du programme
- **Le segment de données** : contient les variables globales et statiques
- **La pile (stack)** : contient les variables locales et les adresses de retour
- **Le tas (heap)** : zone de mémoire allouée dynamiquement durant l'exécution
- **Les registres CPU** : contiennent les valeurs en cours de traitement par le processeur
- **Le compteur ordinal (Program Counter)** : indique l'adresse de la prochaine instruction à exécuter

---

### IV. Les états d'un processus

| État | Description |
|---|---|
| **Nouveau (New)** | Le processus vient d'être créé |
| **Prêt (Ready)** | Le processus attend que le processeur soit disponible |
| **En exécution (Running)** | Le processus est en cours de traitement par le CPU |
| **Bloqué (Waiting)** | Le processus attend une ressource (E/S, par exemple) |
| **Terminé (Terminated)** | Le processus a achevé son exécution |

---

### V. Étude du PCB (Process Control Block)

Le **PCB** (Process Control Block) est une structure de données utilisée par le système d'exploitation pour gérer un processus. Chaque processus possède son propre PCB.

**Le PCB contient :**

- L'**ID** du processus (PID)
- L'**état** du processus
- La **priorité**
- Les **registres CPU**
- L'**adresse mémoire** utilisée
- Les **informations d'entrées/sorties**

#### 🔹 Rôle du PCB

- Permet la **gestion des processus**
- Permet le **changement de contexte** (context switch)
- Permet l'**ordonnancement** (scheduling) des processus
