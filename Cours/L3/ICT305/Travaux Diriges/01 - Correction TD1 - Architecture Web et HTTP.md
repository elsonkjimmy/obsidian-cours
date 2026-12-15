# Correction TD1 : Architecture des applications web déployées à travers IP

> **Matière :** [[ICT305]] | **Professeur :** Njine Chuangueu | **Type :** Travaux Dirigés Corrigés (Fiche de TD n°1)

---

## I) Rappels sur les sites web statiques

### 📝 Exercice 1 : Questions de cours

**1) Principaux composants de l'architecture des applications client-serveur :**
- Le **client** (demandeur de services) ;
- Le **serveur** (fournisseur de services/ressources) ;
- Le **réseau et les protocoles de communication** (support d'échange entre client et serveur).

**2) Exemple pour chaque composant :**
- **Client :** Navigateur web (Mozilla Firefox, Google Chrome).
- **Serveur :** Serveur web (Apache HTTP Server, Nginx) ou serveur de base de données (MySQL).
- **Réseau / Protocole :** Internet (IP) et le protocole **HTTP/HTTPS**.

**3) Différence entre *élément* et *balise* en HTML :**
- Une **balise** est le marqueur syntaxique encadré par `<` et `>` (ex. `<p>` ou `</p>`).
- Un **élément** représente l'entité complète : balise ouvrante (+ attributs éventuels) + contenu + balise fermante (ex. `<p>Bonjour</p>`).

**4) Différence entre éléments de *type bloc* et éléments de *type en ligne* :**
- **Type bloc (`block`) :** Occupe toute la largeur disponible et provoque un retour à la ligne avant et après lui (ex. `<div>`, `<p>`, `<h1>`).
- **Type en ligne (`inline`) :** Reste dans le flux du texte sans retour à la ligne et n'occupe que la largeur de son contenu (ex. `<span>`, `<a>`, `<strong>`).

**5) Qu'est-ce qu'un *attribut* ? Principaux types d'attributs :**
Un **attribut** est une propriété ajoutée dans la balise ouvrante (`nom="valeur"`) pour préciser ou modifier le comportement d'un élément.
Principaux types :
- **Universels (globaux) :** `id`, `class`, `style`, `title`.
- **Spécifiques :** `href` (`<a>`), `src` / `alt` (`<img>`), `action` / `method` (`<form>`).
- **Événementiels :** `onclick`, `onsubmit`, `onchange`.
- **Booléens :** `required`, `disabled`, `checked`.

**6) Structure minimale d'un document HTML :**
```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Ma page</title>
</head>
<body>
    
</body>
</html>
```

**7) Définition du sigle *DTD* :**
**DTD** signifie ***Document Type Definition*** (Définition de Type de Document). C'est une grammaire formelle qui spécifie les balises, attributs et règles d'imbrication autorisés dans un document HTML/XML.

**8) Rôle de la déclaration `<!DOCTYPE ...>` :**
Elle indique au navigateur (et aux validateurs) la **version du standard HTML** utilisée par le document afin qu'il l'interprète en mode standard (et non en mode de compatibilité ancien / *quirks mode*).

**9) Document HTML *bien formé* vs *valide* :**
- **Bien formé :** Respecte la syntaxe générale (balises fermées, imbrication correcte, guillemets autour des valeurs d'attributs, un seul élément racine `<html>`).
- **Valide :** Est **bien formé** ET respecte toutes les règles de la DTD / spécification HTML déclarée par le `<!DOCTYPE>`.

**10) Importance des feuilles de styles (avec exemples) :**
- **Séparation structure / présentation :** Le HTML porte le sens (`<h1>`, `<p>`), le CSS porte l'apparence (`color`, `font-size`).
- **Maintenance facilitée :** Changer la couleur principale dans un seul fichier `style.css` met à jour instantanément toutes les pages du site.
- **Adaptation multi-écrans (*responsive*) :** Adapter l'affichage sur mobile ou à l'impression avec `@media`.

**11) Syntaxe de déclaration d'un style et exemple :**
```css
sélecteur {
    propriété: valeur;
}
```
Exemple :
```css
p {
    color: #1e293b;
    font-size: 16px;
}
```

**12) Méthodes permettant de lier un style à une page web :**
1. **Externe (recommandée) :** `<link rel="stylesheet" href="style.css">` dans `<head>`.
2. **Interne :** `<style> p { color: blue; } </style>` dans `<head>`.
3. **En ligne (*inline*) :** `<p style="color: blue;">Texte</p>`.

**13) Insertion de scripts JavaScript dans une page web :**
1. **Externe :** `<script src="app.js"></script>`.
2. **Interne :** `<script> console.log("OK"); </script>`.
3. **Sur événement :** `<button onclick="valider()">Valider</button>`.

