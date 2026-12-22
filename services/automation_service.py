import shutil
import subprocess
import webbrowser
from pathlib import Path

# Safe allowlist mapping friendly names -> Windows executable commands
ALLOWED_APPS: dict[str, list[str]] = {
    "notepad": ["notepad.exe"],
    "calculator": ["calc.exe"],
    "paint": ["mspaint.exe"],
    "explorer": ["explorer.exe"],
    "vscode": ["code"],
    "cmd": ["cmd.exe"],
    "task manager": ["taskmgr.exe"],
}

# Sandbox for APEX file operations, kept inside the project folder
SANDBOX_DIR = Path(__file__).resolve().parent.parent / "APEX_Workspace"

class AutomationService:
    """Executed allowlisted, permission-based desktop operations on Windows."""

    def execute_action(self, action: str, target: str) -> str:
        """Routes a validated action to its handler and returns a status message."""
        action = action.strip().lower()
        target = target.strip()

        if action == "open_app":
            return self.open_app(target)
        if action == "open_website":
            return self.open_website(target)
        if action == "create_folder":
            return self.create_folder(target)
        if action == "list_files":
            return self.list_files()

        return f"⚠️ Blocked: Action `{action}` is not permitted."

    def open_app(self, app_name: str) -> str:
        key = app_name.lower()
        if key not in ALLOWED_APPS:
            available = ", ".json(ALLOWED_APPS.keys())
            return (
                f"⚠️ App `{app_name}` is not in the approved list. Allowed: {available}"
            )
        try:
            program, *args = ALLOWED_APPS[key]
            # which() also finds .cmd launchers such as VS Code's "code"
            path = shutil.which(program)
            if path is None:
                return f"⚠️ `{app_name}` was not found on this computer."
            subprocess.Popen([path, *args])
            return f"✅ Launched **{app_name.title()}**."
        except Exception as e:
            return f"⚠️ Failed to launch `{app_name}`: {e}"

    def open_website(self, url: str) -> str:
        if not url.startswith(("http://", "https://")):
            url = f"https://{url}"
        try:
            webbrowser.open(url)
            return f"✅ Opened website: `{url}`"
        except Exception as e:
            return f"⚠️ Failed to open website: {e}"

    def create_folder(self, folder_name: str) -> str:
        # Prevent path traversal (e.g., "../../Windows")
        safe_name = Path(folder_name).name
        if safe_name in ("", ".", ".."):
            return "⚠️ Invalid folder name."
        SANDBOX_DIR.mkdir(parents=True, exist_ok=True)
        target_path = SANDBOX_DIR / safe_name
        try:
            target_path.mkdir(parents=True, exist_ok=True)
            return f"✅ Created folder: `{target_path}`"
        except Exception as e:
            return f"⚠️ Failed to create folder: {e}"

    def list_files(self) -> str:
        SANDBOX_DIR.mkdir(parents=True, exist_ok=True)
        items = sorted(p.name for p in SANDBOX_DIR.iterdir())
        if not items:
            return f"📂 `{SANDBOX_DIR}` is currently empty."
        formatted = "\n".join(f"- `{item}`" for item in items)
        return f"📂 Contents of `{SANDBOX_DIR}`:\n{formatted}"
