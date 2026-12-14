import os
import threading
import tkinter as tk
from tkinter import scrolledtext
import urllib.request
import zipfile

# --- CONFIGURATION ---
GITHUB_ZIP_URL = "https://github.com"
ZIP_FILENAME = "downloaded_repo.zip"
EXTRACT_FOLDER = "./extracted_repo"


class InstallerApp:

    def __init__(self, root):
        self.root = root
        self.root.title("GitHub Repository Installer")
        self.root.geometry("500x350")
        self.root.resizable(False, False)

        # Install Button
        self.install_btn = tk.Button(
            root,
            text="Install",
            font=("Arial", 12, "bold"),
            bg="#2ea44f",
            fg="white",
            padx=20,
            pady=8,
            command=self.start_installation,
        )
        self.install_btn.pack(pady=15)

        # Log Output Area
        self.log_area = scrolledtext.ScrolledText(
            root,
            width=58,
            height=15,
            state="disabled",
            font=("Consolas", 9),
            bg="#1e1e1e",
            fg="#d4d4d4",
        )
        self.log_area.pack(padx=10, pady=5)

    def log(self, message):
        """Safely inserts log messages into the text box."""
        self.log_area.config(state="normal")
        self.log_area.insert(tk.END, message + "\n")
        self.log_area.see(tk.END)  # Auto-scroll to the bottom
        self.log_area.config(state="disabled")

    def start_installation(self):
        """Disables the button and starts the background thread."""
        self.install_btn.config(state="disabled", text="Installing...")
        threading.Thread(target=self.run_process, daemon=True).start()

    def run_process(self):
        """Handles downloading and unpacking with live status updates."""
        # Step 1: Downloading
        self.log("[INFO] Starting download from GitHub...")
        try:
            urllib.request.urlretrieve(GITHUB_ZIP_URL, ZIP_FILENAME)
            self.log("[SUCCESS] Download completed successfully.\n")
        except Exception as e:
            self.log(f"[ERROR] Download failed: {e}")
            self.reset_button()
            return

        # Step 2: Unpacking
        self.log("[INFO] Unpacking .zip archive...")
        try:
            with zipfile.ZipFile(ZIP_FILENAME, "r") as zip_ref:
                zip_ref.extractall(EXTRACT_FOLDER)
            self.log(f"[SUCCESS] Unpacked successfully to '{EXTRACT_FOLDER}'.\n")
        except Exception as e:
            self.log(f"[ERROR] Unpacking failed: {e}")
            self.reset_button()
            return

        # Step 3: Cleanup
        try:
            if os.path.exists(ZIP_FILENAME):
                os.remove(ZIP_FILENAME)
            self.log("[DONE] Temporary files cleaned up. Installation finished!")
        except Exception as e:
            self.log(f"[WARNING] Could not delete temporary zip: {e}")

        self.install_btn.config(text="Installed", bg="#555555")

    def reset_button(self):
        """Re-enables the button if an error occurs."""
        self.install_btn.config(state="normal", text="Retry Install")


if __name__ == "__main__":
    root = tk.Tk()
    app = InstallerApp(root)
    root.mainloop()