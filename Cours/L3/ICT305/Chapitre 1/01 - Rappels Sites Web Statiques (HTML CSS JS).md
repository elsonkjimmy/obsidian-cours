# 01 — Rappels sur les sites web statiques (HTML, CSS, JavaScript)

> **Matière :** [[ICT305]] | **Chapitre :** [[00 - Chapitre 1 - Architecture des Applications Web|Chapitre 1]] | **Professeur :** Njine Chuangueu

---

## 1. Architecture des applications Client-Serveur

Une architecture client-serveur repose sur **trois composants principaux** reliés par un réseau IP :

| Composant | Rôle | Exemples concrets |
| :--- | :--- | :--- |
| **Client** | Initie la communication en envoyant des requêtes et affiche les résultats à l'utilisateur. | Navigateurs web (Firefox, Chrome, Edge, Safari), clients mail (Thunderbird), `curl`. |
| **Serveur** | Attend en permanence les requêtes, les traite (ressources statiques ou dynamiques) et renvoie des réponses. | Serveurs web (Apache HTTP Server, Nginx, IIS), serveurs de BDD (MySQL, PostgreSQL). |
| **Réseau / Protocole de communication** | Transporte les requêtes et réponses entre le client et le serveur selon des règles normalisées. | Réseau Internet / LAN sur IP, protocoles **HTTP/HTTPS**, TCP/IP, FTP, SMTP. |

> [!NOTE]
> Dans une architecture **3-tiers** (courante sur le Web), le serveur applicatif (PHP, Node.js, Python) sert d'intermédiaire entre le client et le serveur de base de données.

---

## 2. Fondamentaux du langage HTML

### 2.1 Élément vs Balise
- **Balise (*tag*) :** Marqueur syntaxique délimité par `<` et `>`. On distingue la balise ouvrante (`<p>`), la balise fermante (`</p>`) et la balise auto-fermante/orpheline (`<meta ...>`, `<br>`, `<img>`).
- **Élément (*element*) :** Ensemble complet constitué de la **balise ouvrante**, de ses éventuels **attributs**, de son **contenu** et de la **balise fermante** (ex. `<p class="intro">Bonjour</p>`).

### 2.2 Éléments de type Bloc vs En ligne
| Type | Comportement | Exemples |
| :--- | :--- | :--- |
| **Bloc (*block*)** | Commence sur une nouvelle ligne et occupe toute la largeur disponible par défaut. Peut contenir d'autres blocs ou éléments en ligne. | `<div>`, `<p>`, `<h1>`–`<h6>`, `<ul>`, `<form>`, `<header>`, `<footer>` |
| **En ligne (*inline*)** | S'affiche dans le flux du texte sans retour à la ligne et n'occupe que la largeur de son contenu. | `<span>`, `<a>`, `<strong>`, `<em>`, `<img>`, `<input>`, `<label>` |

### 2.3 Attributs HTML
Un **attribut** est une paire `nom="valeur"` placée dans la balise ouvrante d'un élément pour lui fournir des informations supplémentaires ou configurer son comportement.

Principaux types d'attributs :
1. **Attributs universels (globaux)** : utilisables sur presque toutes les balises (`id`, `class`, `style`, `title`, `lang`).
2. **Attributs spécifiques** : propres à certains éléments (`href` sur `<a>`, `src` et `alt` sur `<img>`, `action` et `method` sur `<form>`, `type` et `name` sur `<input>`).
3. **Attributs événementiels** : déclenchent du JavaScript (`onclick`, `onsubmit`, `onchange`, `onload`).
4. **Attributs booléens** : leur seule présence active l'option (`required`, `disabled`, `checked`, `readonly`).

### 2.4 Structure minimale, DTD et DOCTYPE

```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Titre de la page</title>
</head>
<body>
    <!-- Contenu visible de la page -->
</body>
</html>
```

- **DTD (*Document Type Definition*) :** Document formel décrivant la grammaire d'un langage à balises (SGML/XML/HTML) : les balises autorisées, leur imbrication et leurs attributs valides.
- **Déclaration `<!DOCTYPE ...>` :** Placée en toute première ligne, elle indique au navigateur et aux validateurs la **version d'HTML utilisée** (en HTML5, simplement `<!DOCTYPE html>`), évitant ainsi le passage en *mode quirks* (mode de compatibilité ancien).

### 2.5 Document « bien formé » vs « valide »
- **Bien formé (*well-formed*) :** Respecte la **syntaxe de base** du langage : balises correctement ouvertes et fermées, bonne imbrication (pas de chevauchement comme `<b><i>texte</b></i>`), attributs entre guillemets, un seul élément racine `<html>`.
- **Valide (*valid*) :** Est **bien formé** ET respecte strictement les règles de sa **DTD / spécification** déclarée par le `<!DOCTYPE>` (balises et attributs autorisés, structure conforme au W3C).

---

## 3. Feuilles de styles CSS

### 3.1 Importance des feuilles de styles
1. **Séparation du fond et de la forme :** Le HTML gère la structure sémantique, le CSS gère le design (couleurs, polices, mise en page).
2. **Maintenance centralisée :** Modifier un seul fichier `.css` met à jour l'apparence de tout un site de 100 pages.
3. **Cohérence et accessibilité / responsive :** Adaptation facile à différents écrans (PC, mobile, impression via `@media`).

### 3.2 Syntaxe d'une règle CSS
```css
sélecteur {
    propriété: valeur;
}
```
Exemple :
```css
.entete {
    background-color: #1e293b;
    color: white;
    padding: 16px;
}
```

### 3.3 Les 3 méthodes pour lier un style à une page web
1. **Feuille de style externe (recommandée) :** via `<link>` dans `<head>` :
   ```html
   <link rel="stylesheet" href="style.css">
   ```
2. **Feuille de style interne :** via `<style>` dans `<head>` :
   ```html
   <style>
       body { font-family: Arial, sans-serif; }
   </style>
   ```
3. **Style en ligne (*inline*) :** via l'attribut `style` directement sur la balise :
   ```html
   <p style="color: red;">Message important</p>
   ```

---

## 4. JavaScript côté client

### 4.1 Les 3 méthodes d'insertion dans une page web
1. **Script externe (recommandé) :**
   ```html
   <script src="script.js"></script>
   ```
2. **Script interne :** dans `<head>` ou avant `</body>` :
   ```html
   <script>
       console.log("Page chargée");
   </script>
   ```
3. **Gestionnaire d'événement en ligne :**
   ```html
   <button onclick="verifierFormulaire()">Envoyer</button>
   ```

### 4.2 Utilisation d'une fonction JavaScript
```javascript
function saluer(nom) {
    return "Bienvenue, " + nom + " !";
}
alert(saluer("Étudiant ICT4D"));
```
