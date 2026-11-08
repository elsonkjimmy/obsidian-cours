# ICT218 - Module 2 : Environnement et Outils de Développement

## 🛠️ Le SDK Flutter
Le SDK (Software Development Kit) comprend :
- **Framework Flutter** : Bibliothèque de widgets (Material/Cupertino).
- **Dart SDK** : Langage de programmation.
- **CLI Flutter** : Outil en ligne de commande.
- **Flutter Doctor** : Outil de diagnostic.
- **DevTools** : Débogage et profilage.

## 🚀 Commandes Essentielles (CLI)
| Commande | Rôle |
| --- | --- |
| `flutter doctor` | Vérifie l'état de l'installation |
| `flutter create <nom>` | Crée un nouveau projet |
| `flutter run` | Lance l'app (Hot Reload actif avec 'r') |
| `flutter build apk` | Génère l'APK de production |
| `flutter pub get` | Télécharge les dépendances (pubspec.yaml) |
| `flutter clean` | Nettoie les caches de build |
| `flutter devices` | Liste les appareils connectés |

## 🩺 Diagnostic : Flutter Doctor
- **Erreur Licences** : `flutter doctor --android-licenses`
- **SDK manquant** : `flutter config --android-sdk <chemin>`
- **Mode Verbeux** : `flutter doctor -v` (indispensable pour le débogage)

## 📁 Structure d'un Projet
- `lib/` : Code source Dart (**main.dart**).
- `pubspec.yaml` : Configuration et dépendances.
- `android/` / `ios/` : Projets natifs.
- `test/` : Tests unitaires.

## 💡 Astuces de Productivité
- **r** : Hot Reload (mise à jour instantanée du code).
- **R** : Hot Restart (redémarrage complet de l'app).
- **Lancer un émulateur** : `flutter emulators --launch <id>`

---
#Cours #ICT218 #Flutter #Installation