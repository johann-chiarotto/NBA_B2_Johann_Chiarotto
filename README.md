# 🏀 NBA Stats Explorer - Projet Ynov

## 👤 Membre
**Johann CHIAROTTO** - Étudiant en Bachelor 2 Cybersécurité - Ynov Campus Bordeaux

## 📝 Description
Ce projet est une application web développée dans le cadre du Projet Compensatoire (Bachelor 2 Cybersécurité). Il permet d'explorer les données de la NBA (Joueurs, Équipes, Matchs) en utilisant l'API externe `balldontlie.io`. L'accès aux données est entièrement sécurisé et réservé aux utilisateurs connectés.

## ✨ Fonctionnalités
* **Authentification sécurisée :** Création de compte et connexion obligatoires (système de login) pour accéder au contenu de la plateforme.
* **Vue Joueurs :** Affichage dynamique des joueurs NBA sous forme de cartes (Nom et Prénom).
* **Vue Équipes :** Liste des franchises NBA avec une interconnexion permettant de voir facilement les joueurs associés à chaque équipe.
* **Vue Matchs :** Calendrier des rencontres affichant les équipes (Domicile VS Extérieur) avec un formatage spécifique de la date.
* **Optimisation (Cache) :** Mise en place d'un système de mise en cache pour limiter les requêtes vers l'API et optimiser les temps de chargement.

## 🛠️ Technologies utilisées
* **Back-End :** Python
* **Base de données :** SQL (Gestion des utilisateurs et des sessions)
* **Front-End :** HTML / CSS (utilisation d'un framework basique pour la grille d'affichage)
* **Données externes :** API REST balldontlie.io

## ⚙️ Prérequis
Avant de lancer le projet en local, assurez-vous d'avoir installé :
* Python
* Un gestionnaire de paquets (pip)
* Un environnement virtuel (recommandé)

## 🚀 Installation et Lancement

1. **Cloner le dépôt :**
    ```bash
    git clone https://github.com/johann-chiarotto/NBA_B2_Johann_Chiarotto.git
    cd NBA_B2_Johann_Chiarotto
    ```

2. **Créer et activer un environnement virtuel**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3. **Installer les dépendances**
    ```
    pip install --upgrade pip 
    pip install -r requirements.txt
    ```

4. **Lancer le serveur**
    ```
    cd app/
    python app.py
    ```
L'application sera accessible sur `http://127.0.0.0:5000`.

⚠️ ATTENTION : Comme expliqué dans le rapport du projet, l'API ne supporte qu'un faible nombre de requêtes par minute. Un système de cache a donc été implémenté. Si un message d'erreur s'affiche, il suffit d'attendre quelques secondes puis de rafraîchir la page pour obtenir les informations souhaitées.
