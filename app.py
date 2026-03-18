import tkinter as tk #The library for creating user interfaces
from tkinter import messagebox, simpledialog #Used for dialogue like showing messages and asking for input
import os # allows of interaction with the file system
import json # Helps to to store data in a structural format

class ContactBook:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Book")
        self.root.geometry("500x500")

        self.contacts ={}
        self.file_path = "contact.json"
        self.load_contacts

        self.listbox = tk.Listbox(self.root, font=("Arial", 12))
        self.listbox.pack(expand = True, fill = "both", padx=10, pady=10)
        self.listbox.bind("<<ListboxSelect>>", self.show_contact_details)

        self.details_label = tk.Label(self.root, text= "Select a contact to view details", font=("Arial", 12), anchor="w")
        self.details_label.pack(fill="x", padx=10, pady=5)

        self.add_button = tk.Button(self.root, text="Add Contact", command=self.add_contact)
        self.add_button.pack(side="left", padx=10, pady=10)

        self.edit_button = tk.Button(self.root, text="Edit Contact", command=self.edit_contact, state="disabled")
        self.edit_button.pack(side="left", padx=10, pady=10)

        self.delete_button = tk.Button(self.root, text="Delete Contact", command=self.delete_contact, state="disabled")
        self.delete_button.pack(side="right", padx=10, pady=10)

        self.refresh_list()

    def load_contacts(self): 
        if os.path.exists(self.file_path):
            with open(self.file_path, "r") as file:
                self.contacts = json.load(file)
        else:
            self.contacts = {}
    
    def save_contacts(self):
        with open(self.file_path, "w") as file:
            json.dump(self.contacts, file)
    
    def refresh_list(self):
        self.listbox.delete(0,tk.END)
        for name in sorted(self.contacts.keys()):
            self.listbox.insert(tk.END,name)

    
    def show_contact_details(self, event):
        selected = self.listbox.curselection()
        if selected:
            name = self.listbox.get(selected)
            details = self.contacts[name]
            self.details_label.config(text=f"Name: {name}\nPhone: {details["phone"]}\nEmail: {details["email"]}")
            self.edit_button.config(state="normal")
            self.delete_button.config(state="normal")
        else:
            self.details_label.config(text= "Select a contact to view details")
            self.edit_button.config(state="disabled")
            self.delete_button.config(state="disabled")

    def add_contact(self):
        name = simpledialog.askstring("Add contact", "Enter Contact name:")
        if not name:
            return
        if name in self.contacts:
            messagebox.showerror("Error", "Contact already exists")
            return
        phone = simpledialog.askstring("Add contact", "Enter Phone number:")
        email = simpledialog.askstring("Add contact", "Enter email address:")
        self.contacts[name] = {"phone":phone, "email":email}
        self.save_contacts()
        self.refresh_list()

    
    def edit_contact(self):
        selected = self.listbox.curselection()
        if selected:
            name = self.listbox.get(selected)
            new_phone = simpledialog.askstring("Edit contact", "Enter new Phone number:", initialvalue=self.contacts[name]["phone"])
            new_email = simpledialog.askstring("Edit contact", "Enter new email address:", initialvalue=self.contacts[name]["email"])
            self.contacts[name] = {"phone":new_phone, "email":new_email}
            self.save_contacts()
            self.refresh_list()
    
    def delete_contact(self):
        selected = self.listbox.curselection()
        if selected:
            name = self.listbox.get(selected)
            if messagebox.askyesno("Delete Contact", f"Are you sure you want to delete '{name}'? "):
                del self.contacts[name]
                self.save_contacts()
                self.refresh_list()
                self.detail_label.config(text="Select a contact to view details")
                self.edit_button.config(state="disabled")
                self.delete_button.config(state="disabled")


if __name__ == "__main__":
    root =tk.Tk()
    app = ContactBook(root)
    root.mainloop()  