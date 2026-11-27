# 01c - Le Cycle d'Instruction : FETCH - DECODE - EXECUTE

> **Parent :** [[01 - I. Architecture Von Neumann]] | **Index :** [[00 - Chapitre 1 - Architecture de Von Neumann]]

---

## 🔄 Le Moteur Perpétuel du Processeur
Dès la mise sous tension (Reset) et jusqu'à l'extinction, le processeur répète inlassablement la même boucle fondamentale : le **Cycle d'Instruction** (*Instruction Cycle*).

```mermaid
flowchart TD
    START(["⚡ Démarrage / Reset (PC = @Démarrage)"]) --> F1

    subgraph PHASE_FETCH["1️⃣ PHASE DE RECHERCHE (FETCH)"]
        F1["Copier l'adresse de l'instruction : MAR 🠤 PC"]
        F1 --> F2["Envoyer le signal de lecture mémoire (R/W = Read)"]
        F2 --> F3["Charger l'instruction dans le registre tampon : MBR 🠤 Mémoire[MAR]"]
        F3 --> F4["Incrémenter le Compteur Ordinal : PC 🠤 PC + 1"]
        F4 --> F5["Transférer l'instruction dans le registre d'instruction : IR 🠤 MBR"]
    end

    PHASE_FETCH --> PHASE_DECODE

    subgraph PHASE_DECODE["2️⃣ PHASE DE DÉCODAGE (DECODE)"]
        D1["L'Unité de Commande (UC) analyse le code opération (Opcode)"]
        D1 --> D2["Identification du mode d'adressage et des opérandes"]
        D2 --> D3["Recherche d'éventuelles opérandes en mémoire (Indirect Fetch)"]
    end

    PHASE_DECODE --> PHASE_EXECUTE

    subgraph PHASE_EXECUTE["3️⃣ PHASE D'EXÉCUTION (EXECUTE)"]
        E1{"Type d'instruction ?"}
        E1 -- "Arithmétique / Logique" --> E_ALU["L'ALU calcule le résultat (ex: ACC 🠤 ACC + R1)"]
        E1 -- "Transfert Mémoire" --> E_MEM["Lecture ou écriture RAM (LOAD / STORE)"]
        E1 -- "Saut / Branchement" --> E_JMP["Modifier le PC avec la nouvelle adresse (PC 🠤 Cible)"]
    end

    PHASE_EXECUTE --> PHASE_INTERRUPT

    subgraph PHASE_INTERRUPT["4️⃣ PHASE D'INTERRUPTION (Optionnelle)"]
        I1{"Interruption matérielle en attente ?"}
        I1 -- "Oui" --> I_HND["Sauvegarde de l'état (PC sur la pile) & Saut vers le gestionnaire (ISR)"]
        I1 -- "Non" --> I_NEXT["Prêt pour l'instruction suivante"]
    end

    I_HND --> F1
    I_NEXT --> F1
```

---

## 🔍 Décomposition Détaillée en Micro-Opérations (RTL)

En informatique matérielle, chaque phase est décrite à l'aide du langage de transfert entre registres (*Register Transfer Language - RTL*), synchronisé par les temps d'horloge ($t_0, t_1, t_2...$).

### Phase 1 : FETCH (Recherche de l'instruction)
Objectif : Aller chercher l'instruction en RAM et la stocker dans l'**IR**, tout en préparant le **PC** pour le coup d'après.

| Étape temporelle | Micro-Opération RTL | Rôle et Explication physique |
| :--- | :--- | :--- |
| **$t_1$** | $\text{MAR} \leftarrow \text{PC}$ | L'adresse de l'instruction est placée dans le registre d'adresse pour piloter le bus d'adresses. |
| **$t_2$** | $\text{MBR} \leftarrow \text{Mémoire}[\text{MAR}]$<br>$\text{PC} \leftarrow \text{PC} + I$ | La RAM lit la case mémoire et renvoie l'instruction sur le bus de données vers le MBR.<br>Simultanément, le PC s'incrémente ($+1$ ou $+4$ octets en 32-bit). |
| **$t_3$** | $\text{IR} \leftarrow \text{MBR}$ | L'instruction est copiée du registre tampon vers le registre d'instruction final pour verrouiller son code. |

---

