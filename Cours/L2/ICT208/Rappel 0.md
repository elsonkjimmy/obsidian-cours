# ICT208 — Architecture des Ordinateurs
> Professeur : LONTCHI | Séance 1 | 14/04/2026 | 11h30 - 14h30

## 🎯 Objectif du jour
Rappel 0 — Les portes logiques : base du fonctionnement de tout ordinateur

---

## ✏️ Cours — Les Portes Logiques

### 1. Introduction
Un ordinateur ne comprend que **2 états** :
- `0` → tension basse (faux / FALSE)
- `1` → tension haute (vrai / TRUE)

Les **portes logiques** sont des circuits électroniques qui effectuent
des opérations sur ces 0 et 1.
Elles sont la **brique de base** de tout processeur.

---

### 2. Les 7 portes logiques fondamentales

#### 🔵 Porte NOT (NON)
- **Symbole :** ¬A ou A'
- **Rôle :** Inverse l'entrée
- **Table de vérité :**

| A | Sortie (¬A) |
|---|-------------|
| 0 | 1           |
| 1 | 0           |

---

#### 🔵 Porte AND (ET)
- **Symbole :** A · B ou A AND B
- **Rôle :** Sortie = 1 seulement si **toutes** les entrées = 1
- **Table de vérité :**

| A | B | Sortie (A·B) |
|---|---|--------------|
| 0 | 0 | 0            |
| 0 | 1 | 0            |
| 1 | 0 | 0            |
| 1 | 1 | 1            |

---

#### 🔵 Porte OR (OU)
- **Symbole :** A + B ou A OR B
- **Rôle :** Sortie = 1 si **au moins une** entrée = 1
- **Table de vérité :**

| A | B | Sortie (A+B) |
|---|---|--------------|
| 0 | 0 | 0            |
| 0 | 1 | 1            |
| 1 | 0 | 1            |
| 1 | 1 | 1            |

---

#### 🔴 Porte NAND (NON-ET)
- **Symbole :** ¬(A · B)
- **Rôle :** Inverse du AND — Sortie = 0 seulement si toutes les entrées = 1
- **Importance :** Porte **universelle** — on peut construire toutes les autres avec elle
- **Table de vérité :**

| A | B | Sortie |
|---|---|--------|
| 0 | 0 | 1      |
| 0 | 1 | 1      |
| 1 | 0 | 1      |
| 1 | 1 | 0      |

---

#### 🔴 Porte NOR (NON-OU)
- **Symbole :** ¬(A + B)
- **Rôle :** Inverse du OR — Sortie = 1 seulement si toutes les entrées = 0
- **Importance :** Aussi une porte **universelle**
- **Table de vérité :**

| A | B | Sortie |
|---|---|--------|
| 0 | 0 | 1      |
| 0 | 1 | 0      |
| 1 | 0 | 0      |
| 1 | 1 | 0      |

---

#### 🟢 Porte XOR (OU exclusif)
- **Symbole :** A ⊕ B
- **Rôle :** Sortie = 1 si les entrées sont **différentes**
- **Utilisation :** Addition binaire, détection d'erreurs
- **Table de vérité :**

| A | B | Sortie (A⊕B) |
|---|---|--------------|
| 0 | 0 | 0            |
| 0 | 1 | 1            |
| 1 | 0 | 1            |
| 1 | 1 | 0            |

---

#### 🟢 Porte XNOR (OU exclusif inversé)
- **Symbole :** ¬(A ⊕ B)
- **Rôle :** Sortie = 1 si les entrées sont **identiques**
- **Table de vérité :**

| A | B | Sortie |
|---|---|--------|
| 0 | 0 | 1      |
| 0 | 1 | 0      |
| 1 | 0 | 0      |
| 1 | 1 | 1      |

---

### 3. Résumé — Mémo rapide

| Porte | Symbole | Sortie = 1 quand... |
|-------|---------|---------------------|
| NOT   | ¬A      | A = 0 |
| AND   | A · B   | A=1 ET B=1 |
| OR    | A + B   | A=1 OU B=1 |
| NAND  | ¬(A·B)  | PAS (A=1 ET B=1) |
| NOR   | ¬(A+B)  | A=0 ET B=0 |
| XOR   | A ⊕ B   | A ≠ B |
| XNOR  | ¬(A⊕B)  | A = B |

---

### 4. Combinaison de portes — Exemple

Expression : **S = (A AND B) OR (NOT C)**

- Si A=1, B=1, C=0 → A·B = 1, ¬C = 1 → S = 1 OR 1 = **1**
- Si A=0, B=1, C=1 → A·B = 0, ¬C = 0 → S = 0 OR 0 = **0**

---

## ❓ Questions à creuser
- Comment construire une porte AND uniquement avec des NAND ?
- Qu'est-ce qu'un additionneur 1 bit construit avec des XOR ?

## 📚 À réviser avant la prochaine séance
- Mémoriser les 7 tables de vérité
- Savoir reconnaître chaque porte à partir de son symbole
- Exercice : construire NOT, AND, OR uniquement avec des portes NAND

## 🔗 Liens
[[ICT208]]






![[Pasted image 20260413030024.png]]