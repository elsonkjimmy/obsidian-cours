# ICT208 — Architecture des Ordinateurs
## Chapitre 2 : Notion d'instruction

> **Professeur :** LONTCHI | **Semestre 2** | 2025-2026

---

## 🎯 Objectifs du chapitre

À la fin de cette leçon, l'étudiant doit être capable de :
- Définir une instruction
- Comprendre le mécanisme de traitement d'une instruction par le microprocesseur
- Apprécier le rôle des registres

---

## I — Codage d'une instruction

Les instructions et les opérandes sont stockés en mémoire.
Une instruction est découpée en **deux grandes parties** :

```
┌─────────────────────┬──────────────────────┐
│   Code opération    │    Champ opérande     │
│  (type d'opération) │ (donnée ou adresse)   │
└─────────────────────┴──────────────────────┘
```

| Partie | Contenu | Rôle |
|--------|---------|------|
| **Code opération** | Le type d'opération à effectuer | Ex : ADD, SUB, MOV, JMP |
| **Champ opérande** | La donnée elle-même ou l'adresse de la donnée | Ce sur quoi l'opération agit |

---

## II — Machines à 1, 2 et 3 adresses

Le nombre d'adresses dans une instruction détermine le **format
d'instruction** de l'architecture du processeur.

---

### 1. Machine à 3 adresses

```
INSTRUCTION  Opérande1  Opérande2  Résultat
    ADD          A          B          C       → C = A + B
```

Pour chaque instruction, on précise :
- L'adresse du **1er opérande**
- L'adresse du **2ème opérande**
- L'adresse où stocker le **résultat**

**✅ Avantage :** Les opérandes originaux ne sont pas écrasés
**❌ Limite :** Instructions longues, plus d'espace mémoire utilisé

---

### 2. Machine à 2 adresses

```
INSTRUCTION  Opérande1  Opérande2
    ADD          A          B       → A = A + B
```

Pour chaque instruction, on précise :
- L'adresse du **1er opérande**
- L'adresse du **2ème opérande**

Le résultat est implicitement stocké à l'adresse du **1er opérande**
*(qui est donc écrasé)*

**✅ Avantage :** Instructions plus courtes qu'avec 3 adresses
**❌ Limite :** Le 1er opérande est perdu *(écrasé par le résultat)*

---

### 3. Machine à 1 adresse

```
INSTRUCTION  Opérande2
    ADD          B       → Accumulateur = Accumulateur + B
```

On précise uniquement l'adresse du **2ème opérande**.
Le 1er opérande existe déjà dans le **registre accumulateur**.

**✅ Avantage :** Instructions très courtes
**❌ Limite :** Oblige à gérer manuellement le contenu de l'accumulateur

---

## III — Mécanismes d'adressage

L'adressage désigne la **manière dont le processeur accède aux opérandes**
en mémoire. On distingue 4 modes principaux :

---

### 1. Adressage immédiat

> La valeur de l'opérande est **directement contenue** dans l'instruction.
> Le processeur n'a pas besoin d'aller chercher en mémoire.

```
ADD  5        → on ajoute directement la valeur 5
```

