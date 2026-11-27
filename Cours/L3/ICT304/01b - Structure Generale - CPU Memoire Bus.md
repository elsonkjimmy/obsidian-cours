# 01b - Structure Générale : CPU, Mémoire et Bus

> **Parent :** [[01 - I. Architecture Von Neumann]] | **Index :** [[00 - Chapitre 1 - Architecture de Von Neumann]]

---

## 🏛️ Les 3 Piliers de l'Architecture Matérielle
L'ordinateur de Von Neumann est articulé autour de 3 blocs majeurs interconnectés :

```mermaid
flowchart TB
    subgraph CPU["🖥️ UNITÉ CENTRALE DE TRAITEMENT (CPU)"]
        direction TB
        subgraph UC["🎮 Unité de Commande (CU)"]
            SEQ["Séquenceur d'horloge"]
            DEC["Décodeur d'instructions"]
            PC["PC : Compteur Ordinal"]
            IR["IR : Registre d'Instruction"]
        end
        subgraph UAL["⚙️ Unité Arithmétique & Logique (ALU)"]
            ACC["ACC : Accumulateur"]
            FLAGS["PSW : Registre d'état (Flags)"]
            OPER["Opérateurs (+, -, AND, OR, XOR)"]
        end
        subgraph INTERFACE["🔌 Interface Bus CPU"]
            MAR["MAR : Registre d'Adresses Mémoire"]
            MBR["MBR / MDR : Registre de Données Mémoire"]
        end
    end

    subgraph SYSTEM_BUS["🛣️ SYSTÈME DE BUS SYSTÈME"]
        direction TB
        ABUS["━━━ Bus d'Adresses (Unidirectionnel CPU ➔ Mémoire/ES) ━━━"]
        DBUS["◀━━━ Bus de Données (Bidirectionnel CPU ◀━▶ Mémoire/ES) ━━━▶"]
        CBUS["◀━━━ Bus de Contrôle (Signaux Read/Write, Horloge, INT) ━━━▶"]
    end

    subgraph MEMORY["💾 MÉMOIRE CENTRALE (RAM)"]
        CELLS["Cases mémoires indexées par adresses<br>(Ex: @0x0000 à @0xFFFF)"]
    end

    subgraph IO["📦 PÉRIPHÉRIQUES D'E/S"]
        DEVICES["Clavier, Écran, Disque, Réseau..."]
    end

    CPU <===> SYSTEM_BUS
    SYSTEM_BUS <===> MEMORY
    SYSTEM_BUS <===> IO
```

---

## 1. Le Processeur (CPU : Central Processing Unit)

Le CPU est le "cerveau" du système. Il contient deux sous-unités principales et des registres de travail ultra-rapides :

### A. L'Unité Arithmétique et Logique (UAL / ALU)
* **Rôle :** Effectuer les opérations de calcul de base.
  * *Opérations arithmétiques :* Addition, soustraction, multiplication, division.
  * *Opérations logiques :* ET (AND), OU (OR), NON (NOT), OU-Exclusif (XOR), comparaisons.
  * *Décalages et rotations :* Décalage binaire gauche/droite (multiplication/division par puissances de 2).
* **Associée aux registres :**
  * **ACC (Accumulateur) :** Registre temporaire contenant l'une des opérandes et recevant le résultat du calcul.
  * **PSW (Program Status Word / Flags) :** Registre de statut contenant des indicateurs d'état à 1 bit (drapeaux) :
    * `Z` (Zero) : 1 si le résultat du calcul est nul.
    * `N` ou `S` (Negative / Sign) : 1 si le résultat est négatif (bit de poids fort = 1).
    * `C` (Carry) : 1 s'il y a une retenue non signée.
    * `V` ou `O` (Overflow) : 1 s'il y a un débordement arithmétique signé.

### B. L'Unité de Commande (UC / CU : Control Unit)
* **Rôle :** C'est le "chef d'orchestre" de l'ordinateur.
  * Récupère l'instruction en mémoire (Fetch).
  * Décode le code opération (Opcode).
  * Génère la séquence temporelle de micro-signaux électriques commandant l'ALU, les registres et les bus pour exécuter l'instruction.

### C. La Table des Registres Indispensables

