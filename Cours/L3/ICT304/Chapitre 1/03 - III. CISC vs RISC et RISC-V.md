# 03 - III. CISC vs RISC et l'Écosystème RISC-V

> **Chapitre :** [[00 - Chapitre 1 - Architecture de Von Neumann|Chapitre 1]] | **Matière :** [[ICT304]]

---

## ⚔️ Le Grand Débat : Deux Philosophies de Conception

L'**ISA** (*Instruction Set Architecture* ou Jeu d'Instructions) est l'interface abstraite entre le matériel électronique et le logiciel. Elle définit les instructions que le processeur comprend nativement. Deux écoles de pensée se sont affrontées :

```mermaid
flowchart TD
    subgraph CISC_PHI["🐘 PHILOSOPHIE CISC (Complex Instruction Set)"]
        direction TB
        C1["Objectif : Réduire la taille du code compilé"]
        C2["Instructions complexes réalisant plusieurs opérations"]
        C3["Taille variable des instructions (ex: 1 à 15 octets en x86)"]
        C4["Accès direct mémoire dans les opérations arithmétiques (ex: ADD [EAX], EBX)"]
        C5["Décodage lourd par Micro-code (plusieurs cycles par instruction)"]
        C1 --> C2 --> C3 --> C4 --> C5
    end

    subgraph RISC_PHI["🐆 PHILOSOPHIE RISC (Reduced Instruction Set)"]
        direction TB
        R1["Objectif : Exécution ultra-rapide et pipelinée"]
        R2["Instructions simples et primitives (idéalement 1 cycle)"]
        R3["Taille fixe des instructions (toujours 32 bits)"]
        R4["Architecture stricte Load/Store (calculs en registres uniquement)"]
        R5["Décodage câblé direct (Hardwired) sans micro-code lent"]
        R1 --> R2 --> R3 --> R4 --> R5
    end
```

---

## ⚖️ Tableau Comparatif CISC vs RISC

