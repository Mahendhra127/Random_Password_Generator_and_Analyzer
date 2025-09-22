#!/usr/bin/env python3
"""
Simple Password Generator - Main Application
Showcases core Python skills: GUI, OOP, string manipulation, basic algorithms
No complex data analysis - just solid Python programming!
"""

import tkinter as tk
from tkinter import ttk, messagebox
from password_generator import PasswordGenerator
from password_analyzer import SimplePasswordChecker

class PasswordApp:
    """
    Main application class demonstrating Python OOP concepts.
    Creates a simple, user-friendly password generator with strength checking.
    """
    
    def __init__(self, root):
        """Initialize the application."""
        self.root = root
        self.root.title("Simple Password Generator")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Initialize our helper classes
        self.generator = PasswordGenerator()
        self.checker = SimplePasswordChecker()
        
        # Store generated passwords for display
        self.password_history = []
        
        # Create the GUI
        self.setup_gui()
        
    def setup_gui(self):
        """Create the user interface."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill='both', expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="🔐 Password Generator", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=(0, 20))
        
        # Password length section
        length_frame = ttk.LabelFrame(main_frame, text="Password Length", padding="10")
        length_frame.pack(fill='x', pady=(0, 15))
        
        self.length_var = tk.IntVar(value=12)
        length_scale = ttk.Scale(length_frame, from_=6, to_=30, orient='horizontal', 
                                variable=self.length_var, length=400)
        length_scale.pack()
        
        self.length_label = ttk.Label(length_frame, text="Length: 12 characters")
        self.length_label.pack(pady=(5, 0))
        length_scale.configure(command=self.update_length_display)
        
        # Character options section
        options_frame = ttk.LabelFrame(main_frame, text="Character Options", padding="10")
        options_frame.pack(fill='x', pady=(0, 15))
        
        # Checkboxes for character types
        self.use_uppercase = tk.BooleanVar(value=True)
        self.use_lowercase = tk.BooleanVar(value=True)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=False)
        
        ttk.Checkbutton(options_frame, text="Include Uppercase Letters (A-Z)", 
                       variable=self.use_uppercase).pack(anchor='w', pady=2)
        ttk.Checkbutton(options_frame, text="Include Lowercase Letters (a-z)", 
                       variable=self.use_lowercase).pack(anchor='w', pady=2)
        ttk.Checkbutton(options_frame, text="Include Numbers (0-9)", 
                       variable=self.use_digits).pack(anchor='w', pady=2)
        ttk.Checkbutton(options_frame, text="Include Symbols (!@#$%)", 
                       variable=self.use_symbols).pack(anchor='w', pady=2)
        
        # Generate button
        generate_btn = ttk.Button(main_frame, text="🎲 Generate Password", 
                                 command=self.generate_password, 
                                 style='Accent.TButton')
        generate_btn.pack(pady=15)
        
        # Password display section
        display_frame = ttk.LabelFrame(main_frame, text="Generated Password", padding="10")
        display_frame.pack(fill='x', pady=(0, 15))
        
        self.password_var = tk.StringVar()
        password_entry = ttk.Entry(display_frame, textvariable=self.password_var, 
                                  font=('Courier', 12), width=40, state='readonly')
        password_entry.pack(pady=(0, 10))
        
        # Copy button
        copy_btn = ttk.Button(display_frame, text="📋 Copy Password", 
                             command=self.copy_password)
        copy_btn.pack()
        
        # Strength display section
        strength_frame = ttk.LabelFrame(main_frame, text="Password Strength", padding="10")
        strength_frame.pack(fill='x', pady=(0, 15))
        
        self.strength_label = ttk.Label(strength_frame, text="Generate a password to see its strength", 
                                       font=('Arial', 11))
        self.strength_label.pack()
        
        self.tips_label = ttk.Label(strength_frame, text="", 
                                   font=('Arial', 9), foreground='blue')
        self.tips_label.pack(pady=(5, 0))
        
        # Password history section
        history_frame = ttk.LabelFrame(main_frame, text="Recent Passwords", padding="10")
        history_frame.pack(fill='both', expand=True)
        
        # Create listbox with scrollbar
        list_frame = ttk.Frame(history_frame)
        list_frame.pack(fill='both', expand=True)
        
        self.history_listbox = tk.Listbox(list_frame, height=6, font=('Courier', 10))
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.history_listbox.yview)
        self.history_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.history_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Clear history button
        clear_btn = ttk.Button(history_frame, text="🗑️ Clear History", 
                              command=self.clear_history)
        clear_btn.pack(pady=(10, 0))
        
    def update_length_display(self, value):
        """Update the length display when slider moves."""
        length = int(float(value))
        self.length_label.configure(text=f"Length: {length} characters")
        
    def generate_password(self):
        """Generate a new password and analyze its strength."""
        try:
            # Get settings from GUI
            length = self.length_var.get()
            options = {
                'use_uppercase': self.use_uppercase.get(),
                'use_lowercase': self.use_lowercase.get(),
                'use_digits': self.use_digits.get(),
                'use_symbols': self.use_symbols.get()
            }
            
            # Validate that at least one character type is selected
            if not any(options.values()):
                messagebox.showwarning("Invalid Settings", 
                                     "Please select at least one character type!")
                return
                
            # Generate the password
            password = self.generator.create_password(length, **options)
            
            # Display the password
            self.password_var.set(password)
            
            # Check strength and display results
            strength_result = self.checker.check_strength(password)
            self.display_strength(strength_result)
            
            # Add to history
            self.add_to_history(password, strength_result['level'])
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate password: {str(e)}")
            
    def display_strength(self, result):
        """Display password strength information."""
        level = result['level']
        score = result['score']
        
        # Color code the strength level
        colors = {
            'Very Weak': 'red',
            'Weak': 'orange',
            'Fair': 'yellow',
            'Good': 'lightgreen',
            'Strong': 'green'
        }
        
        strength_text = f"Strength: {level} ({score}/5 points)"
        self.strength_label.configure(text=strength_text, 
                                     foreground=colors.get(level, 'black'))
        
        # Show improvement tips
        if result['tips']:
            tips_text = "💡 Tips: " + ", ".join(result['tips'][:2])  # Show max 2 tips
            self.tips_label.configure(text=tips_text)
        else:
            self.tips_label.configure(text="✅ Great password!")
            
    def copy_password(self):
        """Copy the password to clipboard."""
        password = self.password_var.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Copied!", "Password copied to clipboard!")
        else:
            messagebox.showwarning("No Password", "Generate a password first!")
            
    def add_to_history(self, password, strength):
        """Add password to history list."""
        # Mask password for security (show only first 3 and last 2 characters)
        if len(password) > 5:
            masked = password[:3] + "*" * (len(password) - 5) + password[-2:]
        else:
            masked = "*" * len(password)
            
        history_item = f"{masked} ({len(password)} chars, {strength})"
        
        # Add to list and limit to 10 items
        self.password_history.append(history_item)
        if len(self.password_history) > 10:
            self.password_history.pop(0)
            
        # Update display
        self.update_history_display()
        
    def update_history_display(self):
        """Update the history listbox."""
        self.history_listbox.delete(0, tk.END)
        for item in self.password_history:
            self.history_listbox.insert(tk.END, item)
        # Scroll to bottom
        self.history_listbox.see(tk.END)
        
    def clear_history(self):
        """Clear the password history."""
        if self.password_history:
            if messagebox.askyesno("Clear History", "Clear all password history?"):
                self.password_history.clear()
                self.update_history_display()
        else:
            messagebox.showinfo("History Empty", "No history to clear!")

def main():
    """Main function to start the application."""
    print("🚀 Starting Simple Password Generator...")
    print("✅ Demonstrating core Python skills:")
    print("   • Object-Oriented Programming")
    print("   • GUI Development with Tkinter")
    print("   • String Manipulation")
    print("   • Basic Algorithms")
    print("   • Error Handling")
    
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()