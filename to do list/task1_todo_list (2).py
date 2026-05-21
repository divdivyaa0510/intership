
import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

SAVE_FILE = "todo_tasks.json"

def load_tasks():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(SAVE_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📝 To-Do List - CodSoft Task 1")
        self.root.geometry("500x580")
        self.root.configure(bg="#caf0f8")
        self.root.resizable(False, False)

        self.tasks = load_tasks()

        # ── Title ──────────────────────────────────────────
        title = tk.Label(root, text="📝 To-Do List", font=("Helvetica", 20, "bold"),
                         bg="#48cae4", fg="black", pady=12)
        title.pack(fill=tk.X)

        # ── Input Row ──────────────────────────────────────
        input_frame = tk.Frame(root, bg="#caf0f8", pady=10)
        input_frame.pack(fill=tk.X, padx=15)

        self.task_entry = tk.Entry(input_frame, font=("Helvetica", 13),
                                   width=30, relief=tk.SOLID, bd=1)
        self.task_entry.pack(side=tk.LEFT, ipady=6, padx=(0, 8))
        self.task_entry.bind("<Return>", lambda e: self.add_task())

        add_btn = tk.Button(input_frame, text="➕ Add", font=("Helvetica", 12, "bold"),
                            bg="#caf0f8", fg="black", relief=tk.FLAT,
                            padx=12, pady=6, cursor="hand2", command=self.add_task)
        add_btn.pack(side=tk.LEFT)

        # ── Filter Buttons ─────────────────────────────────
        filter_frame = tk.Frame(root, bg="#caf0f8")
        filter_frame.pack(fill=tk.X, padx=15, pady=(0, 8))

        self.filter_var = tk.StringVar(value="All")
        for label in ["All", "Pending", "Completed"]:
            rb = tk.Radiobutton(filter_frame, text=label, variable=self.filter_var,
                                value=label, font=("Helvetica", 11),
                                bg="#caf0f8", activebackground="#caf0f8",
                                command=self.refresh_list)
            rb.pack(side=tk.LEFT, padx=6)

        
        list_frame = tk.Frame(root, bg="#caf0f8")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=15)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox = tk.Listbox(list_frame, font=("Helvetica", 12),
                                  selectbackground="#caf0f8", selectforeground="black",
                                  activestyle="none", relief=tk.SOLID, bd=1,
                                  yscrollcommand=scrollbar.set, height=14)
        self.listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.listbox.yview)

        
        btn_frame = tk.Frame(root, bg="#caf0f8", pady=10)
        btn_frame.pack()

        buttons = [
            ("✅ Complete", "#48cae4", self.mark_complete),
            ("✏️ Edit",     "#48cae4", self.edit_task),
            ("🗑️ Delete",  "#48cae4", self.delete_task),
            ("🧹 Clear All","#48cae4", self.clear_all),
        ]
        for text, color, cmd in buttons:
            tk.Button(btn_frame, text=text, font=("Helvetica", 11, "bold"),
                      bg=color, fg="black", relief=tk.FLAT,
                      padx=10, pady=5, cursor="hand2", command=cmd).pack(side=tk.LEFT, padx=5)

        
        self.status_var = tk.StringVar()
        tk.Label(root, textvariable=self.status_var, font=("Helvetica", 10),
                 bg="#48cae4", fg="white", pady=4).pack(fill=tk.X, side=tk.BOTTOM)

        self.refresh_list()

    
    def filtered_tasks(self):
        f = self.filter_var.get()
        if f == "Pending":
            return [(i, t) for i, t in enumerate(self.tasks) if not t["done"]]
        if f == "Completed":
            return [(i, t) for i, t in enumerate(self.tasks) if t["done"]]
        return list(enumerate(self.tasks))

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        self.visible_indices = []
        for orig_i, task in self.filtered_tasks():
            prefix = "✅" if task["done"] else "⬜"
            self.listbox.insert(tk.END, f"  {prefix}  {task['text']}")
            if task["done"]:
                self.listbox.itemconfig(tk.END, fg="#95a5a6")
            self.visible_indices.append(orig_i)
        total = len(self.tasks)
        done  = sum(1 for t in self.tasks if t["done"])
        self.status_var.set(f"  Total: {total}  |  Completed: {done}  |  Pending: {total - done}")

    def selected_original_index(self):
        sel = self.listbox.curselection()
        if not sel:
            messagebox.showwarning("No Selection", "Please select a task first.")
            return None
        return self.visible_indices[sel[0]]

    def add_task(self):
        text = self.task_entry.get().strip()
        if not text:
            messagebox.showwarning("Empty", "Please enter a task.")
            return
        self.tasks.append({"text": text, "done": False})
        save_tasks(self.tasks)
        self.task_entry.delete(0, tk.END)
        self.refresh_list()

    def mark_complete(self):
        i = self.selected_original_index()
        if i is None: return
        self.tasks[i]["done"] = not self.tasks[i]["done"]
        save_tasks(self.tasks)
        self.refresh_list()

    def edit_task(self):
        i = self.selected_original_index()
        if i is None: return
        new_text = simpledialog.askstring("Edit Task", "Update task:",
                                          initialvalue=self.tasks[i]["text"])
        if new_text and new_text.strip():
            self.tasks[i]["text"] = new_text.strip()
            save_tasks(self.tasks)
            self.refresh_list()

    def delete_task(self):
        i = self.selected_original_index()
        if i is None: return
        if messagebox.askyesno("Delete", f"Delete: {self.tasks[i]['text']}?"):
            self.tasks.pop(i)
            save_tasks(self.tasks)
            self.refresh_list()

    def clear_all(self):
        if not self.tasks: return
        if messagebox.askyesno("Clear All", "Delete ALL tasks?"):
            self.tasks.clear()
            save_tasks(self.tasks)
            self.refresh_list()


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
