import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "tasks.json"

# Load tasks
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save tasks
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file)

# Add task
def add_task():
    task = task_entry.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    tasks.append(task)
    listbox.insert(tk.END, task)
    task_entry.delete(0, tk.END)

    save_tasks()

# Delete task
def delete_task():
    try:
        selected = listbox.curselection()[0]

        tasks.pop(selected)
        listbox.delete(selected)

        save_tasks()

    except:
        messagebox.showwarning("Warning", "Please select a task.")

# Main window
root = tk.Tk()
root.title("TaskFlow")
root.geometry("400x500")
root.config(bg="#f2f2f2")

tasks = load_tasks()

title = tk.Label(
    root,
    text="TaskFlow To-Do App",
    font=("Arial", 18, "bold"),
    bg="#f2f2f2"
)
title.pack(pady=10)

task_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 14)
)
task_entry.pack(pady=10)

add_button = tk.Button(
    root,
    text="Add Task",
    width=15,
    command=add_task
)
add_button.pack(pady=5)

delete_button = tk.Button(
    root,
    text="Delete Task",
    width=15,
    command=delete_task
)
delete_button.pack(pady=5)

listbox = tk.Listbox(
    root,
    width=35,
    height=15,
    font=("Arial", 12)
)
listbox.pack(pady=20)

# Show existing tasks
for task in tasks:
    listbox.insert(tk.END, task)

root.mainloop()