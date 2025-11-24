import os
import shutil
import sys

ORIGIN = r"C:\Users\user\Downloads"
DESTINATION = r"C:\Users\user\Documents\Files"

TYPES = {
    "Documentos": [".pdf", ".docx", ".pptx", ".txt", ".xlsx", ".ppt", ".md"],
    "Imagenes": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav"],
    "Comprimidos": [".zip", ".rar", ".7z"],
    "Ejecutables": [".exe", ".msi"],
    "Otros": []
}


def get_extension(file_name):
    return os.path.splitext(file_name)[1].lower()


def get_folder_by_extension(ext):
    for folder, extensions in TYPES.items():
        if ext in extensions:
            return folder
    return "Otros"


def ensure_directory_exists(route):
    os.makedirs(route, exist_ok=True)


def generate_name(destination_route, base_name):
    name, ext = os.path.splitext(base_name)
    candidate = base_name
    counter = 1

    while os.path.exists(os.path.join(destination_route, candidate)):
        candidate = f"{name} ({counter}){ext}"
        counter += 1
    return candidate


def move_file(origin_path, destination_path, dry_run=False):
    if dry_run:
        print(f"[SIMULACIÓN] Mover: {origin_path} a {destination_path}")
        return True
    try:
        shutil.move(origin_path, destination_path)
        print(f"Movido: {origin_path} a {destination_path}")
        return True
    except Exception as e:
        print(f"Error moviendo {origin_path} a {destination_path}: {e}")
        return False


def sort_files(origin_path, destination_base_path, dry_run=False, verbose=True):
    if not os.path.exists(origin_path):
        print(f"Error: La ruta de origen no existe: {origin_path}")
        return

    ensure_directory_exists(destination_base_path)
    elements = os.listdir(origin_path)

    if verbose:
        print(f"Analizando carpeta: {origin_path}")
        print(f"Elementos encontrados: {len(elements)}")

    for name in elements:
        file_origin_path = os.path.join(origin_path, name)

        if os.path.isfile(file_origin_path):
            ext = get_extension(name)
            folder_name = get_folder_by_extension(ext)
            destination_folder_path = os.path.join(destination_base_path, folder_name)
            ensure_directory_exists(destination_folder_path)

            new_name = generate_name(destination_folder_path, name)
            file_destination_path = os.path.join(destination_folder_path, new_name)

            move_file(file_origin_path, file_destination_path, dry_run)


if __name__ == "__main__":
    dry_run = "--dry-run" in sys.argv
    sort_files(ORIGIN, DESTINATION, dry_run=dry_run, verbose=True)
