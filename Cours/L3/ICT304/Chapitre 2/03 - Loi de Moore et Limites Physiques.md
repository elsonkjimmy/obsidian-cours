# 03 - Loi de Moore et Évolution Matérielle

> **Chapitre :** [[00 - Chapitre 2 - Lois Fondamentales et Performances du Cache|Chapitre 2]] | **Matière :** [[ICT304]]

---

## 📜 Énoncé et Origine de la Loi de Moore
Formulée en 1965 par **Gordon Moore** (chimiste et futur co-fondateur d'Intel), cette célèbre conjecture empirique a dicté le rythme de toute l'industrie des semi-conducteurs pendant plus de 50 ans.

> [!IMPORTANT]
> **Énoncé officiel du cours :**
> *"Le nombre de transistors intégrables sur un microprocesseur à coût constant double environ tous les 2 ans."*

```mermaid
flowchart LR
    YEAR0["Année t₀<br>N₀ Transistors"] -->|"+2 ans"| YEAR2["Année t₀ + 2<br>2 × N₀"]
    YEAR2 -->|"+2 ans"| YEAR4["Année t₀ + 4<br>4 × N₀"]
    YEAR4 -->|"+2 ans"| YEAR6["Année t₀ + 6<br>8 × N₀"]
    YEAR6 -->|"+2 ans"| YEAR8["Année t₀ + 8<br>16 × N₀"]
```

---

## 📐 La Formule Mathématique

Le nombre de transistors $N(t)$ projeté à une année donnée $t$ se calcule par une fonction exponentielle en base 2 :

$$N(t) = N_0 \times 2^{\frac{t - t_0}{2}}$$

### Signification des variables :
* **$N(t)$ :** Nombre de transistors estimé à l'année future $t$.
* **$N_0$ :** Nombre de transistors à l'année de référence initiale $t_0$.
* **$t - t_0$ :** Intervalle temporel écoulé en années entre la référence et la date visée.
* **$\frac{t - t_0}{2}$ :** Nombre de cycles de doublement (puisque le doublement s'effectue tous les 2 ans).

---

## 📝 Exemple de Calcul Type Examen

**Énoncé :**
En l'an $2000$ ($t_0 = 2000$), un microprocesseur intégrait environ $40 \text{ millions}$ de transistors ($N_0 = 40 \times 10^6$).
En supposant que la loi de Moore s'est maintenue parfaitement :
1. Quel était le nombre théorique de transistors prévisible pour l'année $2010$ ?
2. Combien de cycles de doublement se sont écoulés sur cette décennie ?

**Résolution détaillée :**
1. **Durée écoulée :**
   $$t - t_0 = 2010 - 2000 = 10 \text{ ans}$$
2. **Nombre de cycles de doublement :**
   $$\text{Nombre de cycles} = \frac{t - t_0}{2} = \frac{10}{2} = 5 \text{ cycles de doublement}$$
3. **Calcul de $N(2010)$ :**
   $$N(2010) = 40 \times 10^6 \times 2^5 = 40 \times 10^6 \times 32 = 1{,}28 \times 10^9 \text{ transistors (1,28 milliard)}$$

---

## 📉 Les Limites Physiques Actuelles : "La Fin de la Loi de Moore ?"

Pendant des décennies, la loi de Moore a permis d'augmenter la fréquence d'horloge et la puissance brute sans augmenter la consommation. Mais aujourd'hui, cette progression exponentielle heurte des barrières physiques fondamentales :

```mermaid
flowchart TD
    MUR["⚠️ LES 3 MURS MATÉRIELS MODERNES"]

    MUR --> W1["1. La Limite Atomique (Gravure < 3 nm)<br>À l'échelle de quelques atomes, les électrons franchissent<br>les barrières par effet tunnel quantique (courants de fuite)."]
    
    MUR --> W2["2. Le Mur de Puissance (Power Wall)<br>Fin de l'effet d'échelle de Dennard : au-delà de 4 à 5 GHz,<br>la densité de chaleur dégagée devient impossible à refroidir."]
    
    MUR --> W3["3. Le Mur Économique<br>Les usines de lithographie EUV (Extreme Ultra-Violet)<br>coûtent désormais des dizaines de milliards de dollars."]
```

### Comment l'industrie a contourné cette limite :
Quand il est devenu impossible de faire tourner un seul cœur plus vite, les constructeurs ont changé de stratégie :
1. **Le Multi-Cœur (Multi-Core) :** Mettre 4, 8, 16 ou 64 cœurs plus modestes sur la même puce plutôt qu'un seul cœur surchauffé.
2. **L'Hétérogénéité (SoC) :** Dédier des morceaux de silicium à des tâches précises (NPU pour l'IA, GPU pour les pixels, cœurs P et E).
3. **L'empilement 3D (Chiplets & 3D V-Cache) :** Empiler verticalement les puces de cache SRAM au-dessus du silicium du CPU pour maximiser la proximité des données.

---

## 🧠 À retenir pour l'examen
> [!IMPORTANT]
> 1. **Formule :** $N(t) = N_0 \times 2^{\frac{t - t_0}{2}}$
> 2. **Période clé :** Doublement environ tous les **2 ans** (ou 18 à 24 mois selon les formulations).
> 3. **Conséquence de la fin de Dennard :** Le passage obligé vers les architectures multi-cœurs et hétérogènes.

---

## ❓ Questions d'Auto-Évaluation
1. **Pourquoi la loi de Moore n'est-elle pas une "loi physique" comme la loi de la gravité de Newton ?**
   * *Réponse :* C'est une observation empirique et une feuille de route industrielle (*Roadmap*), motivée par la rentabilité économique et les innovations en lithographie, et non une règle fondamentale de la nature.
2. **Combien de fois le nombre de transistors est-il multiplié après 6 ans d'application de la loi de Moore ?**
   * *Réponse :* $\frac{6}{2} = 3$ cycles de doublement. Le nombre est multiplié par $2^3 = 8$ fois.
