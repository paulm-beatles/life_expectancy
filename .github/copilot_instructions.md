# Copilot Instructions

These instructions define the non-negotiable technical standards for this repository.

Copilot must follow these rules when generating code, setup steps, or documentation.

---

# 1. Package Management: uv Only

This project uses **uv** for dependency management and virtual environments.

Do NOT use:

- pip
- python -m venv
- pipenv
- poetry
- requirements.txt

All dependencies must be installed using:

```
uv add <package_name>
```

All commands must be executed using:

```
uv run <command>
```

We do NOT manually activate the virtual environment.

---

# 2. Project Structure Expectations

- The project must use `pyproject.toml`.
- Do not create a `requirements.txt` file.
- Do not generate instructions that reference pip.
- Assume the virtual environment is managed entirely by uv.

---

# 3. Canonical Setup Pattern

When generating setup instructions for a new project, follow this pattern exactly:

```
uv init
uv venv
uv add streamlit
uv run streamlit run app.py
```

---

# 4. When Generating Streamlit Apps

- Create a file named `app.py`.
- Use Streamlit best practices.
- Keep the initial version minimal and clean.
- Avoid unnecessary complexity in first drafts.

---

# 5. Instruction Style

When generating instructions for students:

- Be clear and explicit.
- Assume beginner-level familiarity with tooling.
- Avoid introducing alternative package managers.

---

Failure to follow these standards results in incorrect output for this repository.