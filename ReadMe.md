# CRM System - Modern Desktop Application

A modern, feature-rich Customer Relationship Management (CRM) desktop application built with Python and PyQt5.

![CRM System](https://img.shields.io/badge/Version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8%2B-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)


## Features

### Core Modules
- **Contact Management** - Complete contact database with search and filtering
- **Sales Pipeline** - Track deals through various stages with probability scoring
- **Task Tracking** - Manage tasks with priorities, due dates, and assignments
- **Reporting Dashboard** - Visual analytics with charts and key metrics

### Modern UI/UX
- **Sleek Design** - Modern card-based interface with professional color scheme
- **Responsive Layout** - Adaptive design that works on different screen sizes
- **Dark/Light Theme** - Beautiful gradient colors and consistent styling
- **Intuitive Navigation** - Tab-based interface with clear visual hierarchy

### Data Management
- **SQLite Database** - Local, fast, and reliable data storage
- **Data Export** - Export contacts and reports
- **Backup System** - Automatic database backups
- **Search & Filter** - Advanced data filtering capabilities

## Screenshots

![Contact Management Page](images/001.png)
![Sale Pipeline Page](images/002.png)
![Task Tracking Page](images/003.png)
![Report Dashboadr Page](images/004.png)


## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Method 1: Using Pre-built Executable
1. Download the latest `CRM_System.exe` from [Releases](#)
2. Double-click to run (no installation required)
3. The application will create necessary database files automatically

### Method 2: From Source Code
```bash
# Clone the repository
git clone https://github.com/DevilEye007/CRM-System.git
cd CRM-System

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Dependencies
All dependencies are listed in `requirements.txt`:
```text
PyQt5
matplotlib
numpy
```

## Usage

### Getting Started
1. **Launch the Application** - Run `CRM_System.exe` or `python main.py`
2. **Add Contacts** - Start by adding your first contact in the Contact Management tab
3. **Create Deals** - Add sales opportunities linked to contacts
4. **Manage Tasks** - Create and assign tasks with due dates
5. **View Reports** - Monitor performance in the Reporting Dashboard

### Contact Management
- Add new contacts with detailed information
- Edit existing contact details
- Search and filter contacts
- Export contact lists

### Sales Pipeline
- Track deals through stages: Prospecting → Qualification → Proposal → Negotiation → Closed Won/Lost
- Set deal values and probabilities
- Monitor expected close dates
- Add notes and attachments

### Task Tracking
- Create tasks with titles, descriptions, and due dates
- Set priorities: Low, Medium, High, Critical
- Track status: Not Started, In Progress, Completed, On Hold
- Assign tasks to team members

### Reporting Dashboard
- Real-time key metrics
- Sales pipeline visualization
- Task status distribution
- Performance analytics

**Python:**
```bash
python main.py
```

## Project Structure

```
crm-system/
|
├── main.py                       # Main application entry point
├── requirements.txt              # Python dependencies
├── crm_database.db               # SQLite database (auto-created)
└── README.md                     # This file
```

## Configuration

### Database Configuration
The application uses SQLite and automatically creates:
- `contacts` table - Contact information
- `sales_pipeline` table - Deal tracking
- `tasks` table - Task management

### Customization
You can customize:
- Color scheme in `COLORS` dictionary
- Font sizes in style sheets
- Tab names and icons
- Database fields

## Troubleshooting

### Common Issues

**Application won't start:**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check if Python 3.8+ is installed
- Verify database file permissions

**Missing icons or styling:**
- Run the application from the correct directory
- Ensure all image files are in the same folder as the executable

**Database errors:**
- The application will create a new database if missing
- Check write permissions in the application directory


### Getting Help
1. Check the [Issues](https://github.com/DevilEye007/CRM-System/issues) page
2. Create a new issue with:
   - Your operating system
   - Python version
   - Error messages
   - Steps to reproduce

## Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Development Setup
```bash
# Fork and clone the repository
git clone https://github.com/yourusername/crm-system.git
cd crm-system


# Install development dependencies
pip install -r requirements.txt
```

### Code Style
- Follow PEP 8 guidelines
- Use meaningful variable names
- Add comments for complex logic
- Update documentation when changing features

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [PyQt5](https://www.riverbankcomputing.com/software/pyqt/) for the GUI
- Charts powered by [Matplotlib](https://matplotlib.org/)
- Icons from [Feather Icons](https://feathericons.com/)
- Color scheme inspired by modern design principles

## Support

If you encounter any problems or have questions:

1. **Check Documentation** - Review this README and code comments
2. **Search Issues** - Look for similar problems in the issue tracker
3. **Create Issue** - Open a new issue with detailed information
4. **Email Support** - Contact fs6700408@gmail.com

---