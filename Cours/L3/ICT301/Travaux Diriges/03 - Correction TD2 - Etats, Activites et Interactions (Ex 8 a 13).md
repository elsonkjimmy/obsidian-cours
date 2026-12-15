# Correction TD2 : États-Transitions, Activités et Interactions (Ex. 8 à 13)

> **Matière :** [[ICT301]] | **Professeur :** Valéry MONTHE | **Type :** Travaux Dirigés Corrigés

---

## ⏰ Exercice 8 : Diagramme d'états-transitions — Réveille-matin

1. **États :** `Alarme OFF`, `Alarme ON` (attente), `Sonnerie`.
   * `Alarme OFF` $\xrightarrow{\text{activerAlarme}}$ `Alarme ON`
   * `Alarme ON` $\xrightarrow{\text{desactiverAlarme}}$ `Alarme OFF`
   * `Alarme ON` $\xrightarrow{\text{when(heureCourante == heureAlarme)}}$ `Sonnerie`
   * `Sonnerie` $\xrightarrow{\text{interrompre}}$ `Alarme ON` (ou `Alarme OFF` selon le bouton).
2. **Arrêt automatique au bout d'un certain temps :**
   * Ajouter une transition temporelle : `Sonnerie` $\xrightarrow{\text{after(dureeMax)}}$ `Alarme ON`.

```mermaid
stateDiagram-v2
    [*] --> Alarme_OFF
    Alarme_OFF --> Alarme_ON : activerAlarme
    Alarme_ON --> Alarme_OFF : desactiverAlarme
    Alarme_ON --> Sonnerie : when(heure == heureAlarme)
    Sonnerie --> Alarme_ON : interrompre
    Sonnerie --> Alarme_ON : after(dureeMax)
```

---

## 📱 Exercice 9 : Diagramme d'états-transitions — Téléphone portable

1. **Les 4 états identifiés :**
   1. `Écran éteint (Verrouillé)` *(état par défaut après `[*]`)*.
   2. `Écran de verrouillage` *(contient l'action d'entrée : `entry / afficherNotifications()`)*.
   3. `Déverrouillé (Accueil)`.
   4. `Application active`.
2. **Transitions :**
   * `[*]` $\rightarrow$ `Écran éteint (Verrouillé)`
   * `Écran éteint (Verrouillé)` $\xrightarrow{\text{appuyerBouton}}$ `Écran de verrouillage`
   * `Écran de verrouillage` $\xrightarrow{\text{appuyerBouton}}$ `Écran éteint (Verrouillé)`
   * `Écran de verrouillage` $\xrightarrow{\text{codeCorrect}}$ `Déverrouillé (Accueil)`
   * `Déverrouillé (Accueil)` $\xrightarrow{\text{ouvrirApp}}$ `Application active`
   * `Application active` $\xrightarrow{\text{boutonAccueil}}$ `Déverrouillé (Accueil)`
   * `Déverrouillé (Accueil)` $\xrightarrow{\text{appuyerBouton}}$ `Écran éteint (Verrouillé)`
   * `Application active` $\xrightarrow{\text{appuyerBouton}}$ `Écran éteint (Verrouillé)`
   *(Astuce : On peut regrouper `Déverrouillé (Accueil)` et `Application active` dans un super-état composite `Déverrouillé` avec une seule transition sortante `appuyerBouton` vers `Écran éteint (Verrouillé)` !)*

```mermaid
stateDiagram-v2
    [*] --> EcranEteint
    EcranEteint : Écran éteint (Verrouillé)
    EcranVerrouillage : Écran de verrouillage\nentry / afficherNotifications()
    DeverrouilleAccueil : Déverrouillé (Accueil)
    AppActive : Application active

    EcranEteint --> EcranVerrouillage : appuyerBouton
    EcranVerrouillage --> EcranEteint : appuyerBouton
    EcranVerrouillage --> DeverrouilleAccueil : codeCorrect
    DeverrouilleAccueil --> AppActive : ouvrirApp
    AppActive --> DeverrouilleAccueil : boutonAccueil
    DeverrouilleAccueil --> EcranEteint : appuyerBouton
    AppActive --> EcranEteint : appuyerBouton
```

---

## 🎓 Exercice 10 : Diagramme d'activités — Inscription à une formation

