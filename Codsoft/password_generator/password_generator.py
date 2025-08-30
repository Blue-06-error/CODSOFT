import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import secrets
import pyperclip

class PasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Password Generator")
        self.root.geometry("600x700")
        self.root.configure(bg="#f0f0f0")
        
        # Variables
        self.length_var = tk.IntVar(value=12)
        self.include_uppercase = tk.BooleanVar(value=True)
        self.include_lowercase = tk.BooleanVar(value=True)
        self.include_numbers = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=True)
        self.exclude_ambiguous = tk.BooleanVar(value=False)
        
        # Generated password
        self.generated_password = tk.StringVar()
        
        # Password history
        self.password_history = []
        
        self.setup_ui()
    
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="🔐 Password Generator", 
                               font=("Arial", 18, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Length selection frame
        length_frame = ttk.LabelFrame(main_frame, text="Password Length", padding="15")
        length_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(length_frame, text="Length:", font=("Arial", 10)).pack(side=tk.LEFT)
        
        length_scale = tk.Scale(length_frame, from_=4, to=128, orient=tk.HORIZONTAL,
                               variable=self.length_var, length=300)
        length_scale.pack(side=tk.LEFT, padx=(10, 10))
        
        self.length_label = ttk.Label(length_frame, text="12 characters", font=("Arial", 10, "bold"))
        self.length_label.pack(side=tk.LEFT)
        
        # Update length label when scale changes
        length_scale.config(command=self.update_length_label)
        
        # Character options frame
        options_frame = ttk.LabelFrame(main_frame, text="Character Options", padding="15")
        options_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Checkbutton(options_frame, text="Include Uppercase Letters (A-Z)", 
                       variable=self.include_uppercase).pack(anchor=tk.W, pady=2)
        ttk.Checkbutton(options_frame, text="Include Lowercase Letters (a-z)", 
                       variable=self.include_lowercase).pack(anchor=tk.W, pady=2)
        ttk.Checkbutton(options_frame, text="Include Numbers (0-9)", 
                       variable=self.include_numbers).pack(anchor=tk.W, pady=2)
        ttk.Checkbutton(options_frame, text="Include Symbols (!@#$%^&*)", 
                       variable=self.include_symbols).pack(anchor=tk.W, pady=2)
        ttk.Checkbutton(options_frame, text="Exclude Ambiguous Characters (0,O,l,1,I)", 
                       variable=self.exclude_ambiguous).pack(anchor=tk.W, pady=2)
        
        # Generate button
        generate_btn = ttk.Button(main_frame, text="🎲 Generate Password", 
                                 command=self.generate_password, style="Accent.TButton")
        generate_btn.pack(pady=20)
        
        # Generated password frame
        password_frame = ttk.LabelFrame(main_frame, text="Generated Password", padding="15")
        password_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Password display
        password_display = ttk.Entry(password_frame, textvariable=self.generated_password,
                                   font=("Consolas", 12), state="readonly", width=50)
        password_display.pack(fill=tk.X, pady=(0, 10))
        
        # Password action buttons
        btn_frame = ttk.Frame(password_frame)
        btn_frame.pack(fill=tk.X)
        
        ttk.Button(btn_frame, text="📋 Copy to Clipboard", 
                  command=self.copy_to_clipboard).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(btn_frame, text="💾 Save to History", 
                  command=self.save_to_history).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(btn_frame, text="🔄 Generate New", 
                  command=self.generate_password).pack(side=tk.LEFT)
        
        # Password strength indicator
        strength_frame = ttk.Frame(password_frame)
        strength_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Label(strength_frame, text="Strength:", font=("Arial", 10)).pack(side=tk.LEFT)
        self.strength_label = ttk.Label(strength_frame, text="", font=("Arial", 10, "bold"))
        self.strength_label.pack(side=tk.LEFT, padx=(5, 0))
        
        # Preset buttons frame
        preset_frame = ttk.LabelFrame(main_frame, text="Quick Presets", padding="15")
        preset_frame.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Button(preset_frame, text="Simple (8 chars, alphanumeric)", 
                  command=self.preset_simple).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(preset_frame, text="Strong (16 chars, all)", 
                  command=self.preset_strong).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(preset_frame, text="Ultra (32 chars, all)", 
                  command=self.preset_ultra).pack(side=tk.LEFT)
        
        # Password history frame
        history_frame = ttk.LabelFrame(main_frame, text="Password History", padding="15")
        history_frame.pack(fill=tk.BOTH, expand=True)
        
        # History listbox with scrollbar
        history_list_frame = ttk.Frame(history_frame)
        history_list_frame.pack(fill=tk.BOTH, expand=True)
        
        self.history_listbox = tk.Listbox(history_list_frame, font=("Consolas", 10))
        history_scrollbar = ttk.Scrollbar(history_list_frame, orient=tk.VERTICAL, 
                                         command=self.history_listbox.yview)
        self.history_listbox.configure(yscrollcommand=history_scrollbar.set)
        
        self.history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        history_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # History buttons
        history_btn_frame = ttk.Frame(history_frame)
        history_btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(history_btn_frame, text="📋 Copy Selected", 
                  command=self.copy_from_history).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(history_btn_frame, text="🗑️ Clear History", 
                  command=self.clear_history).pack(side=tk.LEFT)
    
    def update_length_label(self, value):
        """Update the length label when scale changes"""
        self.length_label.config(text=f"{value} characters")
    
    def generate_password(self):
        """Generate a password based on user settings"""
        length = self.length_var.get()
        
        # Check if at least one character type is selected
        if not any([self.include_uppercase.get(), self.include_lowercase.get(),
                   self.include_numbers.get(), self.include_symbols.get()]):
            messagebox.showwarning("Warning", "Please select at least one character type!")
            return
        
        # Build character set
        characters = ""
        
        if self.include_uppercase.get():
            chars = string.ascii_uppercase
            if self.exclude_ambiguous.get():
                chars = chars.replace('O', '').replace('I', '')
            characters += chars
        
        if self.include_lowercase.get():
            chars = string.ascii_lowercase
            if self.exclude_ambiguous.get():
                chars = chars.replace('l', '').replace('o', '')
            characters += chars
        
        if self.include_numbers.get():
            chars = string.digits
            if self.exclude_ambiguous.get():
                chars = chars.replace('0', '').replace('1', '')
            characters += chars
        
        if self.include_symbols.get():
            characters += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        # Generate password using secrets for cryptographic strength
        try:
            password = ''.join(secrets.choice(characters) for _ in range(length))
            self.generated_password.set(password)
            self.evaluate_password_strength(password)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate password: {e}")
    
    def evaluate_password_strength(self, password):
        """Evaluate and display password strength"""
        score = 0
        feedback = []
        
        # Length check
        if len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1
        else:
            feedback.append("Too short")
        
        # Character variety check
        if any(c.isupper() for c in password):
            score += 1
        else:
            feedback.append("No uppercase")
            
        if any(c.islower() for c in password):
            score += 1
        else:
            feedback.append("No lowercase")
            
        if any(c.isdigit() for c in password):
            score += 1
        else:
            feedback.append("No numbers")
            
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            score += 1
        else:
            feedback.append("No symbols")
        
        # Determine strength
        if score >= 5:
            strength = "Very Strong"
            color = "green"
        elif score >= 4:
            strength = "Strong"
            color = "blue"
        elif score >= 3:
            strength = "Medium"
            color = "orange"
        else:
            strength = "Weak"
            color = "red"
        
        self.strength_label.config(text=strength, foreground=color)
    
    def copy_to_clipboard(self):
        """Copy generated password to clipboard"""
        password = self.generated_password.get()
        if not password:
            messagebox.showwarning("Warning", "No password to copy!")
            return
        
        try:
            pyperclip.copy(password)
            messagebox.showinfo("Success", "Password copied to clipboard!")
        except:
            # Fallback method using tkinter
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            self.root.update()
            messagebox.showinfo("Success", "Password copied to clipboard!")
    
    def save_to_history(self):
        """Save current password to history"""
        password = self.generated_password.get()
        if not password:
            messagebox.showwarning("Warning", "No password to save!")
            return
        
        if password in self.password_history:
            messagebox.showinfo("Info", "Password already in history!")
            return
        
        self.password_history.append(password)
        self.history_listbox.insert(tk.END, password)
        messagebox.showinfo("Success", "Password saved to history!")
    
    def copy_from_history(self):
        """Copy selected password from history"""
        selection = self.history_listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a password from history!")
            return
        
        password = self.history_listbox.get(selection[0])
        try:
            pyperclip.copy(password)
            messagebox.showinfo("Success", "Password copied from history!")
        except:
            # Fallback method
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            self.root.update()
            messagebox.showinfo("Success", "Password copied from history!")
    
    def clear_history(self):
        """Clear password history"""
        if not self.password_history:
            messagebox.showinfo("Info", "History is already empty!")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to clear password history?"):
            self.password_history.clear()
            self.history_listbox.delete(0, tk.END)
            messagebox.showinfo("Success", "Password history cleared!")
    
    def preset_simple(self):
        """Set simple password preset"""
        self.length_var.set(8)
        self.include_uppercase.set(True)
        self.include_lowercase.set(True)
        self.include_numbers.set(True)
        self.include_symbols.set(False)
        self.exclude_ambiguous.set(True)
        self.update_length_label(8)
        self.generate_password()
    
    def preset_strong(self):
        """Set strong password preset"""
        self.length_var.set(16)
        self.include_uppercase.set(True)
        self.include_lowercase.set(True)
        self.include_numbers.set(True)
        self.include_symbols.set(True)
        self.exclude_ambiguous.set(True)
        self.update_length_label(16)
        self.generate_password()
    
    def preset_ultra(self):
        """Set ultra-strong password preset"""
        self.length_var.set(32)
        self.include_uppercase.set(True)
        self.include_lowercase.set(True)
        self.include_numbers.set(True)
        self.include_symbols.set(True)
        self.exclude_ambiguous.set(False)
        self.update_length_label(32)
        self.generate_password()

class PasswordGeneratorCLI:
    """Command-line version of the password generator"""
    
    @staticmethod
    def run():
        print("🔐 Welcome to Password Generator CLI!")
        print("=" * 40)
        
        while True:
            try:
                # Get password length
                length = int(input("\nEnter desired password length (4-128): "))
                if length < 4 or length > 128:
                    print("❌ Length must be between 4 and 128!")
                    continue
                
                # Get character options
                print("\nSelect character types to include:")
                uppercase = input("Include uppercase letters? (y/n): ").lower().startswith('y')
                lowercase = input("Include lowercase letters? (y/n): ").lower().startswith('y')
                numbers = input("Include numbers? (y/n): ").lower().startswith('y')
                symbols = input("Include symbols? (y/n): ").lower().startswith('y')
                exclude_ambiguous = input("Exclude ambiguous characters (0,O,l,1,I)? (y/n): ").lower().startswith('y')
                
                # Check if at least one option is selected
                if not any([uppercase, lowercase, numbers, symbols]):
                    print("❌ You must select at least one character type!")
                    continue
                
                # Generate password
                password = PasswordGeneratorCLI.generate_password_cli(
                    length, uppercase, lowercase, numbers, symbols, exclude_ambiguous
                )
                
                print(f"\n🎉 Generated Password: {password}")
                print(f"📏 Length: {len(password)} characters")
                
                # Evaluate strength
                strength = PasswordGeneratorCLI.evaluate_strength(password)
                print(f"💪 Strength: {strength}")
                
                # Ask if user wants to generate another
                another = input("\nGenerate another password? (y/n): ").lower()
                if not another.startswith('y'):
                    print("👋 Thanks for using Password Generator!")
                    break
                    
            except ValueError:
                print("❌ Please enter a valid number!")
            except KeyboardInterrupt:
                print("\n👋 Thanks for using Password Generator!")
                break
            except Exception as e:
                print(f"❌ An error occurred: {e}")
    
    @staticmethod
    def generate_password_cli(length, uppercase, lowercase, numbers, symbols, exclude_ambiguous):
        """Generate password for CLI version"""
        characters = ""
        
        if uppercase:
            chars = string.ascii_uppercase
            if exclude_ambiguous:
                chars = chars.replace('O', '').replace('I', '')
            characters += chars
        
        if lowercase:
            chars = string.ascii_lowercase
            if exclude_ambiguous:
                chars = chars.replace('l', '').replace('o', '')
            characters += chars
        
        if numbers:
            chars = string.digits
            if exclude_ambiguous:
                chars = chars.replace('0', '').replace('1', '')
            characters += chars
        
        if symbols:
            characters += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        return ''.join(secrets.choice(characters) for _ in range(length))
    
    @staticmethod
    def evaluate_strength(password):
        """Evaluate password strength for CLI"""
        score = 0
        
        if len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1
        
        if any(c.isupper() for c in password):
            score += 1
        if any(c.islower() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            score += 1
        
        if score >= 5:
            return "Very Strong 🟢"
        elif score >= 4:
            return "Strong 🔵"
        elif score >= 3:
            return "Medium 🟡"
        else:
            return "Weak 🔴"

def main():
    """Main function to choose between GUI and CLI"""
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--cli":
        # Run CLI version
        PasswordGeneratorCLI.run()
    else:
        # Run GUI version
        try:
            root = tk.Tk()
            app = PasswordGenerator(root)
            root.mainloop()
        except Exception as e:
            print(f"Failed to start GUI: {e}")
            print("Running CLI version instead...")
            PasswordGeneratorCLI.run()

if __name__ == "__main__":
    main()
