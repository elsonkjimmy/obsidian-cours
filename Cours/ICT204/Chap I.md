
# ICT 204 — Introduction aux Systèmes d'Exploitation Linux

> **Module :** ICT 204  
> **Chapitre :** I — Introduction aux OS Linux  
> **Tags :** #linux #os #distributions #paquets #ict204

---

## Table des matières

- [[#I. Quelques distributions Linux]]
    - [[#a. Debian]]
    - [[#b. Ubuntu]]
    - [[#c. Red Hat]]
- [[#II. Obtenir de l'aide sur Linux]]
    - [[#1. Le paramètre --help]]
    - [[#2. La commande man]]
- [[#III. Les gestionnaires de paquets]]
    - [[#A. Red Hat Package Manager (RPM)]]
        - [[#a. Notion de package]]
        - [[#b. Le gestionnaire RPM]]
        - [[#c. Installation, mise à jour et suppression]]
        - [[#d. Requêtes RPM]]
    - [[#B. Le gestionnaire YUM]]

---

## I. Quelques distributions Linux

### a. Debian

> Fondée en **1993** par **Ian Murdock**

Debian a longtemps été la seule distribution composée uniquement de logiciels **libres et open source**.

#### ✅ Avantages

- Nombre gigantesque de packages (plusieurs milliers)
- Gestionnaire de paquets **APT** (Advanced Package Tool) très pratique et performant
- Distribution **100% open source**
- **Stabilité** excellente pour un environnement de production

#### ❌ Inconvénients

- Packages souvent **anciens**, mis à jour de façon irrégulière
- Risques liés à la **multiplication des paquets** et des dépendances
- Installation et configuration relativement **complexes**

> [!note] Remarque Ces inconvénients ne sont pas forcément des défauts selon le contexte d'utilisation.

---

### b. Ubuntu

> Fondée en **2005** par **Mark Shuttleworth** (sud-africain)  
> Budget initial : **10 millions de dollars**

Ubuntu est une distribution idéale pour les informaticiens, ingénieurs et administrateurs réseaux. Elle est née de la volonté d'améliorer Debian et de corriger ses inconvénients.

#### ✅ Avantages

- Distribution **dérivée de Debian**
- **Compatible** avec les packages Debian
- Système d'installation **très simple**
- Mises à jour **régulières**
- Environnement graphique **agréable**

---

### c. Red Hat

> Fondée en **1995** par **Robert Young** et **Marc Ewing**

En **2003**, la version **9.0** est la dernière destinée officiellement au grand public. Les versions suivantes ont été confiées au projet communautaire **Fedora**. Red Hat se concentre désormais sur le monde de l'entreprise avec ses distributions commerciales appelées **Red Hat Enterprise Linux (RHEL)**.

#### ✅ Caractéristiques

- Versions professionnelles destinées aux **entreprises**
- Solutions couvrant les postes de travail jusqu'aux **grands serveurs**
- Nombreuses **architectures matérielles** supportées
- **Support commercial** inclus
- Mises à jour régulières et garanties

---

## II. Obtenir de l'aide sur Linux

Il n'est pas possible de mémoriser tous les paramètres et arguments de chaque commande. Linux propose au moins **deux mécanismes** pour obtenir de l'aide.

### 1. Le paramètre `--help`

La plupart du temps, le paramètre `--help` affiche l'aide incluse directement dans le programme.

```bash
date --help
```

> [!warning] Commandes internes Les commandes internes n'acceptent pas `--help`. Pour elles, l'interpréteur de commandes propose la commande `help`.
> 
> - **Seule** → affiche la liste de toutes les commandes internes
> - **Avec un nom de commande** → affiche l'aide de cette commande précise

```bash
# Lister les commandes internes
help

# Aide d'une commande interne spécifique
help cd
```

---

### 2. La commande `man`

Quand les mécanismes précédents sont insuffisants, l'aide se trouve dans le **manuel UNIX**, accessible via la commande `man`, quel que soit le shell utilisé.

```bash
man <nom_de_la_commande>

# Exemple
man ls
```

#### Structure d'une page de manuel

|Section|Contenu|
|---|---|
|**NAME**|Nom et rôle de la commande|
|**SYNOPSIS**|Syntaxe générale, paramètres et arguments acceptés|
|**DESCRIPTION**|Mode d'emploi détaillé du fonctionnement de la commande|
|**OPTIONS**|Description détaillée de chaque paramètre possible|
|**EXAMPLES**|Exemples concrets d'utilisation _(si présents)_|

> [!tip] Astuce Toutes les sections ne sont pas forcément présentes dans chaque page de manuel.

---

## III. Les gestionnaires de paquets

### A. Red Hat Package Manager (RPM)

#### a. Notion de package

Contrairement à d'autres systèmes d'exploitation, il est rare sur Linux d'avoir un programme d'installation interactif. Certains éditeurs proposent des scripts d'installation qui se contentent souvent de **décompresser et désarchiver** les fichiers.

Les deux formats de packages principaux sous Linux sont :

|Distribution|Format de package|
|---|---|
|**Red Hat**, Fedora, Mandriva|**RPM**|
|**Debian**, Ubuntu, Deepin|**DPKG**|

---

#### b. Le gestionnaire RPM

Le gestionnaire **RPM (Red Hat Package Manager)** a été inventé par Red Hat puis adopté massivement par d'autres distributions. Il simplifie fortement :

- La **distribution** de logiciels
- L'**installation** de logiciels
- La **mise à jour** de logiciels
- La **suppression** de logiciels

Il se base sur des commandes en ligne.

---

#### c. Installation, mise à jour et suppression

```bash
# Installer un package
rpm -i package.rpm

# Installer avec affichage détaillé et barre de progression
rpm -ivh package.rpm

# Mettre à jour un package
rpm -U package.rpm

# Supprimer un package
rpm -e package
```

|Option|Signification|
|---|---|
|`-i`|Install|
|`-U`|Upgrade (installe ou met à jour)|
|`-e`|Erase (supprimer)|
|`-v`|Verbose (affichage détaillé)|
|`-h`|Hash (affiche une barre de progression)|

---

#### d. Requêtes RPM

La base de données RPM peut être interrogée rapidement avec l'option `-q` suivie de sous-options :

```bash
rpm -q [option] [package]
```

|Option|Description|
|---|---|
|`-qa`|Liste **tous** les packages installés|
|`-qi`|Informations générales sur un package|
|`-ql`|Liste des fichiers d'un package|
|`-qf <fichier>`|Identifie à quel package appartient un fichier|

```bash
# Exemples
rpm -qa                  # Lister tous les packages installés
rpm -qi bash             # Infos sur le package "bash"
rpm -ql bash             # Fichiers installés par "bash"
rpm -qf /bin/ls          # Quel package a installé /bin/ls ?
```

---

### B. Le gestionnaire YUM

**YUM (Yellowdog Updater Modified)** est un gestionnaire de paquets de niveau supérieur qui s'appuie sur RPM. Il résout automatiquement les **dépendances** entre paquets, contrairement à RPM seul.

```bash
# Installer un package
yum install <package>

# Mettre à jour un package
yum update <package>

# Mettre à jour tous les packages
yum update

# Supprimer un package
yum remove <package>

# Rechercher un package
yum search <mot-clé>

# Informations sur un package
yum info <package>
```

#### 🚀 Fonctions avancées de YUM

Pour aller plus loin avec YUM, voici des commandes essentielles pour un administrateur :

| Commande | Description |
| --- | --- |
| `yum provides <fichier>` | Trouve quel package contient un fichier spécifique (équivalent de `rpm -qf`) |
| `yum history` | Affiche l'historique de toutes les transactions (installations, suppressions) |
| `yum history undo <ID>` | Annule une transaction spécifique (très utile pour revenir en arrière) |
| `yum clean all` | Supprime tous les fichiers temporaires et les caches de YUM |
| `yum check-update` | Vérifie si des mises à jour sont disponibles sans les installer |

#### 📂 Gestion des dépôts (Repositories)

YUM ne "connaît" pas les logiciels par magie. Il consulte des **dépôts** (serveurs distants).
- Les fichiers de configuration des dépôts se trouvent dans : `/etc/yum.repos.d/`
- Ils finissent par l'extension `.repo`.

#### 📦 Les Groupes de paquets

YUM permet d'installer des ensembles de logiciels thématiques d'un seul coup.
- `yum grouplist` : Liste les groupes disponibles (ex: "Serveur Web", "Outils de développement").
- `yum groupinstall "Nom du Groupe"` : Installe tous les paquets du groupe.

> [!note] Remarque Sous les distributions modernes (RHEL 8+, Fedora), **YUM** a été remplacé par **DNF** (Dandified YUM), qui est plus rapide et plus fiable, mais la syntaxe des commandes reste identique.

---
---

### C. Le gestionnaire DPKG

DPKG est le gestionnaire de paquets de base des distributions **Debian** et ses dérivées (Ubuntu, Deepin, etc.). Il est chargé de la gestion des paquets au format `.deb`.

**Commandes principales :**

| Commande | Description |
|---|---|
| `dpkg -i paquet.deb` | Installer un package |
| `dpkg -r paquet` | Supprimer un package |
| `dpkg -L paquet` | Lister les fichiers installés par un package |
| `dpkg -l` | Lister tous les packages installés |

```bash
# Exemple d'installation
dpkg -i mysql.deb
```

> [!note] L'outil **Alien**
> `alien` permet de convertir un package RPM en DPKG et vice versa.
> ```bash
> alien -d nom-paquet    # Convertir RPM → DEB
> alien -r nom-paquet    # Convertir DEB → RPM
> ```

---

### D. Le gestionnaire APT

**APT (Advanced Package Tool)** est un gestionnaire de niveau supérieur qui s'appuie sur DPKG. Il résout automatiquement les **dépendances** entre paquets, contrairement à DPKG seul.

Les dépôts (sources de paquets) sont configurés dans :

**Commandes principales :**

|Commande|Description|
|---|---|
|`apt-get install paquet`|Installer un package|
|`apt-get remove paquet`|Supprimer un package|
|`apt-get update`|Mettre à jour la liste des paquets disponibles|
|`apt-get upgrade`|Mettre à jour tous les packages installés|
|`apt-cache search mot-clé`|Rechercher un package par mot-clé|
|`apt-cache show paquet`|Afficher les informations d'un package|

```bash
# Exemples
apt-cache search mysql
apt-get install mysql-server
```

> [!tip] APT vs DPKG
> 
> - **DPKG** installe un fichier `.deb` local mais ne gère pas les dépendances
> - **APT** télécharge automatiquement depuis les dépôts et résout toutes les dépendances


_Fin du Chapitre I_