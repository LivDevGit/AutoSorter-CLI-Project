# 🧹 AutoSorter CLI

A lightweight, blazing-fast Python Command Line Interface (CLI) tool that automatically organizes your cluttered directories (like the notorious `Downloads` folder). It scans your files and neatly moves them into dedicated folders based on their file extensions.

## ✨ Features

* **Zero Dependencies:** Built entirely with Python's standard library (`pathlib`, `shutil`, `argparse`). No need to `pip install` anything.
* **Smart Categorization:** Automatically routes PDFs, Word Documents, Images, Archives, and Executables to their proper homes in your user directory.
* **Global Command:** Can be installed globally so you can just type `autosort` from anywhere in your terminal.
* **Customizable Target:** Sorts `~/Downloads` by default, but can target any folder using the `-s` flag.
* **Safe Operations:** Automatically creates destination directories if they don't exist and skips folders to prevent nested messes.

---

## 🚀 Installation (Linux / macOS)

You can easily set this up on your system in just a few steps:

**1. Clone the repository:**
```bash
git clone [https://github.com/LivDevGit/autosorter-cli.git](https://github.com/LivDevGit/autosorter-cli.git)
cd autosorter-cli
```

**2. Make the script executable:**
```bash
chmod +x autosort.py
```

**3. Install it globally:**
Create a symbolic link in your local binaries folder so you can run it from anywhere:
```bash
mkdir -p ~/.local/bin
ln -s $(pwd)/autosort.py ~/.local/bin/autosort
```

**4. Reload your terminal:**
Close and reopen your terminal, or simply run:
```bash
source ~/.bashrc
```

---

## 💻 Usage

Once installed globally, you can use the tool from anywhere.

**1. Organize the default folder (`~/Downloads`):**
Simply open your terminal and run:
```bash
autosort
```

**2. Target a specific folder:**
If you want to organize your Desktop or any other directory, use the `-s` (source) argument:
```bash
autosort -s ~/Desktop
```
*(Tip: You can use absolute paths too, like `/home/liviu/Documents/MyMessyFolder`)*

**3. Help Menu:**
To see all available commands and arguments, run:
```bash
autosort --help
```

---

## ⚙️ Customization

Want to add new file types or change where they go? It's incredibly easy. 
Open the `autosort.py` file in any text editor and modify the `CATEGORIES` dictionary at the top of the script. 

For example, to add a new category for Music:
```python
"Music": {
    "extensions": ['.mp3', '.wav', '.flac'],
    "dest": HOME / "Music"
}
```
Save the file, and your global `autosort` command will immediately learn the new rule!

---

## 📝 License

**MIT License**

Copyright (c) 2026 LivDevGit

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
