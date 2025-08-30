# To-Do List Manager

A GUI-based To-Do List application built with Python's tkinter library.

## Features

- ✅ **Create Tasks**: Add new tasks with priority levels (High, Medium, Low)
- ✏️ **Update Tasks**: Edit task descriptions and priorities
- 🏁 **Track Progress**: Mark tasks as complete or incomplete
- 🗑️ **Delete Tasks**: Remove individual tasks or clear all completed tasks
- 📊 **Statistics**: View real-time statistics of your tasks
- 📈 **Visual Charts**: Interactive pie charts showing completion status and priority distribution
- 💾 **Data Persistence**: Automatically saves to JSON file
- 🎨 **Color Coding**: Visual priority indicators (red for high, yellow for medium, green for low)

## How to Run

1. Make sure you have Python installed on your system
2. Install required packages:
   ```
   pip install matplotlib
   ```
   Or install from requirements file:
   ```
   pip install -r requirements.txt
   ```
3. Navigate to the project directory
4. Run the application:
   ```
   python todo_app.py
   ```

## How to Use

### Adding Tasks
1. Type your task in the "Task" field
2. Select a priority level (High, Medium, Low)
3. Click "Add Task" or press Enter

### Managing Tasks
- **Mark Complete**: Select a task and click "Mark Complete"
- **Mark Incomplete**: Select a completed task and click "Mark Incomplete"
- **Edit Task**: Select a task and click "Edit Task" to modify its content or priority
- **Delete Task**: Select a task and click "Delete Task" to remove it permanently
- **Clear Completed**: Remove all completed tasks at once
- **Show Charts**: Click "📊 Show Charts" to view pie charts of task completion and priority distribution

### Visual Indicators
- **Red background**: High priority tasks
- **Yellow background**: Medium priority tasks
- **Green background**: Low priority tasks
- **Gray text**: Completed tasks

## Data Storage

Tasks are automatically saved to `todos.json` in the same directory as the application. This file is created automatically when you add your first task.

## Requirements

- Python 3.x (tkinter is included by default)
- matplotlib (for chart functionality)
  ```
  pip install matplotlib
  ```

## Project Structure

```
todo_list_app/
├── todo_app.py          # Main application file
├── README.md            # This file
├── requirements.txt     # Required packages
└── todos.json           # Data file (created automatically)
```
