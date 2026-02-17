import os.path
import sys
import argparse
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Si vous modifiez ces SCOPES, supprimez le fichier token.json.
SCOPES = ["https://www.googleapis.com/auth/drive.metadata.readonly"]

def get_drive_service():
    """
    Authentifie l'utilisateur et retourne un objet service pour interagir avec l'API Google Drive.
    """
    creds = None
    # Le fichier token.json stocke les jetons d'accès et de rafraîchissement de l'utilisateur.
    # Il est créé automatiquement lors de la première exécution.
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    # Si les identifiants n'existent pas ou sont invalides, laissez l'utilisateur se connecter.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except Exception as e:
                print(f"Erreur lors du rafraîchissement du jeton, veuillez vous ré-authentifier: {e}")
                os.remove("token.json")
                return get_drive_service() # Tente de se ré-authentifier
        else:
            if not os.path.exists("credentials.json"):
                print("ERREUR: Le fichier 'credentials.json' est introuvable.")
                print("Veuillez suivre les instructions dans le README pour le créer et le télécharger.")
                sys.exit(1)
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Sauvegarde les identifiants pour la prochaine exécution
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    try:
        service = build("drive", "v3", credentials=creds)
        return service
    except HttpError as error:
        print(f"Une erreur est survenue lors de la création du service Drive: {error}")
        return None

def display_tree(service, folder_id, prefix="", current_depth=0, max_depth=None):
    """
    Affiche de manière récursive l'arborescence d'un dossier Google Drive.
    """
    if max_depth is not None and current_depth >= max_depth:
        return

    query = f"'{folder_id}' in parents and trashed=false"
    try:
        results = (
            service.files()
            .list(
                q=query,
                pageSize=1000, # Augmentez si vous avez plus de 1000 éléments dans un dossier
                fields="nextPageToken, files(id, name, mimeType)",
                orderBy="folder,name"
            )
            .execute()
        )
        items = results.get("files", [])

        if not items:
            return

        for i, item in enumerate(items):
            is_last = i == (len(items) - 1)
            marker = "└── " if is_last else "├── "
            
            # Affiche l'élément actuel
            print(f"{prefix}{marker}{item['name']}")
            
            # Si c'est un dossier, on appelle récursivement la fonction
            if item["mimeType"] == "application/vnd.google-apps.folder":
                new_prefix = prefix + ("    " if is_last else "│   ")
                display_tree(service, item["id"], new_prefix, current_depth + 1, max_depth)

    except HttpError as error:
        print(f"{prefix}└── ERREUR: Impossible d'accéder au dossier. Vérifiez l'ID et vos permissions: {error}")


def main():
    """
    Fonction principale du script.
    """
    parser = argparse.ArgumentParser(description="Affiche l'arborescence d'un dossier Google Drive.")
    parser.add_argument("folder_id", nargs='?', default=None, help="L'ID du dossier Google Drive à afficher.")
    parser.add_argument("--max-depth", type=int, help="Profondeur maximale de l'arborescence à afficher.")
    
    args = parser.parse_args()

    service = get_drive_service()
    if not service:
        sys.exit(1)

    folder_id = args.folder_id
    if not folder_id:
        folder_id = input("Veuillez entrer l'ID du dossier Google Drive : ").strip()

    if not folder_id:
        print("L'ID du dossier ne peut pas être vide.")
        return

    try:
        # Récupère le nom du dossier racine pour l'afficher en premier
        folder = service.files().get(fileId=folder_id, fields="name").execute()
        print(f"\nArborescence pour le dossier : {folder['name']}")
        print("==========================================")
        print(f"📁 {folder['name']}")
        
        # Lance l'affichage de l'arborescence
        display_tree(service, folder_id, max_depth=args.max_depth)

    except HttpError as error:
        if error.resp.status == 404:
            print(f"\nErreur : Le dossier avec l'ID '{folder_id}' est introuvable.")
            print("Veuillez vérifier l'ID et vous assurer que vous y avez accès.")
        else:
            print(f"\nUne erreur inattendue est survenue: {error}")
    except Exception as e:
        print(f"\nUne erreur est survenue: {e}")


if __name__ == "__main__":
    main()
