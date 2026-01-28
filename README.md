# Google Drive Folder Tree

Ce script Python permet d'afficher dans le terminal l'arborescence complète (fichiers et sous-dossiers) d'un dossier spécifique de votre Google Drive. Il utilise une authentification sécurisée OAuth 2.0 pour accéder à vos données en lecture seule.

## Fonctionnalités

- Affiche une arborescence de dossiers et fichiers claire et lisible.
- Authentification sécurisée gérée par la bibliothèque Google OAuth.
- Les identifiants de connexion sont stockés localement pour ne pas avoir à se reconnecter à chaque fois.
- Utilise l'API Google Drive V3.

---

## Prérequis

- Python 3.6+
- Un compte Google

---

## Installation et Configuration

Suivez ces étapes pour configurer et lancer le script.

### 1. Cloner ou télécharger le projet

Assurez-vous d'avoir tous les fichiers du projet dans un même dossier :
- `gdrive_tree.py`
- `requirements.txt`
- `.gitignore`

### 2. Installer les dépendances

Ouvrez un terminal dans le dossier du projet et installez les bibliothèques Python nécessaires via `pip`. Il est recommandé d'utiliser un environnement virtuel.

```bash
# Optionnel : créer et activer un environnement virtuel
python3 -m venv venv
source venv/bin/activate  # Sur Windows, utilisez `venv\Scripts\activate`

# Installer les dépendances
pip install -r requirements.txt
```

### 3. Obtenir le fichier `credentials.json`

C'est l'étape la plus importante. Vous devez autoriser votre script à accéder à l'API Google Drive.

1.  **Allez sur la Google Cloud Console :** [https://console.cloud.google.com/](https://console.cloud.google.com/)
2.  **Créez un nouveau projet** (ou sélectionnez-en un existant si vous préférez).
3.  **Activez l'API Google Drive :**
    - Dans la barre de recherche en haut, tapez **"Google Drive API"** et sélectionnez-la.
    - Cliquez sur le bouton **"Activer"**.
4.  **Configurez l'écran d'autorisation :**
    - Dans le menu de gauche, allez sur **API et services > Écran d'autorisation OAuth**.
    - Choisissez le type d'utilisateur **"Externe"** et cliquez sur "Créer".
    - Remplissez les champs obligatoires :
        - **Nom de l'application** (ex: "Script Arborescence Drive")
        - **Adresse e-mail d'assistance utilisateur** (votre e-mail)
        - **Coordonnées du développeur** (votre e-mail)
    - Cliquez sur "ENREGISTRER ET CONTINUER" sur les pages suivantes, sans ajouter de champs optionnels.
5.  **Créez les identifiants :**
    - Dans le menu de gauche, allez dans **API et services > Identifiants**.
    - Cliquez sur **"+ CRÉER DES IDENTIFIANTS"** et choisissez **"ID client OAuth"**.
    - Pour le **"Type d'application"**, sélectionnez **"Application de bureau"**.
    - Donnez-lui un nom (ex: "Client Script Bureau").
    - Cliquez sur **"Créer"**.
6.  **Téléchargez et renommez le fichier :**
    - Une fenêtre apparaîtra. Cliquez sur l'icône de téléchargement (⬇️) pour télécharger le fichier JSON.
    - **Crucial :** Renommez ce fichier en **`credentials.json`** et placez-le à la racine de votre projet, à côté du script `gdrive_tree.py`.

### 4. Publier l'application (Recommandé)

Pour éviter les problèmes de "compte de test non autorisé", il est plus simple de publier votre application. Cela ne la rend pas publique sur un store.

1.  Retournez dans **API et services > Écran d'autorisation OAuth**.
2.  Sous "Statut de publication", cliquez sur le bouton **"PUBLIER L'APPLICATION"**.
3.  Confirmez votre choix.

---

## Utilisation

1.  **Lancez le script** depuis votre terminal :
    ```bash
    python3 gdrive_tree.py
    ```

2.  **Première connexion :**
    - Votre navigateur web s'ouvrira pour vous demander de vous connecter à votre compte Google.
    - Un écran d'avertissement "Google n'a pas validé cette application" s'affichera. C'est normal. Cliquez sur "Paramètres avancés" puis sur "Accéder à [Nom de votre application]".
    - Autorisez l'accès en lecture à vos fichiers.
    - Vous pouvez ensuite fermer la page web. Un fichier `token.json` sera créé pour mémoriser votre session.

3.  **Entrez l'ID du dossier :**
    - Le script vous demandera l'ID du dossier.
    - Pour trouver l'ID, ouvrez le dossier souhaité dans Google Drive sur votre navigateur. L'ID est la chaîne de caractères à la fin de l'URL.
    - *Exemple :* Pour l'URL `https://drive.google.com/drive/folders/1aBcDeF2gHiJkLmNoPqRsTuVwXyZ`, l'ID est `1aBcDeF2gHiJkLmNoPqRsTuVwXyZ`.

4.  **Visualisez l'arborescence** qui s'affiche dans votre terminal.

## Sécurité

Le fichier `.gitignore` est configuré pour ignorer les fichiers sensibles :
- `credentials.json` : Contient les secrets de votre application.
- `token.json` : Contient votre jeton d'accès personnel à votre compte.

**Ne partagez jamais ces fichiers et ne les commitez pas sur un dépôt Git public.**