**14) Bout de code illustrant l'utilisation d'une fonction JavaScript :**
```html
<script>
    function calculerCarre(x) {
        return x * x;
    }
    console.log(calculerCarre(5)); // Affiche 25
</script>
```

---

### 💻 Exercice 2 : Création d'une page web statique

> [!NOTE]
> **Remarque sur l'énoncé :** La question 4 mentionne `acceuil.html` (coquille orthographique), tandis que les questions 5 et 9 écrivent `accueil.html`. Par cohérence avec les questions 5 et 9, nous utilisons **`accueil.html`** ci-dessous.

#### Feuille de style commune (`style.css`)
```css
* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: Arial, sans-serif;
    line-height: 1.6;
}

.entete, .pied {
    background-color: #1e293b;
    color: #ffffff;
    padding: 16px;
    text-align: center;
}

/* Q5 : Aligner côte à côte les div menu et corps */
.conteneur {
    display: flex;
    min-height: 300px;
}

.menu {
    width: 25%;
    background-color: #e2e8f0;
    padding: 16px;
}

.corps {
    width: 75%;
    background-color: #f8fafc;
    padding: 20px;
}

.erreur {
    color: #dc2626;
    font-weight: bold;
    margin-top: 8px;
}
```

#### Page 1 : `index.html` (Formulaire + validation JavaScript)
```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="author" content="Étudiant ICT4D L3">
    <meta name="description" content="Page de connexion du mini-site statique ICT305">
    <meta name="keywords" content="ICT305, HTML, CSS, JavaScript, formulaire">
    <title>Connexion — ICT305</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="entete">
        <h1>Portail ICT305</h1>
    </div>

    <div class="conteneur">
        <div class="menu">
            <h3>Navigation</h3>
            <ul>
                <li><a href="index.html">Connexion</a></li>
                <li><a href="accueil.html">Accueil</a></li>
            </ul>
        </div>

        <div class="corps">
            <h2>Connexion</h2>
            <form id="loginForm" action="accueil.html" method="get" onsubmit="return verifierEmail();">
                <div>
                    <label for="email">Adresse email :</label><br>
                    <input type="text" id="email" name="email" placeholder="exemple@ict4d.edu">
                </div>
                <br>
                <div>
                    <label for="password">Mot de passe :</label><br>
                    <input type="password" id="password" name="password">
                </div>
                <br>
                <button type="reset">Réinitialiser</button>
                <button type="submit">Se connecter</button>
                <p id="messageErreur" class="erreur"></p>
            </form>
        </div>
    </div>

    <div class="pied">
        <p>&copy; 2026 — ICT4D Niveau 3</p>
    </div>

    <script>
        function verifierEmail() {
            const email = document.getElementById("email").value.trim();
            const zoneErreur = document.getElementById("messageErreur");
            const regexEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

            if (!regexEmail.test(email)) {
                zoneErreur.textContent = "Erreur : veuillez saisir une adresse email valide.";
                return false; // Empêche la soumission du formulaire
            }

            zoneErreur.textContent = "";
            return true; // Soumet le formulaire et redirige vers accueil.html
        }
    </script>
</body>
</html>
```

#### Page 2 : `accueil.html` (`menu` et `corps` côte à côte + message de bienvenue)
```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="author" content="Étudiant ICT4D L3">
    <meta name="description" content="Page d'accueil du mini-site statique ICT305">
    <meta name="keywords" content="ICT305, accueil, HTML, CSS">
    <title>Accueil — ICT305</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="entete">
        <h1>Portail ICT305</h1>
    </div>

    <div class="conteneur">
        <div class="menu">
            <h3>Navigation</h3>
            <ul>
                <li><a href="index.html">Connexion</a></li>
                <li><a href="accueil.html">Accueil</a></li>
            </ul>
        </div>

        <div class="corps">
            <h2>Bienvenue !</h2>
            <p>Bienvenue sur le portail du cours ICT305 (Web Application Development).</p>
        </div>
    </div>

    <div class="pied">
        <p>&copy; 2026 — ICT4D Niveau 3</p>
    </div>
</body>
</html>
```

---

## II) Présentation du protocole HTTP

### 📝 Exercice 3 : Questions de cours

**1) Pourquoi dit-on que HTTP est un protocole *sans état* ?**
Parce que le serveur ne garde aucune trace des requêtes précédentes : chaque couple requête/réponse est traité de manière totalement isolée et indépendante.

**2) Qu'est-ce qu'une URL ?**
Une **URL** (*Uniform Resource Locator*) est l'adresse unique qui permet de localiser une ressource sur Internet et de préciser le protocole utilisé pour y accéder.