| Caractéristique | CISC (*Complex Instruction Set*) | RISC (*Reduced Instruction Set*) |
| :--- | :--- | :--- |
| **Exemples célèbres** | Intel x86, AMD64, Motorola 68000 | ARM, MIPS, RISC-V, Apple Silicon |
| **Nombre d'instructions** | Énorme (plusieurs centaines à milliers) | Restreint (~50 à 100 instructions de base) |
| **Taille des instructions** | Variable (1 à 15 octets) | Fixe (32 bits généralement, parfois 16 bits en mode compressé) |
| **Cycles par instruction (CPI)** | Élevé et variable (de 1 à plus de 10 cycles) | Faible et constant (proche de 1 cycle) |
| **Architecture Mémoire** | Mémoire vers Registre, ou Mémoire vers Mémoire | **Load / Store strictly** : seuls `LOAD` et `STORE` touchent la RAM |
| **Nombre de registres** | Faible (ex: 8 à 16 registres généraux en x86) | Élevé (32 registres généraux ou plus) |
| **Unité de commande** | Microprogrammée (micro-code interne en ROM) | Entièrement câblée en silicium (*Hardwired*) |
| **Rôle du compilateur** | Simple (les instructions complexes font le travail) | Complexe (le compilateur optimise l'ordonnancement) |
| **Efficacité énergétique** | Consommation électrique plus élevée | Très économe (idéal smartphones et embarqué) |

---

## 📖 L'Exemple d'une Multiplication en Mémoire

Pour multiplier deux nombres stockés en mémoire et stocker le résultat :

```mermaid
flowchart LR
    subgraph CISC_APPROACH["Approche CISC (1 instruction matérielle lourde)"]
        direction TB
        I_CISC["MULT 2:3, 5:2"]
        DESC_CISC["L'instruction va elle-même en RAM chercher les 2 valeurs,<br>les multiplie en plusieurs cycles, puis réécrit en RAM."]
        I_CISC --- DESC_CISC
    end

    subgraph RISC_APPROACH["Approche RISC (4 instructions simples 'Load/Store')"]
        direction TB
        I1["1. LOAD R1, [Addr1]   (Charge en registre)"]
        I2["2. LOAD R2, [Addr2]   (Charge en registre)"]
        I3["3. MUL  R3, R1, R2    (Multiplication pure en registres)"]
        I4["4. STORE [Addr3], R3  (Sauvegarde le résultat)"]
        I1 --> I2 --> I3 --> I4
    end
```

---

## 🌟 La Révolution RISC-V : L'ISA Libre et Modulaire

Créé en 2010 à l'Université de Californie à **Berkeley**, **RISC-V** (prononcé *"Risk-Five"*) est une révolution technologique majeure : c'est un **standard ouvert, libre de droits et sans royalties**.

### 1. Pourquoi RISC-V change la donne ?
Contrairement à x86 (propriété exclusive d'Intel/AMD) et ARM (soumis à de très coûteuses licences), n'importe quelle université, entreprise ou étudiant peut fabriquer son propre processeur RISC-V sans payer de droits.

### 2. Une structure par modules (Base + Extensions)
Un processeur RISC-V est construit comme un ensemble de briques LEGO :

```mermaid
flowchart TD
    BASE["🧱 CŒUR DE BASE OBLIGATOIRE<br>RV32I (32 bits) ou RV64I (64 bits)<br>40 instructions seulement (Arithmétique, Logique, Sauts, Load/Store)"]
    
    BASE --> EXT_M["Extension M : Multiplication & Division entières"]
    BASE --> EXT_A["Extension A : Opérations Atomiques (Synchronisation multithread)"]
    BASE --> EXT_F["Extension F : Virgule Flottante Simple Précision (Float)"]
    BASE --> EXT_D["Extension D : Virgule Flottante Double Précision (Double)"]
    BASE --> EXT_C["Extension C : Instructions Compressées 16 bits (Gain d'espace)"]
    BASE --> EXT_V["Extension V : Calcul Vectoriel (Accélération IA & Multimédia)"]
    
    subgraph G_SET["🎯 Configuration Standard 'G' (General Purpose)"]
        STD["RV32G = RV32IMAFDZicsr_Zifencei"]
    end
```

---

## ⚡ Évolution vers l'Hétérogénéité des Processeurs

Historiquement, pour accélérer un processeur, il suffisait d'augmenter sa fréquence d'horloge. Mais aujourd'hui, nous avons atteint les limites physiques du silicium :
- **Fin de l'effet d'échelle de Dennard :** au-delà de 4 à 5 GHz, la dissipation thermique explose (*Power Wall*).
- **Ralentissement de la Loi de Moore :** la gravure atomique devient extrêmement coûteuse.

### La solution moderne : L'architecture hétérogène (SoC)
Au lieu de mettre un seul gros processeur généraliste, les puces modernes (ex: Apple M-Series, Snapdragon, Exynos) intègrent des cœurs de natures différentes :

```mermaid
flowchart TB
    subgraph SOC["📱 SoC Moderne (System on Chip)"]
        direction TB
        subgraph CPU_HET["CPU Hétérogène (big.LITTLE)"]
            BIG["🚀 P-Cores (Performance)<br>Très rapides, gourmands (Jeux, Calcul lourd)"]
            LITTLE["🍃 E-Cores (Efficience)<br>Très économes (Tâches de fond, SMS, Musique)"]
        end
        
        GPU["🎮 GPU Dédié<br>(Calcul parallèle massif, 3D, Rendu)"]
        NPU["🧠 NPU / TPU<br>(Accélérateur d'Intelligence Artificielle & Réseaux de Neurones)"]
        DSP["📻 DSP Dédié<br>(Traitement audio, modem 5G, capteurs)"]
    end
```

---

## 🧠 À retenir pour l'examen
> [!IMPORTANT]
> 1. **Règle d'or RISC :** Architecture **Load/Store**. Les instructions de calcul (ADD, SUB, MUL) ne s'appliquent **JAMAIS directement à la mémoire**, uniquement aux registres internes.
> 2. **Taille des instructions :** Fixe en RISC (32 bits), variable en CISC.
> 3. **RISC-V :** Standard d'ISA **ouvert** et **modulaire** (Base minimale + extensions optionnelles M, A, F, D, C).
> 4. **Hétérogénéité :** Réponse au mur de puissance (*Power Wall*), combinant des cœurs rapides (P-cores) et économes (E-cores) ainsi que des accélérateurs spécialisés (GPU, NPU).

---

## ❓ Questions d'Auto-Évaluation
1. **Pourquoi le décodage d'une instruction RISC est-il beaucoup plus rapide que celui d'une instruction CISC ?**
   * *Réponse :* En RISC, les instructions ont une taille fixe et les champs (Opcode, registres sources et destination) sont toujours situés aux mêmes positions de bits. Le décodage peut donc se faire directement par des circuits logiques câblés instantanés, sans recourir à une mémoire de micro-code.
2. **Que signifie la désignation `RV64GC` pour une puce RISC-V ?**
   * *Réponse :* C'est un processeur RISC-V 64 bits (`RV64`) possédant le jeu d'instructions général (`G = IMAFD` : base entière, multiplication, atomique, flottant simple et double précision) additionné de l'extension compressée 16 bits (`C`).
