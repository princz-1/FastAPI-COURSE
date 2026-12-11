# Python Virtual Environments

This lesson uses the same minimal FastAPI app as the introductory example, while focusing on the Python environment used to install and run project dependencies.

## Key ideas

- A **virtual environment** is an isolated Python environment for a project.
- It keeps a project's installed packages separate from other projects and the system Python installation.
- Activate the environment before installing dependencies or running project commands.
- In this project on Windows PowerShell, activation is typically `.\venv\Scripts\Activate.ps1`.
- Run Uvicorn through the selected Python with `python -m uvicorn main:app --reload`. This also avoids stale `uvicorn.exe` launchers if a virtual environment has been moved.

## Interview questions

1. **Why use a virtual environment?**  
   It isolates dependencies so projects can use different package versions without interfering with one another or the system Python.

2. **Does a virtual environment contain a separate Python installation?**  
   It provides an environment with its own executable entry point and package directory, though it may refer to a base Python installation on the machine.

3. **How do you create a virtual environment?**  
   Run `python -m venv venv` from the project folder.

4. **How do you activate a virtual environment in Windows PowerShell?**  
   Run `.\venv\Scripts\Activate.ps1`. The prompt commonly shows the environment name when it is active.

5. **How can you install a package into the active environment?**  
   Run `python -m pip install package-name` after activating the environment.

6. **Why can moving a virtual environment cause errors?**  
   Some generated scripts contain absolute paths to the original environment. If the folder moves, those launchers may point to a Python executable that no longer exists. Recreate the environment in its new location or use `python -m package` when appropriate.

