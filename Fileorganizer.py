import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# Automated File Organizer
# GUI Version with Click-to-Add Folder Box

# File Categories
FILE_TYPES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".exe", ".msi"]
}


# Find Category
def get_category(extension):
    for folder, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return folder
    return "Others"


# Organize Files
def organize_files():

    folder_path = filedialog.askdirectory(
        title="Select Folder to Organize"
    )

    if not folder_path:
        return

    # prepare progress bar
    total = 0
    try:
        total = sum(1 for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f)))
    except Exception:
        total = len(os.listdir(folder_path))

    progress["maximum"] = total
    progress["value"] = 0

    moved_files = 0
    failed_files = []

    for file in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file)

        # Skip folders
        if not os.path.isfile(file_path) or os.path.islink(file_path):
            continue

        extension = os.path.splitext(file)[1]

        category = get_category(extension)

        destination_folder = os.path.join(folder_path, category)

        # Create category folder
        os.makedirs(destination_folder, exist_ok=True)

        destination = os.path.join(destination_folder, file)

        # Rename duplicate files
        if os.path.exists(destination):

            name, ext = os.path.splitext(file)
            count = 1

            while os.path.exists(destination):
                destination = os.path.join(
                    destination_folder,
                    f"{name}_{count}{ext}"
                )
                count += 1

        try:
            shutil.move(file_path, destination)
            moved_files += 1
        except (OSError, shutil.Error) as exc:
            failed_files.append(f"{file}: {exc}")

        # update progress bar
        progress["value"] += 1
        window.update_idletasks()

    if failed_files:
        status.config(text=f"Completed with {len(failed_files)} file error(s)", fg="darkorange")
        messagebox.showwarning(
            "Completed with warnings",
            f"Files organized: {moved_files}\nFiles not moved: {len(failed_files)}\n\n"
            + "\n".join(failed_files[:8])
        )
    else:
        status.config(text="✔ Organization Completed", fg="green")
        messagebox.showinfo(
            "Completed",
            f"Files organized successfully: {moved_files}\n\n"
            "The selected folder will now open."
        )

    # Open the folder on Windows only; the organizer still works on other platforms.
    if os.name == "nt":
        try:
            os.startfile(folder_path)
        except OSError as exc:
            messagebox.showwarning("Folder not opened", str(exc))


# Hover Effects
def on_enter(event):
    upload_frame.config(bg="#E8F5E9")
    icon.config(bg="#E8F5E9")
    click_label.config(bg="#E8F5E9")
    sub_label.config(bg="#E8F5E9")


def on_leave(event):
    upload_frame.config(bg="white")
    icon.config(bg="white")
    click_label.config(bg="white")
    sub_label.config(bg="white")


# GUI Window
window = tk.Tk()

window.title("Automated File Organizer")

window.geometry("700x550")

window.configure(bg="#EAF6FF")

window.resizable(False, False)

# Heading
heading = tk.Label(
    window,
    text="📂 Automated File Organizer",
    font=("Segoe UI", 24, "bold"),
    bg="#EAF6FF",
    fg="#0B5394"
)

heading.pack(pady=20)

# Description
description = tk.Label(
    window,
    text="Automatically organize your files into folders.",
    font=("Segoe UI", 12),
    bg="#EAF6FF",
    fg="#555555"
)

description.pack()

# Upload Box
upload_frame = tk.Frame(
    window,
    width=500,
    height=220,
    bg="white",
    highlightbackground="#4CAF50",
    highlightthickness=3,
    cursor="hand2"
)

upload_frame.pack(pady=35)

upload_frame.pack_propagate(False)

# Folder Icon
icon = tk.Label(
    upload_frame,
    text="📂",
    font=("Segoe UI Emoji", 50),
    bg="white"
)

icon.pack(pady=(25, 10))

# Click Text
click_label = tk.Label(
    upload_frame,
    text="CLICK HERE TO ADD FOLDER",
    font=("Segoe UI", 18, "bold"),
    fg="#2E8B57",
    bg="white"
)

click_label.pack()

# Subtitle
sub_label = tk.Label(
    upload_frame,
    text="Browse and select the folder you want to organize",
    font=("Segoe UI", 11),
    fg="gray",
    bg="white"
)

sub_label.pack(pady=8)

# Make whole box clickable
upload_frame.bind("<Button-1>", lambda e: organize_files())
icon.bind("<Button-1>", lambda e: organize_files())
click_label.bind("<Button-1>", lambda e: organize_files())
sub_label.bind("<Button-1>", lambda e: organize_files())

# Hover effect
upload_frame.bind("<Enter>", on_enter)
upload_frame.bind("<Leave>", on_leave)

icon.bind("<Enter>", on_enter)
icon.bind("<Leave>", on_leave)

click_label.bind("<Enter>", on_enter)
click_label.bind("<Leave>", on_leave)

sub_label.bind("<Enter>", on_enter)
sub_label.bind("<Leave>", on_leave)

# Status Label
status = tk.Label(
    window,
    text="Status : Waiting for folder selection...",
    font=("Segoe UI", 11, "italic"),
    bg="#EAF6FF",
    fg="blue"
)

status.pack()

# Theme toggle state and function
dark = False

def toggle_theme():
    global dark

    if not dark:
        window.configure(bg="#2C2C2C")
        heading.config(bg="#2C2C2C", fg="white")
        description.config(bg="#2C2C2C", fg="white")
        footer.config(bg="#2C2C2C", fg="white")
        status.config(bg="#2C2C2C", fg="lightgreen")
        dark = True
    else:
        window.configure(bg="#EAF6FF")
        heading.config(bg="#EAF6FF", fg="#0B5394")
        description.config(bg="#EAF6FF", fg="#555555")
        footer.config(bg="#EAF6FF", fg="gray")
        status.config(bg="#EAF6FF", fg="blue")
        dark = False

# Small toggle button

# Additional theme button (Dark Mode)
theme_btn = tk.Button(
    window,
    text="🌙 Dark ",
    command=toggle_theme
)

theme_btn.place(x=10, y=10)

progress = ttk.Progressbar(
    window,
    orient="horizontal",
    length=350,
    mode="determinate"
)

progress.pack(pady=10)

# Footer
footer = tk.Label(
    window,
    text="Python Mini Project | Automated File Organizer",
    font=("Segoe UI", 10),
    bg="#EAF6FF",
    fg="gray"
)

footer.pack(side="bottom", pady=20)

# Start GUI
window.mainloop()