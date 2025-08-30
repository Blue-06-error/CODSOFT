# 🔐 Password Generator

A comprehensive password generator application with both GUI and CLI interfaces, designed to create strong and secure passwords with customizable options.

## Features

- 🎲 **Random Password Generation**: Uses cryptographically secure random number generation
- 📏 **Customizable Length**: Choose password length from 4 to 128 characters
- 🎯 **Character Options**: Control what types of characters to include:
  - Uppercase letters (A-Z)
  - Lowercase letters (a-z)
  - Numbers (0-9)
  - Special symbols (!@#$%^&*)
  - Option to exclude ambiguous characters (0,O,l,1,I)
- 💪 **Strength Evaluation**: Real-time password strength assessment
- 📋 **Clipboard Integration**: One-click copy to clipboard
- 📚 **Password History**: Save and manage previously generated passwords
- ⚡ **Quick Presets**: One-click presets for common password types
- 🖥️ **Dual Interface**: Both GUI and command-line versions available

## How to Run

### Prerequisites
1. Make sure you have Python 3.x installed
2. Install required packages:
   ```
   pip install pyperclip
   ```
   Or install from requirements file:
   ```
   pip install -r requirements.txt
   ```

### GUI Version (Default)
```
python password_generator.py
```

### CLI Version
```
python password_generator.py --cli
```

## How to Use

### GUI Version
1. **Set Password Length**: Use the slider to choose length (4-128 characters)
2. **Select Character Types**: Check/uncheck what types of characters to include
3. **Generate Password**: Click "🎲 Generate Password" button
4. **View Results**: See the generated password, its length, and strength rating
5. **Copy Password**: Click "📋 Copy to Clipboard" to copy the password
6. **Save to History**: Click "💾 Save to History" to store the password
7. **Use Presets**: Click preset buttons for quick common configurations

### CLI Version
1. Enter desired password length
2. Answer prompts about character types to include
3. View the generated password and its strength
4. Choose to generate another or exit

## Quick Presets

- **Simple**: 8 characters, alphanumeric only, excludes ambiguous characters
- **Strong**: 16 characters, all character types, excludes ambiguous characters  
- **Ultra**: 32 characters, all character types, includes ambiguous characters

## Password Strength Levels

- 🔴 **Weak**: Basic passwords with limited character variety
- 🟡 **Medium**: Decent passwords with some character variety
- 🔵 **Strong**: Good passwords with varied characters and good length
- 🟢 **Very Strong**: Excellent passwords with all character types and sufficient length

## Security Features

- Uses Python's `secrets` module for cryptographically secure randomization
- No password storage (history is session-only for GUI)
- Secure clipboard handling with fallback methods
- Excludes ambiguous characters option to prevent user errors

## Project Structure

```
password_generator/
├── password_generator.py   # Main application file
├── README.md              # This documentation
└── requirements.txt       # Required packages
```

## Examples

### Simple Password (8 chars, alphanumeric)
```
Abc12def
```

### Strong Password (16 chars, all types)
```
K8@mN2#pQ7$vR9!s
```

### Ultra Password (32 chars, all types)
```
P@$$w0rd!2024#Secure&Random$Gen3r@t0r
```

## Tips for Strong Passwords

1. **Length Matters**: Longer passwords are exponentially harder to crack
2. **Use All Character Types**: Mix uppercase, lowercase, numbers, and symbols
3. **Avoid Personal Information**: Don't use names, dates, or personal details
4. **Unique for Each Account**: Never reuse passwords across different services
5. **Regular Updates**: Change passwords periodically, especially for important accounts

## Technical Details

- **Algorithm**: Uses `secrets.choice()` for each character selection
- **Character Pool**: Dynamically built based on user selections
- **Strength Calculation**: Based on length and character variety
- **Clipboard**: Uses `pyperclip` with tkinter fallback
- **GUI Framework**: tkinter (built into Python)

## Troubleshooting

**GUI doesn't start?**
- The app will automatically fall back to CLI mode if GUI fails
- Make sure you have a display available (not running headlessly)

**Clipboard not working?**
- The app includes fallback clipboard methods
- On some systems, you may need to install additional clipboard tools

**Import errors?**
- Install missing packages: `pip install pyperclip`
- All other modules are part of Python's standard library