```mermaid
flowchart TD
    START(( )) --> REMPLIR(["Remplir les formulaires"])
    REMPLIR --> VERIF(["Vérifier les formulaires"])
    VERIF --> D1{"Formulaires ?"}
    D1 -->|"[incorrects]"| AIDE(["Demander de l'aide"]) --> REMPLIR
    D1 -->|"[corrects]"| SOUM(["Soumettre l'inscription"])
    SOUM --> D2{"Inscription ?"}
    D2 -->|"[refusée]"| FIN((◉))
    D2 -->|"[acceptée]"| FORK["━━━ Fork ━━━"]
    FORK --> PAYER(["Payer les taxes"])
    FORK --> ACCUEIL(["Comparaître à la journée d'accueil"])
    PAYER --> JOIN["━━━ Join ━━━"]
    ACCUEIL --> JOIN
    JOIN --> FIN
```

---

## 🏦 Exercice 11 : Retrait d'espèces au GAB (Séquence & Communication)

### 1. Diagramme de séquence
**Participants :** `Guichetier` (acteur), `:Guichet` (application), `:SystemeCentral`.

```mermaid
sequenceDiagram
    actor G as Guichetier
    participant App as :Guichet
    participant SC as :SystemeCentral

    G->>App: 1. saisirNumCompte(numCompte)
    App->>SC: 2. validerCompte(numCompte)
    SC-->>App: compteValide
    G->>App: 3. demanderRetrait(100)
    App->>SC: 4. verifierSolde(numCompte, 100)
    SC-->>App: soldeSuffisant
    App->>SC: 5. debiterCompte(numCompte, 100)
    App-->>G: 6. notifierDelivrance(100)
```

### 2. Diagramme de communication (collaboration)
Mêmes participants reliés par des connecteurs pleins (`Guichetier` — `:Guichet` — `:SystemeCentral`), avec les messages numérotés dans l'ordre (`1: saisirNumCompte()`, `1.1: validerCompte()`, `2: demanderRetrait(100)`, `2.1: verifierSolde()`, `2.2: debiterCompte()`, `2.3: notifierDelivrance()`).

---

## ⌚ Exercice 12 : Montre digitale — Réglage des minutes

### 1. Diagramme de séquence
**Participants :** `Utilisateur` (acteur), `b1:Bouton`, `b2:Bouton`, `m:SimpleMontre`, `ecran:EcranLCD`, `t:Temps`.

```mermaid
sequenceDiagram
    actor U as Utilisateur
    participant B1 as b1:Bouton
    participant B2 as b2:Bouton
    participant M as m:SimpleMontre
    participant E as ecran:EcranLCD
    participant T as t:Temps

    U->>B1: 1. appuyer()
    B1->>M: modifierEtat()
    M->>E: clignoterHeure()

    U->>B1: 2. appuyer()
    B1->>M: modifierEtat()
    M->>E: clignoterMinute()

    loop Tant que bouton 2 maintenu
        U->>B2: 3. appuyer()
        B2->>M: incMinute()
        M->>T: incrementerMinute()
        M->>E: raffraichir()
    end

    U->>B1: 4. appuyer()
    B1->>M: valider()
    M->>T: validerNewTemps()
    M->>E: arreterClignote()
```

### 2. Diagramme de communication
* `Utilisateur` relié à `b1:Bouton` et `b2:Bouton`.
* `m:SimpleMontre` au centre, relié à `b1:Bouton`, `b2:Bouton`, `ecran:EcranLCD` et `t:Temps`.
* Messages numérotés : `1: appuyer()` $\rightarrow$ `1.1: clignoterHeure()`, `2: appuyer()` $\rightarrow$ `2.1: clignoterMinute()`, `3: *[maintenu] appuyer()` $\rightarrow$ `3.1: incrementerMinute()` & `3.2: raffraichir()`, `4: appuyer()` $\rightarrow$ `4.1: validerNewTemps()` & `4.2: arreterClignote()`.

---

## 📚 Exercice 13 : Bibliothèque — Emprunt d'un document

### Diagramme de séquence
**Participants :** `a:Adhérent`, `o:Œuvre`, `ex:Exemplaire`, `p:Prêt` *(créé dynamiquement)*.

```mermaid
sequenceDiagram
    actor A as a:Adhérent
    participant O as o:Œuvre
    participant EX as ex:Exemplaire
    participant P as p:Prêt

    A->>+O: emprunter(a)
    alt Il reste des exemplaires
        O->>O: ex = extraireExemplaire()
        create participant P
        O->>P: <<create>> Prêt(date)
        O->>A: attribuer(ex)
        O-->>A: "OK"
    else Aucun exemplaire disponible
        O-->>-A: "PasOK"
    end
```