**✅ Avantage :** Très rapide *(pas d'accès mémoire supplémentaire)*
**❌ Limite :** La valeur est fixe, non modifiable

---

### 2. Adressage direct

> Le champ opérande contient **l'adresse de la donnée** en mémoire.
> Le processeur va chercher la donnée à cette adresse.

```
ADD  [1000]   → on ajoute la valeur stockée à l'adresse mémoire 1000
```

**✅ Avantage :** Simple à comprendre et à mettre en œuvre
**❌ Limite :** Un seul accès mémoire supplémentaire nécessaire

---

### 3. Adressage indirect

> Le champ opérande contient **l'adresse d'une adresse**.
> Le processeur fait deux accès mémoire : d'abord pour trouver
> l'adresse réelle, ensuite pour lire la donnée.

```
ADD  [1000]   → l'adresse 1000 contient 2000
              → la donnée est à l'adresse 2000
```

**✅ Avantage :** Très flexible, utile pour les tableaux et pointeurs
**❌ Limite :** Deux accès mémoire = plus lent

---

### 4. Adressage relatif

> L'adresse effective de l'opérande est calculée **relativement à une
> adresse de base** (souvent le compteur ordinal).
> Pour retrouver une donnée, on part d'une référence et on ajoute
> ou soustrait un déplacement pour atteindre la valeur exacte.

```
ADD  Base + 4   → la donnée est à 4 cases après l'adresse de base
```

**✅ Avantage :** Permet d'écrire des programmes indépendants de leur
position en mémoire *(code relocalisable)*
**❌ Limite :** Un calcul d'adresse supplémentaire à effectuer

---

### Récapitulatif des modes d'adressage

| Mode | Ce que contient le champ opérande | Nb d'accès mémoire |
|------|----------------------------------|-------------------|
| **Immédiat** | La valeur elle-même | 0 |
| **Direct** | L'adresse de la donnée | 1 |
| **Indirect** | L'adresse de l'adresse de la donnée | 2 |
| **Relatif** | Un déplacement par rapport à une base | 1 + calcul |

---

## IV — Cycle de traitement d'une instruction

> ⚠️ Partie complétée — à vérifier avec LONTCHI à la prochaine séance.

Le microprocesseur traite chaque instruction selon un cycle fixe
appelé **cycle instruction** ou **cycle fetch-decode-execute**,
composé de **3 phases** :

---

### Phase 1 — Recherche *(Fetch)*

1. Le **compteur ordinal (PC)** contient l'adresse de la prochaine instruction
2. Le processeur va chercher l'instruction en mémoire à cette adresse
3. L'instruction est chargée dans le **registre d'instruction (RI)**
4. Le PC est automatiquement incrémenté pour pointer vers l'instruction suivante

---

### Phase 2 — Décodage *(Decode)*

1. L'**unité de commande** lit le contenu du registre d'instruction
2. Elle décode le **code opération** pour identifier le type d'opération
3. Elle identifie les opérandes nécessaires et leur mode d'adressage
4. Elle prépare les signaux de contrôle pour l'unité de traitement

---

### Phase 3 — Exécution *(Execute)*

1. L'**UAL** reçoit les opérandes et effectue l'opération
2. Le résultat est stocké dans un registre ou en mémoire
3. Le **registre d'état** est mis à jour *(overflow, zéro, négatif...)*
4. Le cycle recommence avec l'instruction suivante

```
┌─────────┐     ┌─────────┐     ┌───────────┐
│  FETCH  │────▶│ DECODE  │────▶│  EXECUTE  │
│Chercher │     │Décoder  │     │ Exécuter  │
└─────────┘     └─────────┘     └───────────┘
     ▲                                │
     └────────────────────────────────┘
              Cycle suivant
```

### Rôle des registres dans le cycle

| Registre | Rôle dans le cycle |
|----------|--------------------|
| **PC** *(Compteur ordinal)* | Pointe vers la prochaine instruction |
| **RI** *(Registre instruction)* | Contient l'instruction en cours |
| **Accumulateur** | Stocke les opérandes et résultats de l'UAL |
| **Registre d'état** | Indique le résultat de la dernière opération |

---


### //LA LOI DE MOORE

*Le nombre de transitors sur une pusse , double tout les 18 mois*
le bus est une serie de fils ou de lignes de communication electriques qui permenttent le transport des donneées ou des signaux entre les differents composants du systeme informatique . On peut citer :
- **le bus de controle**: il a poor role de transporter les signaiux de controle qui coordonne les differentes operations enre les differents operations
- **le bus d'adresse**: il a pour role de transporter les adresse memoire 
- **le bus de donnée :** il a pour role de transporter les donnée entre les differents composants  

## 📚 À réviser

- [ ] Connaître les 2 parties d'une instruction *(code op + opérande)*
- [ ] Distinguer machines à 1, 2 et 3 adresses avec des exemples
- [ ] Connaître les 4 modes d'adressage et leurs différences
- [ ] Savoir décrire les 3 phases du cycle Fetch-Decode-Execute
- [ ] Associer chaque registre à son rôle dans le cycle

## 🔗 Liens
[[ICT208]] | [[ICT208-Chapitre1]]