### Phase 2 : DECODE (Décodage)
Objectif : Comprendre ce qu'il faut faire.
* L'Unité de Commande isole les champs de l'instruction dans l'IR :
  $$\underbrace{\text{OPCODE}}_{8\text{ bits}} \quad \vert \quad \underbrace{\text{REGISTRE CIBLE}}_{4\text{ bits}} \quad \vert \quad \underbrace{\text{OPÉRANDE / ADRESSE}}_{20\text{ bits}}$$
* Si l'opérande est une valeur immédiate (ex: `ADD R1, #5`), elle est directement disponible.
* Si l'opérande est en mémoire (ex: `ADD R1, [0x2000]`), une micro-opération supplémentaire charge l'adresse dans le MAR puis lit la valeur dans le MBR.

---

### Phase 3 : EXECUTE (Exécution)
Le comportement dépend entièrement de l'Opcode :

#### Cas A : Instruction Arithmétique (`ADD R1, R2`)
```mermaid
flowchart LR
    R1["Registre R1"] --> ALU["⚙️ ALU (+)"]
    R2["Registre R2"] --> ALU
    ALU --> R1_NEW["Résultat stocké dans R1"]
    ALU --> FLAGS["Mise à jour des Flags (Z, N, C, V)"]
```

#### Cas B : Instruction de Branchement Conditionnel (`BEQ adresse` : Saut si Égal / Z=1)
```mermaid
flowchart TD
    COND{"Drapeau Z == 1 ?"}
    COND -- "OUI (Égalité vérifiée)" --> JUMP["PC 🠤 adresse_cible (Saut effectué)"]
    COND -- "NON" --> NOJUMP["Le PC ne change pas (continue en séquence)"]
```

---

## ⚡ Chronogramme d'échange sur les Bus pendant le FETCH

```mermaid
sequenceDiagram
    autonumber
    participant CU as 🎮 Unité de Commande
    participant REG as 📦 Registres (PC/MAR/MBR/IR)
    participant BUS as 🛣️ Bus Système
    participant RAM as 💾 Mémoire Centrale

    Note over CU,REG: Début du cycle FETCH
    CU->>REG: Transférer PC vers MAR
    REG->>BUS: MAR place l'adresse sur le Bus d'Adresses
    CU->>BUS: Bus de Contrôle active le signal 'READ'
    BUS->>RAM: La mémoire sélectionne la case
    RAM-->>BUS: La mémoire dépose l'instruction sur le Bus de Données
    BUS-->>REG: MBR capture l'instruction depuis le Bus de Données
    CU->>REG: PC = PC + 4 (incrémentation)
    CU->>REG: Transférer MBR vers IR
    Note over CU,REG: Fin du FETCH : Début du Décodage dans IR
```

---

## 🧠 À retenir pour l'examen
> [!IMPORTANT]
> 1. **La séquence RTL du FETCH est une question classique d'examen :**
>    - $t_1 : \text{MAR} \leftarrow \text{PC}$
>    - $t_2 : \text{MBR} \leftarrow \text{Mémoire}[\text{MAR}], \quad \text{PC} \leftarrow \text{PC} + 1$
>    - $t_3 : \text{IR} \leftarrow \text{MBR}$
> 2. **L'incrémentation du PC :** Elle a lieu **pendant la phase de Fetch**, pas pendant l'exécution ! Si un saut a lieu lors de l'exécution, le PC est alors écrasé par la nouvelle adresse de destination.
> 3. **Interruptions :** Une interruption n'est prise en compte qu'à la **fin d'une instruction** (avant de démarrer le Fetch suivant), jamais au milieu d'une instruction en cours d'exécution.

---

## ❓ Questions d'Auto-Évaluation
1. **Pourquoi ne peut-on pas transférer directement la Mémoire vers le registre IR sans passer par le MBR ?**
   * *Réponse :* Le registre IR n'est pas directement connecté physiquement au Bus de Données. Le MBR sert de tampon d'isolation électrique et logique entre le bus externe et les circuits internes du CPU.
2. **À quel moment précis le compteur de programme (PC) est-il mis à jour lors de l'exécution d'un saut inconditionnel (`JMP 0x5000`) ?**
   * *Réponse :* Le PC est d'abord incrémenté lors du Fetch, puis durant la phase d'Execute, l'instruction `JMP` remplace définitivement la valeur du PC par la nouvelle adresse cible `0x5000`.
