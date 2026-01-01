# Gemini CLI Session Manager

A simple utility to **list all past chat sessions** from the [Google Gemini CLI](https://github.com/google/gemini-cli) across **all your projects globally**.

Currently, the Gemini CLI only allows you to list sessions for the *current* project directory (`gemini --list-sessions`). This script scans your global history and provides a consolidated view of all your chats, regardless of where they were started.

## 🚀 Features

*   **Global History:** See chats from all your different projects in one list.
*   **Auto-Timezone:** Automatically converts timestamps to your local system time.
*   **Easy Resume:** Provides the Session ID so you can quickly `gemini --resume <ID>`.
*   **Privacy First:** Runs entirely locally. No data is sent anywhere.

## 📦 Installation

1.  **Clone this repository** (or just download the script):
    ```bash
    git clone https://github.com/yourusername/gemini-cli-session-manager.git
    cd gemini-cli-session-manager
    ```

2.  **Make it executable:**
    ```bash
    chmod +x src/list_sessions.py
    ```

3.  **(Optional) Alias it:**
    Add this to your `.bashrc` or `.zshrc` for easy access:
    ```bash
    alias ghist="python3 /path/to/gemini-cli-session-manager/src/list_sessions.py"
    ```

## ⚙️ Configuration

To see the **names** of your projects (instead of just random hash codes like `8a5edab...`), you need to tell the script where your projects are located.

1.  Open `src/list_sessions.py` in a text editor.
2.  Find the `KNOWN_PATHS` list at the top.
3.  Add the absolute paths to your project folders.

```python
# src/list_sessions.py

KNOWN_PATHS = [
    "/",
    os.path.expanduser("~"),
    "/home/username/projects/my-app",     # <--- Add your paths here
    "/home/username/work/backend-api",
]
```

## 📖 Usage

**List the 20 most recent sessions:**
```bash
python3 src/list_sessions.py
```

**List ALL sessions:**
```bash
python3 src/list_sessions.py --all
```

### Output Example
```text
DATE               | PROJECT                        | ID         | SUMMARY
---------------------------------------------------------------------------------------------------------
2026-01-01 16:16   | /                              | d7c2cf0f   | how is it possible to list all...
2026-01-01 15:23   | .../ai-brain                   | b853f20a   | my monthly backup task is comp...
2025-12-31 21:07   | .../backend-api                | ee34e632   | can you fix the login bug?
```

## 🤝 Contributing

Feel free to fork this and add more features (like interactive selection)!

## 📄 License

MIT License
