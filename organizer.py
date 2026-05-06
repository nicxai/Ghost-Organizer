import shutil, os, winreg, logging, configparser
from pathlib import Path


def get_actual_path(destination: str) -> Path:
    registry_key = (
        r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders"
    )

    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, registry_key) as key:
        value, reg_type = winreg.QueryValueEx(key, destination)

        actual_path = os.path.expandvars(value)

    return Path(actual_path)


DESKTOP = get_actual_path("Desktop")
PICTURES = get_actual_path('My Pictures')
VIDEOS = get_actual_path('My Video')
MUSIC = get_actual_path('My Music')
DOCUMENTS = get_actual_path('Personal')

DIRECTORY_MAP = (
    {
        "extensions": [".jpg", ".jpeg", ".png", ".gif", ".webp", '.jfif'],
        "base_dir": PICTURES,
    },
    {"extensions": [".mp4", ".mkv", ".mov"], "base_dir": VIDEOS},
    {
        "extensions": [".mp3", ".wav", ".flac", ".m4a", ".aac"],
        "base_dir": MUSIC,
    },
    {"extensions": [".ico", ".icns", ".svg"], "base_dir": DESKTOP / 'Icons'},
    {
        "extensions": [".pdf", ".docx", ".txt", ".xlsx"],
        "base_dir": DOCUMENTS,
    },
    {"extensions": [".zip", ".rar", ".7z"], "base_dir": DESKTOP / 'Archives'},
    {
        "extensions": [
            ".py",
            ".js",
            ".html",
            ".json",
            "css",
            "java",
            "c",
            "cpp",
            "cs",
            "ts",
            "rb",
            "php",
            "swift",
            "go",
        ],
        "base_dir": DESKTOP / 'Code',
    },
    {"extensions": [".exe", ".msi", ".dmg"], "base_dir": DESKTOP / 'Installers'},
)


def get_category_name(suffix: str):
    for info in DIRECTORY_MAP:
        if suffix in info['extensions']:
            return info['base_dir'], True

    name = suffix.replace('.', '') + ' files'
    return DESKTOP / 'Other Stuff' / name, False


def rename(path: Path) -> Path:

    if not path.exists():
        return path

    counter = 0
    pathParent = path.parent
    pathstem = path.stem
    pathsuffix = path.suffix

    while path.exists():
        path = pathParent / (f"{pathstem} ({counter}){pathsuffix}")
        counter += 1

    return path


def organise(folderpaths):

    if not isinstance(folderpaths, (list, tuple, set)):
        folderpaths = (folderpaths,)

    for folderpath in folderpaths:
        folder = Path(folderpath)
        if not folder.exists():
            continue

        for file in folder.iterdir():
            if file.is_dir():
                continue

            destination_folder, isin = get_category_name(file.suffix)

            source_folder_name = Path(folderpath).name
            destination_folder = destination_folder / source_folder_name

            destination_folder.mkdir(exist_ok=True, parents=True)

            destination = destination_folder / file.name

            if destination.exists():
                msg = f" file:\n {file} \n already exists in \n {destination} \n"
                destination = rename(destination)
                shutil.move(str(file), str(destination))
                msg += (
                    f" file:\n {file} \n was renamed and moved to \n {destination} \n"
                )
                logging.info(msg)

            else:
                shutil.move(str(file), str(destination))
                logging.info(
                    f" file:\n {file} \n was succesfully moved to \n {destination} \n"
                )


logging.basicConfig(
    filename='./organizer.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
)


def get_folders_from_config():
    config = configparser.ConfigParser()
    config.read('config.ini')

    raw_folders = config.get('SETTINGS', 'FoldersToOrganize', fallback='')

    print(raw_folders)

    if not raw_folders:
        return

    final_paths = []
    for path in raw_folders.split(','):
        if not path.strip():
            continue

        expanded_path = os.path.expandvars(path.strip())
        final_paths.append(expanded_path)

    return final_paths


if __name__ == '__main__':
    foldersToOrganize = get_folders_from_config()
    if foldersToOrganize:
        logging.info("organizer started")
        organise(foldersToOrganize)
        logging.info("organizer finished \n")
