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