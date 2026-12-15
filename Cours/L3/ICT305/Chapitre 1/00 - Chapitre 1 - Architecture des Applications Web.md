# Chapitre 1 — L'architecture des applications web déployées à travers IP

> **Matière :** [[ICT305]] | **Professeur :** Njine Chuangueu | **Type :** Vue d'ensemble (MOC)

---

## 🎯 Objectifs du chapitre
Ce chapitre pose les bases indispensables du développement d'applications web modernes en reliant :
1. Les **technologies front-end statiques** (HTML pour la structure, CSS pour la présentation, JavaScript pour l'interactivité côté client).
2. Le **protocole HTTP** qui assure le transport des échanges sur IP entre le client et le serveur.
3. Les **acteurs de l'architecture web** : navigateurs (clients), serveurs web, passerelles **CGI** pour le contenu dynamique et fichiers de configuration.

---

## 🧠 Vue d'ensemble (Architecture Client-Serveur sur IP)

```mermaid
flowchart LR
    U["👤 Utilisateur"] -->|"Interagit avec"| N["🌐 Navigateur Web<br/>(Client / User-Agent)"]
    N -->|"Requête HTTP<br/>(GET, POST...)"| S["🖥️ Serveur Web<br/>(Apache, Nginx...)"]
    S -->|"Ressource statique<br/>(HTML, CSS, JS, Img)"| FS["📁 Système de fichiers"]
    S -->|"Ressource dynamique<br/>via CGI / PHP / Python"| APP["⚙️ Script / Application<br/>côté serveur"]
    APP -->|"Sortie HTML générée"| S
    S -->|"Réponse HTTP<br/>(200 OK, 404, 302...)"| N
```

---

## 📚 Fiches du chapitre
- [[01 - Rappels Sites Web Statiques (HTML CSS JS)|01 — Rappels sur les sites web statiques (HTML, CSS, JavaScript)]]
  - Architecture client-serveur, élément vs balise, bloc vs en ligne, attributs, DTD & DOCTYPE, document bien formé vs valide, CSS, JavaScript.
- [[02 - Protocole HTTP, Navigateurs et Serveurs Web|02 — Protocole HTTP, Navigateurs et Serveurs Web]]
  - Protocole sans état, anatomie d'une URL, formats requête/réponse, méthodes & codes de réponse, redirections, réponse `200 OK`, CGI, configuration serveur.

## 📝 Travaux Dirigés associés
- [[01 - Correction TD1 - Architecture Web et HTTP|Correction de la Fiche de TD n°1 (Exercices 1 à 4)]]
