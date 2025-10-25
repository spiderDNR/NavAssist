import os

# === DÉFINITION DU CHEMIN RACINE ===
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# === STRUCTURE DU PROJET ===
folders = [
    "data",
    "docs",
    "models",
    "navigation",
    "sensors",
    "utils",
    "scripts",
    "tests"
]

# === FICHIERS DE BASE ===
files = {
    "README.md": "# NavAssist — Système de navigation pour malvoyants\n\n"
                 "Ce projet vise à assister les personnes"
                 "non-voyantes ou malvoyantes "
                 "dans divers environnements grâce à des capteurs,"
                 "l'IA et des modules de navigation intelligents.\n",
    "requirements.txt": "# Dépendances du"
                        "projet\n\nnumpy\npandas\nopencv-python\n",
    ".gitignore": "__pycache__/\n*.pyc\n.env\n.venv\n.DS_Store\n"
}


def create_structure():
    print(f"\n📁 Création de la structure du projet dans : {BASE_DIR}\n")

    # === CRÉATION DES DOSSIERS + __init__.py ===
    for folder in folders:
        folder_path = os.path.join(BASE_DIR, folder)
        os.makedirs(folder_path, exist_ok=True)
        print(f"📂 Dossier créé : {folder_path}")

        # Crée un __init__.py vide pour transformer le dossier en package
        init_path = os.path.join(folder_path, "__init__.py")
        with open(init_path, "w", encoding="utf-8") as f:
            f.write("# Package " + folder + "\n")
        print(f"   └── __init__.py ajouté dans {folder}")

    # === CRÉATION DES FICHIERS RACINE ===
    for filename, content in files.items():
        file_path = os.path.join(BASE_DIR, filename)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"📄 Fichier créé : {file_path}")

    print("\n✅ Structure du projet NavAssist créée avec succès !\n")


if __name__ == "__main__":
    create_structure()
