import os
from concurrent.futures import ThreadPoolExecutor

EXCLUDE_EXT = [
    ".png", ".jpg", ".jpeg", ".gif",
    ".exe", ".dll", ".zip", ".log",
    ".mp3", ".wav", ".onnx", ".bin"
]

EXCLUDE_FOLDERS = [
    "__pycache__", ".git", "node_modules",
    ".venv", "logs", "temp", "dist", "build"
]

MAX_FILES = 30


def process_file(path):
    try:
        with open(path, 'r', errors='ignore') as f:
            content = f.read()

            if len(content) > 8000:
                return None

            return {
                "file": os.path.basename(path),
                "content": content[:4000]
            }

    except Exception:
        return None


def read_files_parallel(folder):
    file_paths = []

    for root, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_FOLDERS]

        for file in files:
            if any(file.endswith(ext) for ext in EXCLUDE_EXT):
                continue
            file_paths.append(os.path.join(root, file))

    # limit files (important)
    file_paths = file_paths[:MAX_FILES]

    results = []
    with ThreadPoolExecutor(max_workers=5) as executor:
        for res in executor.map(process_file, file_paths):
            if res:
                results.append(res)

    return results


# Alias for compatibility
read_files = read_files_parallel


def build_tree(folder):
    tree = ""

    for root, dirs, files in os.walk(folder):
        level = root.replace(folder, "").count(os.sep)
        indent = " " * 4 * level
        tree += f"{indent}{os.path.basename(root)}/\n"

        subindent = " " * 4 * (level + 1)
        for f in files:
            tree += f"{subindent}{f}\n"

    return tree


def summarize_files(files):
    summary = []

    for f in files[:15]:
        name = f["file"]

        if name.endswith(".py"):
            desc = "Python logic / processing"
        elif name.endswith(".json"):
            desc = "Configuration / data file"
        elif name.endswith(".md"):
            desc = "Documentation file"
        elif name.endswith(".txt"):
            desc = "Text-based input/output"
        else:
            desc = "Supporting file"

        summary.append(f"- **{name}** → {desc}")

    return "\n".join(summary)