import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
import re
from datetime import datetime

class ContactManager:
    def __init__(self, root):
        self.root = root
        self.root.title("📞 Contact Manager")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f0f0f0")
        
        # Data file path
        self.data_file = "contacts.json"
        self.contacts = self.load_contacts()
        
        # Search variables
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.on_search_change)
        
        # Create main frame
        self.main_frame = ttk.Frame(root, padding="10")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        self.setup_ui()
        self.refresh_contact_list()
    
    def setup_ui(self):
        # Title
        title_label = ttk.Label(self.main_frame, text="📞 Contact Manager", 
                               font=("Arial", 18, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Tab 1: Contact List
        self.list_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.list_frame, text="📋 Contact List")
        
        # Tab 2: Add/Edit Contact
        self.form_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.form_frame, text="➕ Add Contact")
        
        self.setup_list_tab()
        self.setup_form_tab()
    
    def setup_list_tab(self):
        # Search frame
        search_frame = ttk.LabelFrame(self.list_frame, text="🔍 Search Contacts", padding="10")
        search_frame.pack(fill=tk.X, pady=(10, 15))
        
        ttk.Label(search_frame, text="Search by name or phone:").pack(side=tk.LEFT)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, font=("Arial", 10))
        search_entry.pack(side=tk.LEFT, padx=(10, 10), fill=tk.X, expand=True)
        
        clear_search_btn = ttk.Button(search_frame, text="Clear", command=self.clear_search)
        clear_search_btn.pack(side=tk.LEFT)
        
        # Contact list frame
        list_container = ttk.LabelFrame(self.list_frame, text="Contacts", padding="10")
        list_container.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Treeview for contact list
        columns = ("Name", "Phone", "Email", "Address", "Added")
        self.tree = ttk.Treeview(list_container, columns=columns, show="headings", height=20)
        
        # Configure columns
        self.tree.heading("Name", text="Name")
        self.tree.heading("Phone", text="Phone Number")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Address", text="Address")
        self.tree.heading("Added", text="Date Added")
        
        self.tree.column("Name", width=150)
        self.tree.column("Phone", width=120)
        self.tree.column("Email", width=200)
        self.tree.column("Address", width=250)
        self.tree.column("Added", width=120)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(list_container, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(list_container, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        list_container.grid_rowconfigure(0, weight=1)
        list_container.grid_columnconfigure(0, weight=1)
        
        # Double-click to edit
        self.tree.bind("<Double-1>", self.on_contact_double_click)
        
        # Action buttons frame
        action_frame = ttk.Frame(self.list_frame)
        action_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(action_frame, text="➕ Add New Contact", 
                  command=self.switch_to_add_tab).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(action_frame, text="✏️ Edit Selected", 
                  command=self.edit_selected_contact).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(action_frame, text="🗑️ Delete Selected", 
                  command=self.delete_selected_contact).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(action_frame, text="📊 Show Statistics", 
                  command=self.show_statistics).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(action_frame, text="💾 Export Contacts", 
                  command=self.export_contacts).pack(side=tk.LEFT)
        
        # Statistics label
        self.stats_label = ttk.Label(self.list_frame, text="", font=("Arial", 10))
        self.stats_label.pack(pady=(10, 0))
    
    def setup_form_tab(self):
        # Contact form
        form_container = ttk.LabelFrame(self.form_frame, text="Contact Information", padding="20")
        form_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Form variables
        self.form_name = tk.StringVar()
        self.form_phone = tk.StringVar()
        self.form_email = tk.StringVar()
        self.form_address = tk.StringVar()
        self.editing_contact = None
        
        # Create form fields
        fields = [
            ("Name*:", self.form_name),
            ("Phone Number*:", self.form_phone),
            ("Email:", self.form_email),
            ("Address:", self.form_address)
        ]
        
        self.entries = {}
        for i, (label, var) in enumerate(fields):
            ttk.Label(form_container, text=label, font=("Arial", 10)).grid(
                row=i, column=0, sticky=tk.W, pady=10, padx=(0, 10))
            
            if label == "Address:":
                # Multi-line text widget for address
                address_frame = ttk.Frame(form_container)
                address_frame.grid(row=i, column=1, sticky=(tk.W, tk.E), pady=10)
                
                self.address_text = tk.Text(address_frame, height=3, width=40, font=("Arial", 10))
                address_scroll = ttk.Scrollbar(address_frame, orient=tk.VERTICAL, command=self.address_text.yview)
                self.address_text.configure(yscrollcommand=address_scroll.set)
                
                self.address_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
                address_scroll.pack(side=tk.RIGHT, fill=tk.Y)
                
                self.entries["Address"] = self.address_text
            else:
                entry = ttk.Entry(form_container, textvariable=var, font=("Arial", 10), width=40)
                entry.grid(row=i, column=1, sticky=(tk.W, tk.E), pady=10)
                self.entries[label.replace("*:", "").replace(":", "")] = entry
        
        form_container.grid_columnconfigure(1, weight=1)
        
        # Validation labels
        self.validation_frame = ttk.Frame(form_container)
        self.validation_frame.grid(row=len(fields), column=0, columnspan=2, pady=10)
        
        self.validation_label = ttk.Label(self.validation_frame, text="* Required fields", 
                                         font=("Arial", 9), foreground="gray")
        self.validation_label.pack()
        
        # Form buttons
        button_frame = ttk.Frame(form_container)
        button_frame.grid(row=len(fields)+1, column=0, columnspan=2, pady=20)
        
        self.save_btn = ttk.Button(button_frame, text="💾 Save Contact", command=self.save_contact)
        self.save_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(button_frame, text="🔄 Clear Form", command=self.clear_form).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="❌ Cancel", command=self.cancel_edit).pack(side=tk.LEFT)
        
        # Bind Enter key to save
        self.root.bind('<Control-Return>', lambda e: self.save_contact())
    
    def load_contacts(self):
        """Load contacts from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_contacts(self):
        """Save contacts to JSON file"""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.contacts, f, indent=2, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save contacts: {e}")
    
    def validate_contact(self, name, phone, email):
        """Validate contact information"""
        errors = []
        
        # Name validation
        if not name.strip():
            errors.append("Name is required")
        elif len(name.strip()) < 2:
            errors.append("Name must be at least 2 characters")
        
        # Phone validation
        if not phone.strip():
            errors.append("Phone number is required")
        else:
            # Remove all non-digits for validation
            phone_digits = re.sub(r'\D', '', phone)
            if len(phone_digits) < 10:
                errors.append("Phone number must have at least 10 digits")
        
        # Email validation (if provided)
        if email.strip():
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, email.strip()):
                errors.append("Invalid email format")
        
        return errors
    
    def save_contact(self):
        """Save or update contact"""
        name = self.form_name.get().strip()
        phone = self.form_phone.get().strip()
        email = self.form_email.get().strip()
        address = self.address_text.get("1.0", tk.END).strip()
        
        # Validate input
        errors = self.validate_contact(name, phone, email)
        if errors:
            messagebox.showerror("Validation Error", "\n".join(errors))
            return
        
        # Check for duplicate phone numbers (excluding current contact if editing)
        for contact in self.contacts:
            if (contact['phone'] == phone and 
                (not self.editing_contact or contact['id'] != self.editing_contact['id'])):
                messagebox.showerror("Duplicate", "A contact with this phone number already exists!")
                return
        
        if self.editing_contact:
            # Update existing contact
            self.editing_contact['name'] = name
            self.editing_contact['phone'] = phone
            self.editing_contact['email'] = email
            self.editing_contact['address'] = address
            self.editing_contact['modified'] = datetime.now().strftime("%Y-%m-%d %H:%M")
            
            messagebox.showinfo("Success", "Contact updated successfully!")
        else:
            # Add new contact
            contact = {
                "id": max([c.get('id', 0) for c in self.contacts], default=0) + 1,
                "name": name,
                "phone": phone,
                "email": email,
                "address": address,
                "added": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "modified": ""
            }
            
            self.contacts.append(contact)
            messagebox.showinfo("Success", "Contact added successfully!")
        
        self.save_contacts()
        self.clear_form()
        self.refresh_contact_list()
        self.update_statistics()
        
        # Switch back to list tab
        self.notebook.select(0)
    
    def clear_form(self):
        """Clear the form fields"""
        self.form_name.set("")
        self.form_phone.set("")
        self.form_email.set("")
        self.address_text.delete("1.0", tk.END)
        self.editing_contact = None
        self.save_btn.config(text="💾 Save Contact")
        self.notebook.tab(1, text="➕ Add Contact")
    
    def cancel_edit(self):
        """Cancel editing and clear form"""
        if self.editing_contact:
            if messagebox.askyesno("Cancel", "Are you sure you want to cancel editing?"):
                self.clear_form()
        else:
            self.clear_form()
    
    def switch_to_add_tab(self):
        """Switch to add contact tab"""
        self.clear_form()
        self.notebook.select(1)
        self.entries["Name"].focus()
    
    def on_contact_double_click(self, event):
        """Handle double-click on contact"""
        self.edit_selected_contact()
    
    def edit_selected_contact(self):
        """Edit the selected contact"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a contact to edit!")
            return
        
        item = self.tree.item(selection[0])
        contact_name = item['values'][0]
        
        # Find the contact
        contact = next((c for c in self.contacts if c['name'] == contact_name), None)
        if not contact:
            messagebox.showerror("Error", "Contact not found!")
            return
        
        # Load contact data into form
        self.editing_contact = contact
        self.form_name.set(contact['name'])
        self.form_phone.set(contact['phone'])
        self.form_email.set(contact['email'])
        self.address_text.delete("1.0", tk.END)
        self.address_text.insert("1.0", contact['address'])
        
        # Update UI
        self.save_btn.config(text="💾 Update Contact")
        self.notebook.tab(1, text="✏️ Edit Contact")
        self.notebook.select(1)
        self.entries["Name"].focus()
    
    def delete_selected_contact(self):
        """Delete the selected contact"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a contact to delete!")
            return
        
        item = self.tree.item(selection[0])
        contact_name = item['values'][0]
        
        if messagebox.askyesno("Confirm Delete", 
                              f"Are you sure you want to delete '{contact_name}'?\n\nThis action cannot be undone."):
            
            # Find and remove contact
            self.contacts = [c for c in self.contacts if c['name'] != contact_name]
            self.save_contacts()
            self.refresh_contact_list()
            self.update_statistics()
            messagebox.showinfo("Success", "Contact deleted successfully!")
    
    def on_search_change(self, *args):
        """Handle search input changes"""
        self.refresh_contact_list()
    
    def clear_search(self):
        """Clear search field"""
        self.search_var.set("")
    
    def refresh_contact_list(self):
        """Refresh the contact list display"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Filter contacts based on search
        search_term = self.search_var.get().lower()
        filtered_contacts = []
        
        for contact in self.contacts:
            if (search_term in contact['name'].lower() or 
                search_term in contact['phone'].lower() or
                search_term in contact.get('email', '').lower()):
                filtered_contacts.append(contact)
        
        # Sort contacts by name
        filtered_contacts.sort(key=lambda x: x['name'].lower())
        
        # Add contacts to treeview
        for contact in filtered_contacts:
            self.tree.insert("", tk.END, values=(
                contact['name'],
                contact['phone'],
                contact.get('email', ''),
                contact.get('address', ''),
                contact.get('added', '')
            ))
        
        self.update_statistics()
    
    def update_statistics(self):
        """Update contact statistics"""
        total = len(self.contacts)
        displayed = len(self.tree.get_children())
        
        with_email = len([c for c in self.contacts if c.get('email', '').strip()])
        with_address = len([c for c in self.contacts if c.get('address', '').strip()])
        
        if self.search_var.get():
            stats_text = f"Showing {displayed} of {total} contacts | With Email: {with_email} | With Address: {with_address}"
        else:
            stats_text = f"Total Contacts: {total} | With Email: {with_email} | With Address: {with_address}"
        
        self.stats_label.config(text=stats_text)
    
    def show_statistics(self):
        """Show detailed statistics in a popup"""
        if not self.contacts:
            messagebox.showinfo("Statistics", "No contacts to analyze!")
            return
        
        total = len(self.contacts)
        with_email = len([c for c in self.contacts if c.get('email', '').strip()])
        with_address = len([c for c in self.contacts if c.get('address', '').strip()])
        complete_contacts = len([c for c in self.contacts if 
                               c.get('email', '').strip() and c.get('address', '').strip()])
        
        # Calculate domain statistics
        domains = {}
        for contact in self.contacts:
            email = contact.get('email', '').strip()
            if email and '@' in email:
                domain = email.split('@')[1].lower()
                domains[domain] = domains.get(domain, 0) + 1
        
        top_domains = sorted(domains.items(), key=lambda x: x[1], reverse=True)[:5]
        
        stats_text = f"""📊 Contact Statistics

📈 Overview:
• Total Contacts: {total}
• Contacts with Email: {with_email} ({with_email/total*100:.1f}%)
• Contacts with Address: {with_address} ({with_address/total*100:.1f}%)
• Complete Contacts (Email + Address): {complete_contacts} ({complete_contacts/total*100:.1f}%)

📧 Top Email Domains:"""
        
        for domain, count in top_domains:
            stats_text += f"\n• {domain}: {count} contacts"
        
        if not top_domains:
            stats_text += "\n• No email domains found"
        
        messagebox.showinfo("Contact Statistics", stats_text)
    
    def export_contacts(self):
        """Export contacts to a readable text file"""
        if not self.contacts:
            messagebox.showinfo("Export", "No contacts to export!")
            return
        
        try:
            export_filename = f"contacts_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            
            with open(export_filename, 'w', encoding='utf-8') as f:
                f.write("📞 CONTACT MANAGER - EXPORTED CONTACTS\n")
                f.write("=" * 50 + "\n")
                f.write(f"Export Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Total Contacts: {len(self.contacts)}\n\n")
                
                for i, contact in enumerate(sorted(self.contacts, key=lambda x: x['name'].lower()), 1):
                    f.write(f"Contact #{i}\n")
                    f.write("-" * 20 + "\n")
                    f.write(f"Name: {contact['name']}\n")
                    f.write(f"Phone: {contact['phone']}\n")
                    f.write(f"Email: {contact.get('email', 'Not provided')}\n")
                    f.write(f"Address: {contact.get('address', 'Not provided')}\n")
                    f.write(f"Added: {contact.get('added', 'Unknown')}\n")
                    if contact.get('modified'):
                        f.write(f"Modified: {contact['modified']}\n")
                    f.write("\n")
            
            messagebox.showinfo("Export Successful", 
                              f"Contacts exported successfully to:\n{export_filename}")
        
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export contacts: {e}")
    
    def view_contact_details(self):
        """View detailed contact information"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a contact to view!")
            return
        
        item = self.tree.item(selection[0])
        contact_name = item['values'][0]
        
        contact = next((c for c in self.contacts if c['name'] == contact_name), None)
        if not contact:
            return
        
        # Create detail window
        detail_window = tk.Toplevel(self.root)
        detail_window.title(f"Contact Details - {contact['name']}")
        detail_window.geometry("400x500")
        detail_window.transient(self.root)
        
        # Center window
        detail_window.update_idletasks()
        x = (detail_window.winfo_screenwidth() // 2) - (400 // 2)
        y = (detail_window.winfo_screenheight() // 2) - (500 // 2)
        detail_window.geometry(f"400x500+{x}+{y}")
        
        main_frame = ttk.Frame(detail_window, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Contact details
        ttk.Label(main_frame, text=f"👤 {contact['name']}", 
                 font=("Arial", 16, "bold")).pack(pady=(0, 20))
        
        details = [
            ("📞 Phone:", contact['phone']),
            ("📧 Email:", contact.get('email', 'Not provided')),
            ("🏠 Address:", contact.get('address', 'Not provided')),
            ("📅 Added:", contact.get('added', 'Unknown')),
        ]
        
        if contact.get('modified'):
            details.append(("✏️ Modified:", contact['modified']))
        
        for label, value in details:
            frame = ttk.Frame(main_frame)
            frame.pack(fill=tk.X, pady=5)
            
            ttk.Label(frame, text=label, font=("Arial", 10, "bold")).pack(anchor=tk.W)
            
            if label == "🏠 Address:" and value != "Not provided":
                text_widget = tk.Text(frame, height=3, wrap=tk.WORD, font=("Arial", 10))
                text_widget.pack(fill=tk.X, pady=(5, 0))
                text_widget.insert("1.0", value)
                text_widget.config(state=tk.DISABLED)
            else:
                ttk.Label(frame, text=value, font=("Arial", 10)).pack(anchor=tk.W, padx=(20, 0))
        
        # Close button
        ttk.Button(main_frame, text="Close", command=detail_window.destroy).pack(pady=20)
    
    def get_selected_contact(self):
        """Get the currently selected contact"""
        selection = self.tree.selection()
        if not selection:
            return None
        
        item = self.tree.item(selection[0])
        contact_name = item['values'][0]
        return next((c for c in self.contacts if c['name'] == contact_name), None)

def main():
    root = tk.Tk()
    app = ContactManager(root)
    
    # Add menu bar
    menubar = tk.Menu(root)
    root.config(menu=menubar)
    
    # File menu
    file_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="File", menu=file_menu)
    file_menu.add_command(label="Export Contacts", command=app.export_contacts)
    file_menu.add_separator()
    file_menu.add_command(label="Exit", command=root.quit)
    
    # View menu
    view_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="View", menu=view_menu)
    view_menu.add_command(label="Contact Details", command=app.view_contact_details)
    view_menu.add_command(label="Statistics", command=app.show_statistics)
    
    # Help menu
    help_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="Help", menu=help_menu)
    help_menu.add_command(label="About", command=lambda: messagebox.showinfo(
        "About", "📞 Contact Manager v1.0\n\nA comprehensive contact management application\nbuilt with Python and tkinter."))
    
    root.mainloop()

if __name__ == "__main__":
    main()
