# 02 — Protocole HTTP, Navigateurs et Serveurs Web

> **Matière :** [[ICT305]] | **Chapitre :** [[00 - Chapitre 1 - Architecture des Applications Web|Chapitre 1]] | **Professeur :** Njine Chuangueu

---

## 1. Le protocole HTTP (*HyperText Transfer Protocol*)

### 1.1 Pourquoi HTTP est-il un protocole « sans état » (*stateless*) ?
HTTP est dit **sans état** car le serveur **ne conserve aucune mémoire** des requêtes précédentes d'un client. Chaque requête est traitée de manière totalement indépendante : le serveur ne sait pas si une requête provient d'un client déjà connecté auparavant.
> [!TIP]
> Pour maintenir un état (panier d'achat, session utilisateur), on utilise des mécanismes complémentaires par-dessus HTTP : **cookies**, **sessions côté serveur** ou **jetons (JWT)**.

### 1.2 Qu'est-ce qu'une URL (*Uniform Resource Locator*) ?
Une **URL** est l'adresse normalisée permettant d'identifier et de localiser de manière unique une ressource sur un réseau (et d'indiquer le protocole pour y accéder).

#### Anatomie d'une URL : `http://www.ict4d.edu:80/cours.php?niv=3`
| Composant | Valeur dans l'exemple | Signification |
| :--- | :--- | :--- |
| **Protocole (Schéma)** | `http` | Protocole utilisé pour l'échange (port par défaut `80`). |
| **Hôte / Nom de domaine** | `www.ict4d.edu` | Adresse logique du serveur hébergeant la ressource. |
| **Port** | `80` | Port TCP d'écoute du serveur web (`80` pour HTTP, `443` pour HTTPS). |
| **Chemin (*Path*)** | `/cours.php` | Emplacement de la ressource (ici un script PHP) sur le serveur. |
| **Chaîne de requête (*Query string*)** | `?niv=3` | Paramètres passés au script sous forme `clé=valeur` (`niv` vaut `3`). |

### 1.3 Format des requêtes et des réponses HTTP

```
REQUÊTE HTTP                              RÉPONSE HTTP
┌──────────────────────────────────┐      ┌──────────────────────────────────┐
│ Ligne de requête                 │      │ Ligne de statut                  │
│ GET /cours.php?niv=3 HTTP/1.1    │      │ HTTP/1.1 200 OK                  │
├──────────────────────────────────┤      ├──────────────────────────────────┤
│ En-têtes (Headers)               │      │ En-têtes (Headers)               │
│ Host: www.ict4d.edu              │      │ Content-Type: text/html          │
│ User-Agent: Mozilla/5.0 ...      │      │ Content-Length: 1024             │
├──────────────────────────────────┤      ├──────────────────────────────────┤
│ (Ligne vide CRLF)                │      │ (Ligne vide CRLF)                │
├──────────────────────────────────┤      ├──────────────────────────────────┤
│ Corps (Body) — optionnel         │      │ Corps (Body) — optionnel         │
│ (ex. données d'un POST)          │      │ <html>...</html>                 │
└──────────────────────────────────┘      └──────────────────────────────────┘
```

### 1.4 Principales méthodes de requête HTTP
| Méthode | Rôle | Particularités |
| :--- | :--- | :--- |
| **`GET`** | Demander / récupérer une ressource. | Paramètres visibles dans l'URL (`?cle=val`), pas de corps, mise en cache possible. |
| **`POST`** | Envoyer des données au serveur (formulaire, création). | Données envoyées dans le **corps** de la requête (plus sûr pour mots de passe, taille illimitée). |
| **`PUT`** | Remplacer complètement une ressource existante. | Idempotente. |
| **`DELETE`** | Supprimer une ressource sur le serveur. | Idempotente. |
| **`HEAD`** | Récupérer uniquement les en-têtes (sans le corps). | Utile pour vérifier l'existence ou la date de modification d'une ressource. |

### 1.5 Catégories de codes de statut (réponse) HTTP
| Catégorie | Signification générale | Exemples courants |
| :--- | :--- | :--- |
| **`1xx`** | **Information** — Requête reçue, traitement en cours. | `100 Continue`, `101 Switching Protocols` |
| **`2xx`** | **Succès** — La requête a été reçue, comprise et acceptée. | `200 OK`, `201 Created`, `204 No Content` |
| **`3xx`** | **Redirection** — Action supplémentaire requise côté client. | `301 Moved Permanently`, `302 Found` |
| **`4xx`** | **Erreur client** — Requête invalide ou ressource inaccessible. | `400 Bad Request`, `403 Forbidden`, `404 Not Found` |
| **`5xx`** | **Erreur serveur** — Le serveur a échoué à traiter une requête valide. | `500 Internal Server Error`, `502 Bad Gateway` |

---

## 2. Navigateurs et Serveurs Web

### 2.1 Rôles respectifs
- **Utilisateur :** L'être humain qui manipule le navigateur.
- **Navigateur web (Client / *User-Agent*) :** Logiciel client qui construit et envoie les requêtes HTTP, puis interprète et affiche les réponses reçues (HTML, CSS, JS).
- **Serveur web :** Logiciel (Apache, Nginx, etc.) qui écoute sur un port (80/443), reçoit les requêtes HTTP et renvoie les réponses correspondantes.

### 2.2 Gestion des redirections
En HTTP standard, **le serveur web ne transmet pas directement la requête du client** à la nouvelle destination : il renvoie au navigateur une réponse `3xx` contenant l'en-tête `Location: <nouvelle_url>`, et c'est le **navigateur** qui émet une nouvelle requête vers cette URL.

### 2.3 Processus de construction d'une réponse HTTP `200 OK`
1. **Réception et analyse (parsing) :** Le serveur reçoit la requête HTTP et extrait la méthode, l'URL demandée et les en-têtes.
2. **Résolution de la ressource :** Le serveur mappe l'URL vers un fichier local (à partir de son *DocumentRoot*) en tenant compte de ses fichiers de configuration.
3. **Vérification des droits et de l'existence :** La ressource existe et le client est autorisé à y accéder.
4. **Traitement (statique ou dynamique) :**
   - *Statique :* lecture directe du fichier sur le disque.
   - *Dynamique :* exécution d'un script (via **CGI**, PHP-FPM, etc.) pour générer le contenu.
5. **Assemblage de la réponse :** Le serveur rédige la ligne de statut `HTTP/1.1 200 OK`, ajoute les en-têtes (`Content-Type`, `Content-Length`, `Date`...), insère une ligne vide puis place le contenu dans le corps, avant de l'envoyer sur la connexion TCP.

### 2.4 CGI (*Common Gateway Interface*)
**CGI** est une **interface standard** permettant à un serveur web de **déléguer l'exécution d'un programme ou script externe** (C, Python, Perl, Shell...) pour générer dynamiquement une page web. Le serveur transmet les paramètres de la requête via des variables d'environnement / entrée standard, et récupère la sortie du programme (en-têtes + HTML) pour l'envoyer au client.

### 2.5 Fichiers de configuration des serveurs web
Les fichiers de configuration (ex. `httpd.conf`, `.htaccess` pour Apache, `nginx.conf` pour Nginx) permettent à l'administrateur de définir le comportement du serveur sans modifier son code source :
- Ports d'écoute (`80`, `443`) et certificats SSL/TLS ;
- Répertoire racine des sites (*DocumentRoot*) et hôtes virtuels (*VirtualHosts*) ;
- Règles de sécurité, contrôle d'accès, authentification ;
- Pages d'erreur personnalisées (`404`), redirections, réécriture d'URL, activation de CGI/modules.
