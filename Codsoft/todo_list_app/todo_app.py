import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.patches as mpatches

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List Manager")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")
        
        # Data file path
        self.data_file = "todos.json"
        self.todos = self.load_todos()
        
        # Create main frame
        self.main_frame = ttk.Frame(root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights for responsive design
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)
        self.main_frame.rowconfigure(2, weight=1)
        
        self.setup_ui()
        self.refresh_todo_list()
    
    def setup_ui(self):
        # Title
        title_label = ttk.Label(self.main_frame, text="📝 To-Do List Manager", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Input frame
        input_frame = ttk.LabelFrame(self.main_frame, text="Add New Task", padding="10")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.columnconfigure(1, weight=1)
        
        ttk.Label(input_frame, text="Task:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.task_entry = ttk.Entry(input_frame, font=("Arial", 10))
        self.task_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 5))
        self.task_entry.bind("<Return>", lambda e: self.add_task())
        
        ttk.Label(input_frame, text="Priority:").grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(5, 0))
        self.priority_var = tk.StringVar(value="Medium")
        priority_combo = ttk.Combobox(input_frame, textvariable=self.priority_var, 
                                     values=["High", "Medium", "Low"], state="readonly")
        priority_combo.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 5), pady=(5, 0))
        
        add_btn = ttk.Button(input_frame, text="Add Task", command=self.add_task)
        add_btn.grid(row=0, column=2, rowspan=2, padx=(5, 0))
        
        # Todo list frame
        list_frame = ttk.LabelFrame(self.main_frame, text="Tasks", padding="10")
        list_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Treeview for todo list
        columns = ("Task", "Priority", "Status", "Created", "Completed")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)
        
        # Configure columns
        self.tree.heading("Task", text="Task")
        self.tree.heading("Priority", text="Priority")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Created", text="Created")
        self.tree.heading("Completed", text="Completed")
        
        self.tree.column("Task", width=300)
        self.tree.column("Priority", width=80)
        self.tree.column("Status", width=80)
        self.tree.column("Created", width=120)
        self.tree.column("Completed", width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Buttons frame
        btn_frame = ttk.Frame(self.main_frame)
        btn_frame.grid(row=3, column=0, columnspan=3, pady=(10, 0))
        
        ttk.Button(btn_frame, text="Mark Complete", command=self.mark_complete).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(btn_frame, text="Mark Incomplete", command=self.mark_incomplete).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(btn_frame, text="Edit Task", command=self.edit_task).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(btn_frame, text="Delete Task", command=self.delete_task).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(btn_frame, text="Clear Completed", command=self.clear_completed).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(btn_frame, text="📊 Show Charts", command=self.show_charts).pack(side=tk.LEFT, padx=(0, 5))
        
        # Statistics frame
        stats_frame = ttk.LabelFrame(self.main_frame, text="Statistics", padding="10")
        stats_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.stats_label = ttk.Label(stats_frame, text="", font=("Arial", 10))
        self.stats_label.pack()
        
        self.update_statistics()
    
    def load_todos(self):
        """Load todos from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_todos(self):
        """Save todos to JSON file"""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.todos, f, indent=2)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save data: {e}")
    
    def add_task(self):
        """Add a new task to the list"""
        task_text = self.task_entry.get().strip()
        if not task_text:
            messagebox.showwarning("Warning", "Please enter a task!")
            return
        
        todo = {
            "id": len(self.todos) + 1,
            "task": task_text,
            "priority": self.priority_var.get(),
            "status": "Incomplete",
            "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "completed": ""
        }
        
        self.todos.append(todo)
        self.save_todos()
        self.refresh_todo_list()
        self.update_statistics()
        
        # Clear entry
        self.task_entry.delete(0, tk.END)
        self.task_entry.focus()
        
        messagebox.showinfo("Success", "Task added successfully!")
    
    def get_selected_todo(self):
        """Get the selected todo item"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task!")
            return None
        
        item = self.tree.item(selection[0])
        task_text = item['values'][0]
        
        # Find the todo by task text and other details
        for todo in self.todos:
            if (todo['task'] == task_text and 
                todo['priority'] == item['values'][1] and
                todo['status'] == item['values'][2]):
                return todo
        return None
    
    def mark_complete(self):
        """Mark selected task as complete"""
        todo = self.get_selected_todo()
        if todo and todo['status'] == "Incomplete":
            todo['status'] = "Complete"
            todo['completed'] = datetime.now().strftime("%Y-%m-%d %H:%M")
            self.save_todos()
            self.refresh_todo_list()
            self.update_statistics()
            messagebox.showinfo("Success", "Task marked as complete!")
        elif todo and todo['status'] == "Complete":
            messagebox.showinfo("Info", "Task is already complete!")
    
    def mark_incomplete(self):
        """Mark selected task as incomplete"""
        todo = self.get_selected_todo()
        if todo and todo['status'] == "Complete":
            todo['status'] = "Incomplete"
            todo['completed'] = ""
            self.save_todos()
            self.refresh_todo_list()
            self.update_statistics()
            messagebox.showinfo("Success", "Task marked as incomplete!")
        elif todo and todo['status'] == "Incomplete":
            messagebox.showinfo("Info", "Task is already incomplete!")
    
    def edit_task(self):
        """Edit the selected task"""
        todo = self.get_selected_todo()
        if not todo:
            return
        
        # Create edit dialog
        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Task")
        edit_window.geometry("400x200")
        edit_window.transient(self.root)
        edit_window.grab_set()
        
        # Center the window
        edit_window.update_idletasks()
        x = (edit_window.winfo_screenwidth() // 2) - (400 // 2)
        y = (edit_window.winfo_screenheight() // 2) - (200 // 2)
        edit_window.geometry(f"400x200+{x}+{y}")
        
        main_frame = ttk.Frame(edit_window, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(main_frame, text="Task:").pack(anchor=tk.W)
        task_var = tk.StringVar(value=todo['task'])
        task_entry = ttk.Entry(main_frame, textvariable=task_var, width=50)
        task_entry.pack(fill=tk.X, pady=(5, 10))
        task_entry.focus()
        
        ttk.Label(main_frame, text="Priority:").pack(anchor=tk.W)
        priority_var = tk.StringVar(value=todo['priority'])
        priority_combo = ttk.Combobox(main_frame, textvariable=priority_var, 
                                     values=["High", "Medium", "Low"], state="readonly")
        priority_combo.pack(fill=tk.X, pady=(5, 20))
        
        def save_changes():
            new_task = task_var.get().strip()
            if not new_task:
                messagebox.showwarning("Warning", "Task cannot be empty!")
                return
            
            todo['task'] = new_task
            todo['priority'] = priority_var.get()
            self.save_todos()
            self.refresh_todo_list()
            self.update_statistics()
            edit_window.destroy()
            messagebox.showinfo("Success", "Task updated successfully!")
        
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X)
        
        ttk.Button(btn_frame, text="Save", command=save_changes).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(btn_frame, text="Cancel", command=edit_window.destroy).pack(side=tk.LEFT)
        
        # Bind Enter key to save
        edit_window.bind('<Return>', lambda e: save_changes())
    
    def delete_task(self):
        """Delete the selected task"""
        todo = self.get_selected_todo()
        if not todo:
            return
        
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete this task?\n\n'{todo['task']}'"):
            self.todos.remove(todo)
            self.save_todos()
            self.refresh_todo_list()
            self.update_statistics()
            messagebox.showinfo("Success", "Task deleted successfully!")
    
    def clear_completed(self):
        """Clear all completed tasks"""
        completed_tasks = [todo for todo in self.todos if todo['status'] == "Complete"]
        if not completed_tasks:
            messagebox.showinfo("Info", "No completed tasks to clear!")
            return
        
        if messagebox.askyesno("Confirm Clear", f"Are you sure you want to delete {len(completed_tasks)} completed task(s)?"):
            self.todos = [todo for todo in self.todos if todo['status'] != "Complete"]
            self.save_todos()
            self.refresh_todo_list()
            self.update_statistics()
            messagebox.showinfo("Success", f"{len(completed_tasks)} completed task(s) cleared!")
    
    def refresh_todo_list(self):
        """Refresh the todo list display"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add todos to treeview
        for todo in self.todos:
            # Color code by priority
            tags = []
            if todo['priority'] == "High":
                tags = ["high_priority"]
            elif todo['priority'] == "Medium":
                tags = ["medium_priority"]
            else:
                tags = ["low_priority"]
            
            if todo['status'] == "Complete":
                tags.append("completed")
            
            self.tree.insert("", tk.END, values=(
                todo['task'],
                todo['priority'],
                todo['status'],
                todo['created'],
                todo['completed'] if todo['completed'] else "N/A"
            ), tags=tags)
        
        # Configure tags for styling
        self.tree.tag_configure("high_priority", background="#ffcccc")
        self.tree.tag_configure("medium_priority", background="#ffffcc")
        self.tree.tag_configure("low_priority", background="#ccffcc")
        self.tree.tag_configure("completed", foreground="gray")
    
    def update_statistics(self):
        """Update the statistics display"""
        total = len(self.todos)
        completed = len([todo for todo in self.todos if todo['status'] == "Complete"])
        incomplete = total - completed
        
        high_priority = len([todo for todo in self.todos if todo['priority'] == "High" and todo['status'] == "Incomplete"])
        
        stats_text = f"Total Tasks: {total} | Completed: {completed} | Incomplete: {incomplete} | High Priority Pending: {high_priority}"
        self.stats_label.config(text=stats_text)
    
    def show_charts(self):
        """Show pie charts for task statistics"""
        if not self.todos:
            messagebox.showinfo("Info", "No tasks to display in charts!")
            return
        
        # Create chart window
        chart_window = tk.Toplevel(self.root)
        chart_window.title("Task Statistics Charts")
        chart_window.geometry("1000x600")
        chart_window.transient(self.root)
        
        # Center the window
        chart_window.update_idletasks()
        x = (chart_window.winfo_screenwidth() // 2) - (1000 // 2)
        y = (chart_window.winfo_screenheight() // 2) - (600 // 2)
        chart_window.geometry(f"1000x600+{x}+{y}")
        
        # Create matplotlib figure with subplots
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        fig.suptitle('Task Statistics Dashboard', fontsize=16, fontweight='bold')
        
        # Chart 1: Completion Status
        completed_count = len([todo for todo in self.todos if todo['status'] == "Complete"])
        incomplete_count = len([todo for todo in self.todos if todo['status'] == "Incomplete"])
        
        if completed_count > 0 or incomplete_count > 0:
            completion_labels = []
            completion_sizes = []
            completion_colors = []
            
            if completed_count > 0:
                completion_labels.append(f'Completed ({completed_count})')
                completion_sizes.append(completed_count)
                completion_colors.append('#4CAF50')  # Green
            
            if incomplete_count > 0:
                completion_labels.append(f'Incomplete ({incomplete_count})')
                completion_sizes.append(incomplete_count)
                completion_colors.append('#FF9800')  # Orange
            
            ax1.pie(completion_sizes, labels=completion_labels, colors=completion_colors, 
                   autopct='%1.1f%%', startangle=90, explode=[0.05] * len(completion_sizes))
            ax1.set_title('Task Completion Status', fontweight='bold', pad=20)
        
        # Chart 2: Priority Distribution
        high_count = len([todo for todo in self.todos if todo['priority'] == "High"])
        medium_count = len([todo for todo in self.todos if todo['priority'] == "Medium"])
        low_count = len([todo for todo in self.todos if todo['priority'] == "Low"])
        
        priority_labels = []
        priority_sizes = []
        priority_colors = []
        
        if high_count > 0:
            priority_labels.append(f'High Priority ({high_count})')
            priority_sizes.append(high_count)
            priority_colors.append('#F44336')  # Red
        
        if medium_count > 0:
            priority_labels.append(f'Medium Priority ({medium_count})')
            priority_sizes.append(medium_count)
            priority_colors.append('#FFC107')  # Yellow
        
        if low_count > 0:
            priority_labels.append(f'Low Priority ({low_count})')
            priority_sizes.append(low_count)
            priority_colors.append('#4CAF50')  # Green
        
        if priority_sizes:
            ax2.pie(priority_sizes, labels=priority_labels, colors=priority_colors, 
                   autopct='%1.1f%%', startangle=90, explode=[0.05] * len(priority_sizes))
            ax2.set_title('Task Priority Distribution', fontweight='bold', pad=20)
        
        # Adjust layout
        plt.tight_layout()
        
        # Embed the plot in tkinter window
        canvas = FigureCanvasTkAgg(fig, chart_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Add close button
        close_btn = ttk.Button(chart_window, text="Close", command=chart_window.destroy)
        close_btn.pack(pady=10)
        
        # Add summary text
        summary_frame = ttk.Frame(chart_window)
        summary_frame.pack(fill=tk.X, padx=20, pady=(0, 10))
        
        completion_rate = (completed_count / len(self.todos) * 100) if self.todos else 0
        summary_text = f"Overall Completion Rate: {completion_rate:.1f}% | Total Tasks: {len(self.todos)}"
        ttk.Label(summary_frame, text=summary_text, font=("Arial", 12, "bold")).pack()

def main():
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
