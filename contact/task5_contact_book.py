

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

SAVE_FILE = "contacts.json"


def load_contacts():

    if os.path.exists(SAVE_FILE):

        with open(SAVE_FILE, "r") as f:
            return json.load(f)

    return []


def save_contacts(contacts):

    with open(SAVE_FILE, "w") as f:
        json.dump(contacts, f, indent=2)


class ContactBook:

    def __init__(self, root):

        self.root = root

        self.root.title("✨ Aesthetic Contact Book ✨")

        self.root.geometry("760x570")

        self.root.configure(bg="#f8f5f2")

        self.root.resizable(False, False)

        self.contacts = load_contacts()

        self.selected_index = None

        self.build_ui()

        self.refresh_list()

    def build_ui(self):

        tk.Label(

            self.root,

            text="✨ Contact Book ✨",

            font=("Arial", 22, "bold"),

            bg="#d6ccc2",

            fg="#3d405b",

            pady=14

        ).pack(fill=tk.X)

        body = tk.Frame(
            self.root,
            bg="#f8f5f2"
        )

        body.pack(fill=tk.BOTH, expand=True, padx=14, pady=10)

        left = tk.Frame(
            body,
            bg="#f8f5f2"
        )

        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        search_frame = tk.Frame(
            left,
            bg="#f8f5f2"
        )

        search_frame.pack(fill=tk.X, pady=(0, 8))

        tk.Label(

            search_frame,

            text="🔍",

            font=("Arial", 14),

            bg="#f8f5f2"

        ).pack(side=tk.LEFT)

        self.search_var = tk.StringVar()

        self.search_var.trace_add(
            "write",
            lambda *a: self.refresh_list()
        )

        search_entry = tk.Entry(

            search_frame,

            textvariable=self.search_var,

            font=("Arial", 11),

            relief=tk.FLAT,

            bg="white",

            fg="#3d405b"

        )

        search_entry.pack(
            side=tk.LEFT,
            fill=tk.X,
            expand=True,
            padx=6,
            ipady=7
        )

        cols = ("Name", "Phone")

        self.tree = ttk.Treeview(

            left,

            columns=cols,

            show="headings",

            selectmode="browse",

            height=18
        )

        self.tree.heading("Name", text="👤 Name")
        self.tree.heading("Phone", text="📱 Phone")

        self.tree.column("Name", width=220)
        self.tree.column("Phone", width=160)

        style = ttk.Style()

        style.theme_use("default")

        style.configure(

            "Treeview",

            background="white",

            foreground="#3d405b",

            rowheight=30,

            fieldbackground="white",

            font=("Arial", 11)

        )

        style.configure(

            "Treeview.Heading",

            background="#d6ccc2",

            foreground="#3d405b",

            font=("Arial", 11, "bold")

        )

        style.map(
            "Treeview",
            background=[("selected", "#cdb4db")],
            foreground=[("selected", "white")]
        )

        sb = tk.Scrollbar(
            left,
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=sb.set
        )

        self.tree.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        sb.pack(
            side=tk.LEFT,
            fill=tk.Y
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.on_select
        )

        right = tk.Frame(

            body,

            bg="#ede0d4",

            width=280,

            padx=18,

            pady=18
        )

        right.pack(side=tk.RIGHT, fill=tk.Y, padx=(12, 0))

        right.pack_propagate(False)

        tk.Label(

            right,

            text="🌸 Contact Details",

            font=("Arial", 15, "bold"),

            bg="#ede0d4",

            fg="#3d405b"

        ).pack(anchor="w", pady=(0, 12))

        self.fields = {}

        for label, key in [

            ("Full Name", "name"),

            ("Phone Number", "phone"),

            ("Email", "email"),

            ("Address", "address")
        ]:

            tk.Label(

                right,

                text=label,

                font=("Arial", 10),

                bg="#ede0d4",

                fg="#555"

            ).pack(anchor="w", pady=(6, 2))

            var = tk.StringVar()

            entry = tk.Entry(

                right,

                textvariable=var,

                font=("Arial", 11),

                relief=tk.FLAT,

                bg="white",

                fg="#3d405b"

            )

            entry.pack(fill=tk.X, ipady=7)

            self.fields[key] = var

        buttons = [

            ("➕ Add Contact", self.add_contact),

            ("💾 Update", self.update_contact),

            ("🗑 Delete", self.delete_contact),

            ("🧹 Clear", self.clear_form)
        ]

        for text, cmd in buttons:

            tk.Button(

                right,

                text=text,

                font=("Arial", 11, "bold"),

                bg="#cdb4db",

                fg="white",

                relief=tk.FLAT,

                activebackground="#b8a2c8",

                activeforeground="white",

                cursor="hand2",

                pady=8,

                command=cmd

            ).pack(fill=tk.X, pady=5)

        self.status_var = tk.StringVar()

        tk.Label(

            self.root,

            textvariable=self.status_var,

            font=("Arial", 10),

            bg="#d6ccc2",

            fg="#3d405b",

            padx=12,

            pady=5,

            anchor="w"

        ).pack(fill=tk.X, side=tk.BOTTOM)

    def refresh_list(self, *_):

        query = self.search_var.get().lower()

        self.tree.delete(*self.tree.get_children())

        self.visible = []

        for c in self.contacts:

            if query in c["name"].lower() or query in c["phone"]:

                self.tree.insert(
                    "",
                    tk.END,
                    values=(c["name"], c["phone"])
                )

                self.visible.append(c)

        total = len(self.contacts)

        shown = len(self.visible)

        self.status_var.set(
            f"✨ Showing {shown} of {total} contacts"
        )

    # 👆 SELECT CONTACT
    def on_select(self, _=None):

        sel = self.tree.selection()

        if not sel:
            return

        idx = self.tree.index(sel[0])

        contact = self.visible[idx]

        self.selected_index = self.contacts.index(contact)

        for key, var in self.fields.items():

            var.set(contact.get(key, ""))

    def get_form(self):

        return {
            k: v.get().strip()
            for k, v in self.fields.items()
        }

    def clear_form(self):

        for var in self.fields.values():

            var.set("")

        self.selected_index = None

    def add_contact(self):

        data = self.get_form()

        if not data["name"] or not data["phone"]:

            messagebox.showwarning(
                "Missing",
                "Name and Phone are required."
            )

            return

        self.contacts.append(data)

        save_contacts(self.contacts)

        self.clear_form()

        self.refresh_list()

    def update_contact(self):

        if self.selected_index is None:

            messagebox.showwarning(
                "No Selection",
                "Select a contact first."
            )

            return

        self.contacts[self.selected_index] = self.get_form()

        save_contacts(self.contacts)

        self.refresh_list()

    def delete_contact(self):

        if self.selected_index is None:

            messagebox.showwarning(
                "No Selection",
                "Select a contact first."
            )

            return

        self.contacts.pop(self.selected_index)

        save_contacts(self.contacts)

        self.clear_form()

        self.refresh_list()


if __name__ == "__main__":

    root = tk.Tk()

    app = ContactBook(root)

    root.mainloop()