| Registre | Nom Anglais | Rôle Précis & Fonctionnement |
| :--- | :--- | :--- |
| **PC** | *Program Counter* (Compteur Ordinal) | Contient l'**adresse mémoire de la prochaine instruction** à exécuter. Incrémenté automatiquement après chaque lecture. |
| **IR** | *Instruction Register* (Registre d'Instruction) | Contient le **code binaire de l'instruction en cours de décodage/exécution**. |
| **MAR** | *Memory Address Register* (Registre d'Adresses) | Contient l'**adresse physique** de la case mémoire que le CPU souhaite lire ou écrire. Relié directement au Bus d'Adresses. |
| **MBR** *(ou MDR)* | *Memory Buffer / Data Register* | Contient la **donnée ou l'instruction lue en mémoire**, ou la valeur prête à être écrite en mémoire. Relié au Bus de Données. |
| **ACC** | *Accumulator* | Stocke les opérandes d'entrée et le résultat immédiat de l'ALU. |
| **SP** | *Stack Pointer* (Pointeur de Pile) | Contient l'adresse du sommet de la pile d'exécution (gestion des appels de fonctions et interruptions). |

---

## 2. Le Système de Bus (Les artères de communication)

Un bus est un ensemble de lignes conductrices parallèles partagées permettant le transfert d'informations binaires.

```mermaid
flowchart LR
    subgraph TYPES_BUS["🛣️ Les 3 Bus Système"]
        direction TB
        B1["1. Bus d'Adresses<br>• Unidirectionnel (CPU ➔ Mémoire)<br>• Sélectionne la case mémoire visée"]
        B2["2. Bus de Données<br>• Bidirectionnel (CPU ◀━▶ Mémoire)<br>• Transporte instructions et données"]
        B3["3. Bus de Contrôle<br>• Lignes individuelles de synchronisation<br>• Read, Write, Clock, Interrupt, Reset"]
    end
```

### Détail des bus et formules associées :

#### 1. Le Bus d'Adresses (Unidirectionnel : CPU ➔ Composants)
* Transporte l'adresse mémoire générée par le CPU (via le registre MAR).
* **Formule de capacité d'adressage :**
  Si le bus d'adresses comporte **$n$ lignes** (bits), le CPU peut adresser au maximum :
  $$\text{Capacité Adressable} = 2^n \text{ mots mémoire}$$

> [!TIP]
> **Exemple type d'examen :**
> Un processeur a un bus d'adresses de 32 bits ($n = 32$) et une mémoire adressable par octet (1 mot = 1 octet).
> $$\text{Espace maximal} = 2^{32} \text{ octets} = 4\,294\,967\,296 \text{ octets} = 4 \text{ Gio (Gigaoctets)}$$
> C'est exactement pour cela que les systèmes 32 bits ne pouvaient pas gérer plus de 4 Go de RAM !

#### 2. Le Bus de Données (Bidirectionnel : CPU ⇄ Mémoire / Périphériques)
* Transporte le contenu effectif : les instructions lues et les données lues ou écrites.
* Sa largeur ($m$ bits : 16, 32, 64 bits) correspond à la **taille du mot machine** transférable en un seul cycle d'accès.

#### 3. Le Bus de Contrôle
* Coordonne les actions des composants à l'aide de signaux de contrôle spécialisés :
  * $\text{R}/\overline{\text{W}}$ (Read / Write) : 1 pour lire, 0 pour écrire.
  * $\text{M}/\overline{\text{IO}}$ : indique si l'adresse concerne la RAM ou un port d'Entrée/Sortie.
  * $\text{CLK}$ (Clock) : signal d'horloge de synchronisation.
  * $\text{INT}$ / $\text{IRQ}$ (Interrupt Request) : demande d'interruption matérielle.
  * $\text{READY}$ : signale au CPU que le composant mémoire a terminé son cycle.

---

## 🧠 À retenir pour l'examen
> [!IMPORTANT]
> 1. **Sens des bus :** Le bus d'adresses est **unidirectionnel** (du CPU vers la mémoire/ES), alors que le bus de données est **bidirectionnel**.
> 2. **Rôle des registres tampons :**
>    - Le **MAR** alimente le **bus d'adresses**.
>    - Le **MBR / MDR** est branché sur le **bus de données**.
> 3. **Rôle de l'IR vs PC :**
>    - Le **PC** pointe vers la *prochaine* instruction (adresse).
>    - L'**IR** conserve l'*instruction actuelle* en cours de traitement (binaire).

---

## ❓ Questions d'Auto-Évaluation
1. **Un processeur dispose d'un bus d'adresses de 24 bits et d'un bus de données de 16 bits. Quelle est la taille maximale de la mémoire adressable (en octets) si chaque adresse pointe vers un mot de 16 bits ?**
   * *Réponse :* $2^{24} = 16 \text{ millions d'adresses} = 16\text{ M-mots}$. Comme chaque mot fait 16 bits (2 octets) : $16 \text{ M} \times 2 \text{ octets} = 32 \text{ Mo}$.
2. **Quelle est la différence fondamentale entre le registre PC et le registre MAR ?**
   * *Réponse :* Le PC garde trace de la suite logique du programme (prochaine instruction), tandis que le MAR contient l'adresse physique envoyée sur le bus à l'instant $T$ (qui peut être celle d'une instruction ou d'une donnée d'un calcul).
