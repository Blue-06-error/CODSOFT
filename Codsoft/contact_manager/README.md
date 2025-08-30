# 📞 Contact Manager

A comprehensive contact management application built with Python's tkinter library, featuring full CRUD operations, search functionality, and data export capabilities.

## Features

- 👤 **Contact Storage**: Store name, phone number, email, and address for each contact
- ➕ **Add Contacts**: Easy-to-use form for adding new contacts with validation
- 📋 **View Contact List**: Display all contacts in a sortable, searchable table
- 🔍 **Search Function**: Real-time search by name, phone number, or email
- ✏️ **Update Contacts**: Edit existing contact details with form validation
- 🗑️ **Delete Contacts**: Remove contacts with confirmation dialog
- 📊 **Statistics**: View contact statistics and email domain analysis
- 💾 **Data Persistence**: Automatic saving to JSON file with UTF-8 support
- 📤 **Export**: Export contacts to formatted text file
- 🎨 **User-Friendly Interface**: Clean, tabbed interface with intuitive navigation

## How to Run

1. Make sure you have Python 3.x installed
2. Navigate to the project directory
3. Run the application:
   ```
   python contact_manager.py
   ```

## How to Use

### Adding Contacts
1. Click "➕ Add New Contact" or go to the "Add Contact" tab
2. Fill in the required fields (Name* and Phone Number*)
3. Optionally add Email and Address
4. Click "💾 Save Contact" or press Ctrl+Enter

### Viewing Contacts
- All contacts are displayed in the "📋 Contact List" tab
- Double-click any contact to edit it
- Use the search box to filter contacts by name, phone, or email

### Searching Contacts
1. Type in the search box to filter contacts in real-time
2. Search works across name, phone number, and email fields
3. Click "Clear" to reset the search

### Updating Contacts
1. Select a contact from the list
2. Click "✏️ Edit Selected" or double-click the contact
3. Modify the information in the form
4. Click "💾 Update Contact" to save changes

### Deleting Contacts
1. Select a contact from the list
2. Click "🗑️ Delete Selected"
3. Confirm the deletion in the dialog

### Additional Features
- **📊 Show Statistics**: View detailed contact analytics
- **💾 Export Contacts**: Export all contacts to a text file
- **Menu Bar**: Access additional features through File, View, and Help menus

## Data Validation

### Required Fields
- **Name**: Must be at least 2 characters long
- **Phone Number**: Must contain at least 10 digits

### Optional Fields
- **Email**: Validated for proper email format if provided
- **Address**: Free-form text field for address information

### Duplicate Prevention
- Phone numbers must be unique across all contacts
- Duplicate phone numbers are automatically detected and prevented

## Data Storage

Contacts are automatically saved to `contacts.json` in the same directory as the application. The file uses UTF-8 encoding to support international characters.

### Contact Data Structure
```json
{
  "id": 1,
  "name": "John Doe",
  "phone": "+1-555-123-4567",
  "email": "john.doe@example.com",
  "address": "123 Main Street\nAnytown, ST 12345",
  "added": "2024-01-15 10:30",
  "modified": "2024-01-20 14:45"
}
```

## Keyboard Shortcuts

- **Ctrl+Enter**: Save contact (when in form)
- **Double-click**: Edit contact (in contact list)

## Export Feature

The export function creates a formatted text file with:
- Export timestamp
- Complete contact information
- Organized, readable format
- UTF-8 encoding for international characters

## Statistics

View comprehensive analytics including:
- Total contact count
- Contacts with email addresses
- Contacts with physical addresses
- Complete contact profiles
- Top email domains

## Project Structure

```
contact_manager/
├── contact_manager.py   # Main application file
├── README.md           # This documentation
└── contacts.json       # Data file (created automatically)
```

## Requirements

- Python 3.x (tkinter is included by default)
- No additional packages required
- All dependencies are part of Python's standard library

## Interface Overview

### Tab 1: Contact List
- Search functionality at the top
- Sortable table showing all contacts
- Action buttons for common operations
- Real-time statistics at the bottom

### Tab 2: Add/Edit Contact
- Clean form layout with validation
- Required field indicators
- Multi-line address field
- Save/Clear/Cancel buttons

### Menu Bar
- **File**: Export contacts, Exit application
- **View**: Contact details, Statistics
- **Help**: About information

## Tips for Use

1. **Required Fields**: Name and phone number are mandatory
2. **Phone Format**: Any format accepted (digits are extracted for validation)
3. **Email Validation**: Automatic format checking when email is provided
4. **Search**: Type to search across name, phone, and email instantly
5. **Double-click**: Quick way to edit any contact
6. **Export**: Regular backups recommended using the export feature

## Error Handling

- Input validation with clear error messages
- Graceful handling of file I/O errors
- Duplicate detection and prevention
- Confirmation dialogs for destructive actions
- Automatic fallback for data corruption

## Security Features

- UTF-8 encoding for international character support
- Input sanitization and validation
- Safe file handling with proper encoding
- No sensitive data exposure in error messages
