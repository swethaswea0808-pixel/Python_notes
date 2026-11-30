# Python Programming: Beginner to Advanced

A practical learning repository for freshers. Read the theory, type the programs in VS Code, complete the exercises, then build the projects.

## Contents
- `01_Theory_Notes/` — concepts from Python basics to advanced topics
- `02_Practical_Programs/` — runnable examples
- `03_Projects/` — three mini projects
- `04_Exercises/` — practice tasks
- `05_Interview_QA/` — interview questions and answers

## Setup in VS Code (Windows)
1. Install Python from https://www.python.org/downloads/ and select **Add Python to PATH**.
2. Install VS Code from https://code.visualstudio.com/.
3. Install the Microsoft Python extension in VS Code.
4. Extract this ZIP and open the extracted folder using **File → Open Folder**.
5. Press `Ctrl+Shift+P`, choose **Python: Select Interpreter**, and select your Python installation.
6. Open **Terminal → New Terminal** and run a program, for example:
   `python 02_Practical_Programs/01_hello.py`
   If `python` is not recognized, try `py filename.py`.

## Suggested learning path
1. Setup, syntax, variables and data types
2. Operators, conditions and loops
3. Strings and collections
4. Functions, modules and file handling
5. Exceptions and OOP
6. Advanced concepts, APIs and databases
7. Testing, projects and interview practice

## Run projects
From the repository root:
```powershell
python 03_Projects/01_number_guessing/main.py
python 03_Projects/02_contact_book/main.py
python 03_Projects/03_expense_tracker/main.py
```

## Push to GitHub
Create an empty GitHub repository. Open this folder in VS Code and run:
```powershell
git init
git add .
git commit -m "Add Python learning notes and projects"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the URL with your repository URL. If `origin` already exists, use `git remote -v` to inspect it and `git remote set-url origin YOUR-REPOSITORY-URL` to update it. For HTTPS authentication, complete the Git Credential Manager browser sign-in or use a Personal Access Token when prompted; a normal GitHub password is not accepted. Never publish your token.

## Learning advice
Type each example yourself, run it, change the inputs, test invalid values, and explain the logic aloud. Use four spaces for indentation. Do not name files `random.py`, `json.py`, `math.py`, or other standard-library module names.
