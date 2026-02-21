import sys
from pathlib import Path
from colorama import init, Fore

init(autoreset=True)


def sorted_items(path: Path):
    """Сортує: спочатку папки, потім файли, за алфавітом."""
    return sorted(path.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))


def print_tree(path: Path, prefix: str = ""):
    if path.is_dir():
        print(f"{prefix}{Fore.CYAN}{path.name}/")
        for item in sorted_items(path):
            print_tree(item, prefix + "    ")
    else:
        print(f"{prefix}{Fore.GREEN}{path.name}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python hw03.py /шлях/до/директорії")
        sys.exit(1)

    root = Path(sys.argv[1]).resolve()

    if not root.is_dir():
        print(f"'{root}' не є директорією")
        sys.exit(1)

    print(f"{Fore.CYAN}{root.name}/")
    for item in sorted_items(root):
        print_tree(item, "    ")


if __name__ == "__main__":
    main()