**3) Description de l'URL `http://www.ict4d.edu:80/cours.php?niv=3` :**
- `http` : Protocole de communication utilisé.
- `www.ict4d.edu` : Nom de domaine (hôte) du serveur.
- `80` : Port TCP d'écoute du serveur web.
- `/cours.php` : Chemin d'accès à la ressource sur le serveur.
- `?niv=3` : Chaîne de requête (*query string*) transmettant le paramètre `niv` avec la valeur `3`.

**4) Description des formats des requêtes et des réponses HTTP :**
- **Requête HTTP :**
  1. *Ligne de requête* (`Méthode URL Version`, ex. `GET /index.html HTTP/1.1`)
  2. *En-têtes HTTP* (`Host`, `User-Agent`, `Accept`...)
  3. *Ligne vide* (séparateur)
  4. *Corps du message* (optionnel, ex. données d'un formulaire `POST`)
- **Réponse HTTP :**
  1. *Ligne de statut* (`Version Code Raison`, ex. `HTTP/1.1 200 OK`)
  2. *En-têtes HTTP* (`Content-Type`, `Content-Length`, `Date`...)
  3. *Ligne vide* (séparateur)
  4. *Corps du message* (optionnel, ex. code HTML de la page)

**5) Description de 2 méthodes de requêtes :**
- **`GET` :** Demande la récupération d'une ressource. Les paramètres éventuels sont transmis dans l'URL ; elle ne possède pas de corps.
- **`POST` :** Envoie des données au serveur (ex. formulaire de connexion ou création d'enregistrement) dans le **corps** de la requête.

**6) Description de 2 catégories de codes de réponse :**
- **`2xx` (Succès) :** Indique que la requête a été reçue, comprise et traitée avec succès (ex. `200 OK`, `201 Created`).
- **`4xx` (Erreur client) :** Indique une erreur due au client (requête mal formée, accès non autorisé ou ressource introuvable, ex. `403 Forbidden`, `404 Not Found`).

---

## III) Les navigateurs et les serveurs web

### 📝 Exercice 4 : Questions de cours

**1) « Les utilisateurs jouent le rôle de client et les navigateurs jouent le rôle de serveur ! »**
- **Faux.** Le **navigateur web** joue le rôle de **client** (user-agent) pour le compte de l'utilisateur, et le **serveur web** joue le rôle de serveur.

**2) « Les navigateurs émettent des requêtes et les serveurs web donnent des réponses aux requêtes reçues ! »**
- **Vrai.**

**3) « Dans le protocole HTTP, en cas de redirection, un serveur web peut transmettre la requête d'un client ! »**
- **Faux.** En HTTP, lors d'une redirection (`3xx`), le serveur renvoie une réponse contenant l'en-tête `Location` vers la nouvelle URL ; c'est le **navigateur client** qui émet ensuite une nouvelle requête vers cette URL. *(C'est un proxy/reverse-proxy qui relaie une requête côté serveur, pas une redirection HTTP standard.)*

**4) À partir de quoi sont construites les requêtes HTTP ?**
Elles sont construites par le client (navigateur) à partir de :
- L'**action de l'utilisateur** (saisie d'une URL, clic sur un lien, soumission d'un formulaire) ou d'un script JS (`fetch`/AJAX) ;
- La **méthode** choisie (`GET`, `POST`...) ;
- L'**URL cible** et les **paramètres/données** associés ;
- Les **en-têtes contextuels** générés par le navigateur (`Host`, `User-Agent`, `Accept`, `Cookie`...).

**5) Processus détaillé de construction d'une réponse HTTP ayant pour code `200` :**
1. Le serveur web reçoit la requête HTTP sur son port d'écoute et l'analyse (méthode, chemin, en-têtes).
2. Il traduit l'URL en chemin de ressource locale selon sa configuration (*DocumentRoot*).
3. Il vérifie que la ressource existe et que les permissions d'accès sont respectées.
4. Il lit le fichier (ressource statique) ou exécute le programme associé via CGI/module (ressource dynamique) pour obtenir le contenu.
5. Il construit la réponse : ligne de statut `HTTP/1.1 200 OK`, en-têtes (`Content-Type`, `Content-Length`, etc.), ligne vide, puis le corps contenant la ressource, et l'envoie au client.

**6) Définition de CGI (*Common Gateway Interface*) :**
**CGI** est un protocole/interface standard permettant à un serveur web d'exécuter un programme externe (en C, Python, Perl, etc.) afin de générer dynamiquement une réponse HTTP à partir des données de la requête.

**7) À quoi servent les fichiers de configuration des serveurs web ?**
Ils servent à paramétrer le fonctionnement et la sécurité du serveur sans recompiler son code : définition des ports d'écoute, du répertoire racine des sites (*DocumentRoot*), des hôtes virtuels (*VirtualHosts*), des droits d'accès, des redirections, des pages d'erreur personnalisées et de l'activation des modules (CGI, HTTPS, etc.).
