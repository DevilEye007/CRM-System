# main.py
import sys
import sqlite3
from datetime import datetime, date
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QTabWidget, QTableWidget, QTableWidgetItem,
                             QPushButton, QLabel, QLineEdit, QTextEdit, QComboBox,
                             QDateEdit, QSpinBox, QFormLayout, QGroupBox, QMessageBox,
                             QHeaderView, QSplitter, QFrame, QProgressBar, QScrollArea,
                             QDialog, QDialogButtonBox)
from PyQt5.QtCore import Qt, QDate, QPropertyAnimation, QEasingCurve, pyqtProperty
from PyQt5.QtGui import QFont, QIcon, QPalette, QColor, QLinearGradient, QPainter
from PyQt5.QtCore import pyqtProperty, QPropertyAnimation, QEasingCurve
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import numpy as np

# Software Information
SOFTWARE_INFO = {
    'name': 'CRM Pro',
    'version': '1.0.0',
    'developer': 'Faizan Sultan',
    'company': 'Deslog',
    'year': '2025',
    'website': 'https://faizan-posrfolio.vercel.app',
    'email': 'fs6700408@gmail.com'
}

# Modern Color Scheme
COLORS = {
    'primary': '#4361ee',
    'secondary': '#3f37c9',
    'success': '#4cc9f0',
    'danger': '#f72585',
    'warning': '#f8961e',
    'info': '#4895ef',
    'dark': '#1e1e2d',
    'light': '#f8f9fa',
    'background': '#f5f7fb',
    'card': '#ffffff',
    'text_primary': '#2d3748',
    'text_secondary': '#718096'
}

class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"About {SOFTWARE_INFO['name']}")
        self.setFixedSize(400, 300)
        self.setModal(True)
        
        layout = QVBoxLayout()
        
        # Software icon/logo placeholder
        logo_label = QLabel(SOFTWARE_INFO['name'])
        logo_label.setAlignment(Qt.AlignCenter)
        logo_label.setStyleSheet(f"""
            QLabel {{
                font-size: 24px;
                font-weight: bold;
                color: {COLORS['primary']};
                padding: 20px;
                background-color: {COLORS['light']};
                border-radius: 10px;
                margin: 10px;
            }}
        """)
        
        # Version info
        version_label = QLabel(f"Version {SOFTWARE_INFO['version']}")
        version_label.setAlignment(Qt.AlignCenter)
        version_label.setStyleSheet(f"font-size: 14px; color: {COLORS['text_secondary']};")
        
        # Developer info
        developer_label = QLabel(f"Developed by {SOFTWARE_INFO['developer']}")
        developer_label.setAlignment(Qt.AlignCenter)
        developer_label.setStyleSheet(f"font-size: 12px; color: {COLORS['text_secondary']};")
        
        # Company info
        company_label = QLabel(f"© {SOFTWARE_INFO['year']} {SOFTWARE_INFO['company']}")
        company_label.setAlignment(Qt.AlignCenter)
        company_label.setStyleSheet(f"font-size: 11px; color: {COLORS['text_secondary']}; margin-top: 10px;")
        
        # Contact info
        contact_label = QLabel(f"{SOFTWARE_INFO['email']}\n{SOFTWARE_INFO['website']}")
        contact_label.setAlignment(Qt.AlignCenter)
        contact_label.setStyleSheet(f"font-size: 11px; color: {COLORS['text_secondary']}; margin-top: 5px;")
        
        # OK button
        button_box = QDialogButtonBox(QDialogButtonBox.Ok)
        button_box.accepted.connect(self.accept)
        button_box.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['primary']};
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
                min-width: 80px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['secondary']};
            }}
        """)
        
        layout.addWidget(logo_label)
        layout.addWidget(version_label)
        layout.addWidget(developer_label)
        layout.addWidget(company_label)
        layout.addWidget(contact_label)
        layout.addStretch()
        layout.addWidget(button_box)
        
        self.setLayout(layout)
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['card']};
                border-radius: 12px;
            }}
        """)

class ModernButton(QPushButton):
    def __init__(self, text, color=COLORS['primary'], hover_color=COLORS['secondary']):
        super().__init__(text)
        self._color = color
        self._hover_color = hover_color
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedHeight(40)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {color};
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 14px;
                padding: 8px 16px;
            }}
            QPushButton:hover {{
                background-color: {hover_color};
            }}
            QPushButton:pressed {{
                background-color: {COLORS['secondary']};
            }}
            QPushButton:disabled {{
                background-color: #cbd5e0;
                color: #718096;
            }}
        """)

class ModernLineEdit(QLineEdit):
    def __init__(self, placeholder=""):
        super().__init__()
        self.setPlaceholderText(placeholder)
        self.setFixedHeight(40)
        self.setStyleSheet(f"""
            QLineEdit {{
                border: 2px solid #e2e8f0;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 14px;
                background-color: {COLORS['card']};
                color: {COLORS['text_primary']};
            }}
            QLineEdit:focus {{
                border-color: {COLORS['primary']};
            }}
        """)

class ModernComboBox(QComboBox):
    def __init__(self):
        super().__init__()
        self.setFixedHeight(40)
        self.setStyleSheet(f"""
            QComboBox {{
                border: 2px solid #e2e8f0;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 14px;
                background-color: {COLORS['card']};
                color: {COLORS['text_primary']};
            }}
            QComboBox:focus {{
                border-color: {COLORS['primary']};
            }}
            QComboBox::drop-down {{
                border: none;
            }}
            QComboBox::down-arrow {{
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid {COLORS['text_secondary']};
                width: 0px;
                height: 0px;
            }}
        """)

class ModernTextEdit(QTextEdit):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"""
            QTextEdit {{
                border: 2px solid #e2e8f0;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 14px;
                background-color: {COLORS['card']};
                color: {COLORS['text_primary']};
            }}
            QTextEdit:focus {{
                border-color: {COLORS['primary']};
            }}
        """)

class ModernDateEdit(QDateEdit):
    def __init__(self):
        super().__init__()
        self.setFixedHeight(40)
        self.setCalendarPopup(True)
        self.setStyleSheet(f"""
            QDateEdit {{
                border: 2px solid #e2e8f0;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 14px;
                background-color: {COLORS['card']};
                color: {COLORS['text_primary']};
            }}
            QDateEdit:focus {{
                border-color: {COLORS['primary']};
            }}
        """)

class ModernSpinBox(QSpinBox):
    def __init__(self):
        super().__init__()
        self.setFixedHeight(40)
        self.setStyleSheet(f"""
            QSpinBox {{
                border: 2px solid #e2e8f0;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 14px;
                background-color: {COLORS['card']};
                color: {COLORS['text_primary']};
            }}
            QSpinBox:focus {{
                border-color: {COLORS['primary']};
            }}
        """)

class ModernTableWidget(QTableWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"""
            QTableWidget {{
                background-color: {COLORS['card']};
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                gridline-color: #e2e8f0;
                font-size: 14px;
            }}
            QTableWidget::item {{
                padding: 8px;
                border-bottom: 1px solid #e2e8f0;
            }}
            QTableWidget::item:selected {{
                background-color: {COLORS['primary']};
                color: white;
            }}
            QHeaderView::section {{
                background-color: {COLORS['primary']};
                color: white;
                padding: 8px;
                border: none;
                font-weight: bold;
            }}
            QTableWidget::corner {{
                background-color: {COLORS['primary']};
            }}
        """)
        self.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

class ModernCard(QFrame):
    def __init__(self, title="", content_widget=None):
        super().__init__()
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['card']};
                border-radius: 12px;
                border: 1px solid #e2e8f0;
            }}
        """)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        if title:
            title_label = QLabel(title)
            title_label.setStyleSheet(f"""
                QLabel {{
                    color: {COLORS['text_primary']};
                    font-size: 18px;
                    font-weight: bold;
                    padding-bottom: 5px;
                    border-bottom: 2px solid {COLORS['primary']};
                }}
            """)
            layout.addWidget(title_label)
        
        if content_widget:
            layout.addWidget(content_widget)
        
        self.setLayout(layout)

class DatabaseManager:
    def __init__(self):
        self.conn = sqlite3.connect('crm_database.db', check_same_thread=False)
        self.create_tables()
    
    def create_tables(self):
        cursor = self.conn.cursor()
        
        # Contacts table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT,
                phone TEXT,
                company TEXT,
                position TEXT,
                created_date TEXT
            )
        ''')
        
        # Sales pipeline table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sales_pipeline (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contact_id INTEGER,
                deal_name TEXT NOT NULL,
                value REAL,
                stage TEXT,
                probability INTEGER,
                expected_close_date TEXT,
                notes TEXT,
                created_date TEXT,
                FOREIGN KEY (contact_id) REFERENCES contacts (id)
            )
        ''')
        
        # Tasks table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                due_date TEXT,
                priority TEXT,
                status TEXT,
                assigned_to TEXT,
                created_date TEXT
            )
        ''')
        
        self.conn.commit()
    
    def execute_query(self, query, params=()):
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        self.conn.commit()
        return cursor
    
    def fetch_all(self, query, params=()):
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        return cursor.fetchall()

class ContactManagementTab(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self.init_ui()
        self.load_contacts()
    
    def init_ui(self):
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Left side - Form Card
        form_card = ModernCard("Contact Information")
        form_layout = QFormLayout()
        form_layout.setSpacing(8)
        form_layout.setLabelAlignment(Qt.AlignRight)

        self.name_input = ModernLineEdit("Enter full name")
        self.name_input.setFixedHeight(32)
        self.email_input = ModernLineEdit("Enter email address")
        self.email_input.setFixedHeight(32)
        self.phone_input = ModernLineEdit("Enter phone number")
        self.phone_input.setFixedHeight(32)
        self.company_input = ModernLineEdit("Enter company name")
        self.company_input.setFixedHeight(32)
        self.position_input = ModernLineEdit("Enter job position")
        self.position_input.setFixedHeight(32)

        form_layout.addRow("Name:", self.name_input)
        form_layout.addRow("Email:", self.email_input)
        form_layout.addRow("Phone:", self.phone_input)
        form_layout.addRow("Company:", self.company_input)
        form_layout.addRow("Position:", self.position_input)

        # Buttons with reduced height
        button_layout = QHBoxLayout()
        self.add_btn = ModernButton("Add Contact", COLORS['success'])
        self.add_btn.setFixedHeight(32)
        self.update_btn = ModernButton("Update Contact", COLORS['info'])
        self.update_btn.setFixedHeight(32)
        self.delete_btn = ModernButton("Delete Contact", COLORS['danger'])
        self.delete_btn.setFixedHeight(32)
        self.clear_btn = ModernButton("Clear Form", COLORS['warning'])
        self.clear_btn.setFixedHeight(32)
        
        self.add_btn.clicked.connect(self.add_contact)
        self.update_btn.clicked.connect(self.update_contact)
        self.delete_btn.clicked.connect(self.delete_contact)
        self.clear_btn.clicked.connect(self.clear_form)
        
        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.update_btn)
        button_layout.addWidget(self.delete_btn)
        button_layout.addWidget(self.clear_btn)
        
        form_layout.addRow(button_layout)
        form_card.layout().addLayout(form_layout)
        
        # Right side - Table Card
        table_card = ModernCard("Contacts List")
        table_layout = QVBoxLayout()
        
        self.contacts_table = ModernTableWidget()
        self.contacts_table.setColumnCount(6)
        self.contacts_table.setHorizontalHeaderLabels(["ID", "Name", "Email", "Phone", "Company", "Position"])
        self.contacts_table.cellClicked.connect(self.load_contact_data)
        
        table_layout.addWidget(self.contacts_table)
        table_card.layout().addLayout(table_layout)
        
        # Split layout
        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(form_card)
        splitter.addWidget(table_card)
        splitter.setSizes([400, 600])
        splitter.setStyleSheet(f"""
            QSplitter::handle {{
                background-color: {COLORS['primary']};
                width: 3px;
                border-radius: 1px;
            }}
        """)
        
        main_layout.addWidget(splitter)
        self.setLayout(main_layout)
    
    def load_contacts(self):
        self.contacts_table.setRowCount(0)
        contacts = self.db_manager.fetch_all("SELECT * FROM contacts ORDER BY name")
        
        for row, contact in enumerate(contacts):
            self.contacts_table.insertRow(row)
            for col, data in enumerate(contact):
                item = QTableWidgetItem(str(data))
                self.contacts_table.setItem(row, col, item)
    
    def add_contact(self):
        name = self.name_input.text().strip()
        if not name:
            self.show_message("Warning", "Name is required!", COLORS['warning'])
            return
        
        self.db_manager.execute_query(
            "INSERT INTO contacts (name, email, phone, company, position, created_date) VALUES (?, ?, ?, ?, ?, ?)",
            (name, self.email_input.text(), self.phone_input.text(), 
             self.company_input.text(), self.position_input.text(), datetime.now().isoformat())
        )
        self.load_contacts()
        self.clear_form()
        self.show_message("Success", "Contact added successfully!", COLORS['success'])
    
    def update_contact(self):
        selected_row = self.contacts_table.currentRow()
        if selected_row == -1:
            self.show_message("Warning", "Please select a contact to update!", COLORS['warning'])
            return
        
        contact_id = self.contacts_table.item(selected_row, 0).text()
        self.db_manager.execute_query(
            "UPDATE contacts SET name=?, email=?, phone=?, company=?, position=? WHERE id=?",
            (self.name_input.text(), self.email_input.text(), self.phone_input.text(),
             self.company_input.text(), self.position_input.text(), contact_id)
        )
        self.load_contacts()
        self.show_message("Success", "Contact updated successfully!", COLORS['success'])
    
    def delete_contact(self):
        selected_row = self.contacts_table.currentRow()
        if selected_row == -1:
            self.show_message("Warning", "Please select a contact to delete!", COLORS['warning'])
            return
        
        reply = QMessageBox.question(self, "Confirm Delete", 
                                   "Are you sure you want to delete this contact?",
                                   QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            contact_id = self.contacts_table.item(selected_row, 0).text()
            self.db_manager.execute_query("DELETE FROM contacts WHERE id=?", (contact_id,))
            self.load_contacts()
            self.clear_form()
    
    def load_contact_data(self, row, col):
        self.name_input.setText(self.contacts_table.item(row, 1).text())
        self.email_input.setText(self.contacts_table.item(row, 2).text() or "")
        self.phone_input.setText(self.contacts_table.item(row, 3).text() or "")
        self.company_input.setText(self.contacts_table.item(row, 4).text() or "")
        self.position_input.setText(self.contacts_table.item(row, 5).text() or "")
    
    def clear_form(self):
        self.name_input.clear()
        self.email_input.clear()
        self.phone_input.clear()
        self.company_input.clear()
        self.position_input.clear()
    
    def show_message(self, title, message, color):
        msg = QMessageBox()
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setStyleSheet(f"""
            QMessageBox {{
                background-color: {COLORS['card']};
                color: {COLORS['text_primary']};
            }}
            QMessageBox QPushButton {{
                background-color: {color};
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }}
        """)
        msg.exec_()

class SalesPipelineTab(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self.init_ui()
        self.load_deals()
        self.load_contacts_combo()
    
    def init_ui(self):
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Left side - Form Card
        form_card = ModernCard("Deal Information")
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        
        self.contact_combo = ModernComboBox()
        self.deal_name_input = ModernLineEdit("Enter deal name")
        self.deal_value_input = ModernSpinBox()
        self.deal_value_input.setMaximum(10000000)
        self.deal_value_input.setPrefix("PKR ")
        
        self.stage_combo = ModernComboBox()
        self.stage_combo.addItems(["Prospecting", "Qualification", "Proposal", "Negotiation", "Closed Won", "Closed Lost"])
        
        self.probability_spin = ModernSpinBox()
        self.probability_spin.setRange(0, 100)
        self.probability_spin.setSuffix(" %")
        
        self.expected_date = ModernDateEdit()
        self.expected_date.setDate(QDate.currentDate())
        
        self.notes_input = ModernTextEdit()
        self.notes_input.setMaximumHeight(100)
        
        form_layout.addRow("Contact:", self.contact_combo)
        form_layout.addRow("Deal Name:", self.deal_name_input)
        form_layout.addRow("Deal Value:", self.deal_value_input)
        form_layout.addRow("Stage:", self.stage_combo)
        form_layout.addRow("Probability:", self.probability_spin)
        form_layout.addRow("Expected Close:", self.expected_date)
        form_layout.addRow("Notes:", self.notes_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.add_deal_btn = ModernButton("Add Deal", COLORS['success'])
        self.update_deal_btn = ModernButton("Update Deal", COLORS['info'])
        self.delete_deal_btn = ModernButton("Delete Deal", COLORS['danger'])
        
        self.add_deal_btn.clicked.connect(self.add_deal)
        self.update_deal_btn.clicked.connect(self.update_deal)
        self.delete_deal_btn.clicked.connect(self.delete_deal)
        
        button_layout.addWidget(self.add_deal_btn)
        button_layout.addWidget(self.update_deal_btn)
        button_layout.addWidget(self.delete_deal_btn)
        
        form_layout.addRow(button_layout)
        form_card.layout().addLayout(form_layout)
        
        # Right side - Table Card
        table_card = ModernCard("Deals Pipeline")
        table_layout = QVBoxLayout()
        
        self.deals_table = ModernTableWidget()
        self.deals_table.setColumnCount(8)
        self.deals_table.setHorizontalHeaderLabels(["ID", "Contact", "Deal Name", "Value", "Stage", "Probability", "Close Date", "Notes"])
        self.deals_table.cellClicked.connect(self.load_deal_data)
        
        table_layout.addWidget(self.deals_table)
        table_card.layout().addLayout(table_layout)
        
        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(form_card)
        splitter.addWidget(table_card)
        splitter.setSizes([400, 600])
        
        main_layout.addWidget(splitter)
        self.setLayout(main_layout)
    
    def load_contacts_combo(self):
        self.contact_combo.clear()
        contacts = self.db_manager.fetch_all("SELECT id, name FROM contacts ORDER BY name")
        self.contact_combo.addItem("Select Contact", -1)
        for contact_id, name in contacts:
            self.contact_combo.addItem(name, contact_id)
    
    def load_deals(self):
        self.deals_table.setRowCount(0)
        deals = self.db_manager.fetch_all('''
            SELECT sp.id, c.name, sp.deal_name, sp.value, sp.stage, sp.probability, 
                   sp.expected_close_date, sp.notes 
            FROM sales_pipeline sp 
            LEFT JOIN contacts c ON sp.contact_id = c.id 
            ORDER BY sp.created_date DESC
        ''')
        
        for row, deal in enumerate(deals):
            self.deals_table.insertRow(row)
            for col, data in enumerate(deal):
                item = QTableWidgetItem(str(data) if data is not None else "")
                
                # Color code stages
                if col == 4 and data in ["Closed Won", "Closed Lost"]:
                    if data == "Closed Won":
                        item.setBackground(QColor(COLORS['success']))
                        item.setForeground(QColor("white"))
                    else:
                        item.setBackground(QColor(COLORS['danger']))
                        item.setForeground(QColor("white"))
                
                self.deals_table.setItem(row, col, item)
    
    def add_deal(self):
        if self.contact_combo.currentData() == -1:
            self.show_message("Warning", "Please select a contact!", COLORS['warning'])
            return
        
        if not self.deal_name_input.text().strip():
            self.show_message("Warning", "Deal name is required!", COLORS['warning'])
            return
        
        self.db_manager.execute_query(
            '''INSERT INTO sales_pipeline 
               (contact_id, deal_name, value, stage, probability, expected_close_date, notes, created_date) 
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
            (self.contact_combo.currentData(), self.deal_name_input.text(), 
             self.deal_value_input.value(), self.stage_combo.currentText(),
             self.probability_spin.value(), self.expected_date.date().toString("yyyy-MM-dd"),
             self.notes_input.toPlainText(), datetime.now().isoformat())
        )
        self.load_deals()
        self.clear_form()
        self.show_message("Success", "Deal added successfully!", COLORS['success'])
    
    def update_deal(self):
        selected_row = self.deals_table.currentRow()
        if selected_row == -1:
            self.show_message("Warning", "Please select a deal to update!", COLORS['warning'])
            return
        
        deal_id = self.deals_table.item(selected_row, 0).text()
        self.db_manager.execute_query(
            '''UPDATE sales_pipeline SET contact_id=?, deal_name=?, value=?, stage=?, 
               probability=?, expected_close_date=?, notes=? WHERE id=?''',
            (self.contact_combo.currentData(), self.deal_name_input.text(), 
             self.deal_value_input.value(), self.stage_combo.currentText(),
             self.probability_spin.value(), self.expected_date.date().toString("yyyy-MM-dd"),
             self.notes_input.toPlainText(), deal_id)
        )
        self.load_deals()
        self.show_message("Success", "Deal updated successfully!", COLORS['success'])
    
    def delete_deal(self):
        selected_row = self.deals_table.currentRow()
        if selected_row == -1:
            self.show_message("Warning", "Please select a deal to delete!", COLORS['warning'])
            return
        
        reply = QMessageBox.question(self, "Confirm Delete", 
                                   "Are you sure you want to delete this deal?",
                                   QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            deal_id = self.deals_table.item(selected_row, 0).text()
            self.db_manager.execute_query("DELETE FROM sales_pipeline WHERE id=?", (deal_id,))
            self.load_deals()
            self.clear_form()
    
    def load_deal_data(self, row, col):
        contact_name = self.deals_table.item(row, 1).text()
        index = self.contact_combo.findText(contact_name)
        if index >= 0:
            self.contact_combo.setCurrentIndex(index)
        
        self.deal_name_input.setText(self.deals_table.item(row, 2).text())
        value_text = self.deals_table.item(row, 3).text().replace('PKR', '').strip()
        self.deal_value_input.setValue(int(float(value_text)) if value_text else 0)
        
        stage = self.deals_table.item(row, 4).text()
        self.stage_combo.setCurrentText(stage)
        
        prob_text = self.deals_table.item(row, 5).text().replace('%', '').strip()
        self.probability_spin.setValue(int(prob_text) if prob_text else 0)
        
        close_date = self.deals_table.item(row, 6).text()
        if close_date:
            self.expected_date.setDate(QDate.fromString(close_date, "yyyy-MM-dd"))
        
        self.notes_input.setPlainText(self.deals_table.item(row, 7).text() or "")
    
    def clear_form(self):
        self.contact_combo.setCurrentIndex(0)
        self.deal_name_input.clear()
        self.deal_value_input.setValue(0)
        self.stage_combo.setCurrentIndex(0)
        self.probability_spin.setValue(0)
        self.expected_date.setDate(QDate.currentDate())
        self.notes_input.clear()
    
    def show_message(self, title, message, color):
        msg = QMessageBox()
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setStyleSheet(f"""
            QMessageBox {{
                background-color: {COLORS['card']};
                color: {COLORS['text_primary']};
            }}
            QMessageBox QPushButton {{
                background-color: {color};
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }}
        """)
        msg.exec_()

class TaskTrackingTab(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self.init_ui()
        self.load_tasks()
    
    def init_ui(self):
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Left side - Form Card
        form_card = ModernCard("Task Information")
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        
        self.task_title_input = ModernLineEdit("Enter task title")
        self.task_description_input = ModernTextEdit()
        self.task_description_input.setMaximumHeight(100)
        self.task_description_input.setPlaceholderText("Enter task description...")
        
        self.due_date_input = ModernDateEdit()
        self.due_date_input.setDate(QDate.currentDate())
        
        self.priority_combo = ModernComboBox()
        self.priority_combo.addItems(["Low", "Medium", "High", "Critical"])
        
        self.status_combo = ModernComboBox()
        self.status_combo.addItems(["Not Started", "In Progress", "Completed", "On Hold"])
        
        self.assigned_to_input = ModernLineEdit("Assign to...")
        
        form_layout.addRow("Title:", self.task_title_input)
        form_layout.addRow("Description:", self.task_description_input)
        form_layout.addRow("Due Date:", self.due_date_input)
        form_layout.addRow("Priority:", self.priority_combo)
        form_layout.addRow("Status:", self.status_combo)
        form_layout.addRow("Assigned To:", self.assigned_to_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.add_task_btn = ModernButton("Add Task", COLORS['success'])
        self.update_task_btn = ModernButton("Update Task", COLORS['info'])
        self.delete_task_btn = ModernButton("Delete Task", COLORS['danger'])
        self.mark_complete_btn = ModernButton("Mark Complete", COLORS['primary'])
        
        self.add_task_btn.clicked.connect(self.add_task)
        self.update_task_btn.clicked.connect(self.update_task)
        self.delete_task_btn.clicked.connect(self.delete_task)
        self.mark_complete_btn.clicked.connect(self.mark_complete)
        
        button_layout.addWidget(self.add_task_btn)
        button_layout.addWidget(self.update_task_btn)
        button_layout.addWidget(self.delete_task_btn)
        button_layout.addWidget(self.mark_complete_btn)
        
        form_layout.addRow(button_layout)
        form_card.layout().addLayout(form_layout)
        
        # Right side - Table Card
        table_card = ModernCard("Tasks List")
        table_layout = QVBoxLayout()
        
        self.tasks_table = ModernTableWidget()
        self.tasks_table.setColumnCount(7)
        self.tasks_table.setHorizontalHeaderLabels(["ID", "Title", "Description", "Due Date", "Priority", "Status", "Assigned To"])
        self.tasks_table.cellClicked.connect(self.load_task_data)
        
        table_layout.addWidget(self.tasks_table)
        table_card.layout().addLayout(table_layout)
        
        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(form_card)
        splitter.addWidget(table_card)
        splitter.setSizes([400, 600])
        
        main_layout.addWidget(splitter)
        self.setLayout(main_layout)
    
    def load_tasks(self):
        self.tasks_table.setRowCount(0)
        tasks = self.db_manager.fetch_all("SELECT * FROM tasks ORDER BY due_date")
        
        for row, task in enumerate(tasks):
            self.tasks_table.insertRow(row)
            for col, data in enumerate(task):
                item = QTableWidgetItem(str(data) if data is not None else "")
                
                # Color code priority and status
                if col == 4:  # Priority column
                    if data == "High":
                        item.setBackground(QColor(COLORS['warning']))
                        item.setForeground(QColor("white"))
                    elif data == "Critical":
                        item.setBackground(QColor(COLORS['danger']))
                        item.setForeground(QColor("white"))
                    elif data == "Medium":
                        item.setBackground(QColor(COLORS['info']))
                        item.setForeground(QColor("white"))
                
                if col == 5:  # Status column
                    if data == "Completed":
                        item.setBackground(QColor(COLORS['success']))
                        item.setForeground(QColor("white"))
                
                self.tasks_table.setItem(row, col, item)
    
    def add_task(self):
        if not self.task_title_input.text().strip():
            self.show_message("Warning", "Task title is required!", COLORS['warning'])
            return
        
        self.db_manager.execute_query(
            '''INSERT INTO tasks (title, description, due_date, priority, status, assigned_to, created_date) 
               VALUES (?, ?, ?, ?, ?, ?, ?)''',
            (self.task_title_input.text(), self.task_description_input.toPlainText(),
             self.due_date_input.date().toString("yyyy-MM-dd"), self.priority_combo.currentText(),
             self.status_combo.currentText(), self.assigned_to_input.text(), datetime.now().isoformat())
        )
        self.load_tasks()
        self.clear_form()
        self.show_message("Success", "Task added successfully!", COLORS['success'])
    
    def update_task(self):
        selected_row = self.tasks_table.currentRow()
        if selected_row == -1:
            self.show_message("Warning", "Please select a task to update!", COLORS['warning'])
            return
        
        task_id = self.tasks_table.item(selected_row, 0).text()
        self.db_manager.execute_query(
            '''UPDATE tasks SET title=?, description=?, due_date=?, priority=?, status=?, assigned_to=? 
               WHERE id=?''',
            (self.task_title_input.text(), self.task_description_input.toPlainText(),
             self.due_date_input.date().toString("yyyy-MM-dd"), self.priority_combo.currentText(),
             self.status_combo.currentText(), self.assigned_to_input.text(), task_id)
        )
        self.load_tasks()
        self.show_message("Success", "Task updated successfully!", COLORS['success'])
    
    def delete_task(self):
        selected_row = self.tasks_table.currentRow()
        if selected_row == -1:
            self.show_message("Warning", "Please select a task to delete!", COLORS['warning'])
            return
        
        reply = QMessageBox.question(self, "Confirm Delete", 
                                   "Are you sure you want to delete this task?",
                                   QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            task_id = self.tasks_table.item(selected_row, 0).text()
            self.db_manager.execute_query("DELETE FROM tasks WHERE id=?", (task_id,))
            self.load_tasks()
            self.clear_form()
    
    def mark_complete(self):
        selected_row = self.tasks_table.currentRow()
        if selected_row == -1:
            self.show_message("Warning", "Please select a task to mark as complete!", COLORS['warning'])
            return
        
        task_id = self.tasks_table.item(selected_row, 0).text()
        self.db_manager.execute_query(
            "UPDATE tasks SET status=? WHERE id=?",
            ("Completed", task_id)
        )
        self.load_tasks()
        self.show_message("Success", "Task marked as completed!", COLORS['success'])
    
    def load_task_data(self, row, col):
        self.task_title_input.setText(self.tasks_table.item(row, 1).text())
        self.task_description_input.setPlainText(self.tasks_table.item(row, 2).text() or "")
        
        due_date = self.tasks_table.item(row, 3).text()
        if due_date:
            self.due_date_input.setDate(QDate.fromString(due_date, "yyyy-MM-dd"))
        
        priority = self.tasks_table.item(row, 4).text()
        self.priority_combo.setCurrentText(priority)
        
        status = self.tasks_table.item(row, 5).text()
        self.status_combo.setCurrentText(status)
        
        self.assigned_to_input.setText(self.tasks_table.item(row, 6).text() or "")
    
    def clear_form(self):
        self.task_title_input.clear()
        self.task_description_input.clear()
        self.due_date_input.setDate(QDate.currentDate())
        self.priority_combo.setCurrentIndex(0)
        self.status_combo.setCurrentIndex(0)
        self.assigned_to_input.clear()
    
    def show_message(self, title, message, color):
        msg = QMessageBox()
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setStyleSheet(f"""
            QMessageBox {{
                background-color: {COLORS['card']};
                color: {COLORS['text_primary']};
            }}
            QMessageBox QPushButton {{
                background-color: {color};
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }}
        """)
        msg.exec_()

class ReportingDashboardTab(QWidget):
    def __init__(self, db_manager):
        super().__init__()
        self.db_manager = db_manager
        self.init_ui()
        self.update_dashboard()
    
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Stats overview
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(15)
        
        self.total_contacts_label = QLabel("0")
        self.total_contacts_label.setAlignment(Qt.AlignCenter)
        self.total_contacts_label.setStyleSheet(f"""
            QLabel {{
                font-size: 32px;
                font-weight: bold;
                color: {COLORS['primary']};
            }}
        """)
        
        self.total_deals_label = QLabel("0")
        self.total_deals_label.setAlignment(Qt.AlignCenter)
        self.total_deals_label.setStyleSheet(f"""
            QLabel {{
                font-size: 32px;
                font-weight: bold;
                color: {COLORS['info']};
            }}
        """)
        
        self.total_tasks_label = QLabel("0")
        self.total_tasks_label.setAlignment(Qt.AlignCenter)
        self.total_tasks_label.setStyleSheet(f"""
            QLabel {{
                font-size: 32px;
                font-weight: bold;
                color: {COLORS['success']};
            }}
        """)
        
        self.total_value_label = QLabel("PKR0")
        self.total_value_label.setAlignment(Qt.AlignCenter)
        self.total_value_label.setStyleSheet(f"""
            QLabel {{
                font-size: 32px;
                font-weight: bold;
                color: {COLORS['warning']};
            }}
        """)
        
        stats_layout.addWidget(self.create_stat_box("Total Contacts", self.total_contacts_label, COLORS['primary']))
        stats_layout.addWidget(self.create_stat_box("Total Deals", self.total_deals_label, COLORS['info']))
        stats_layout.addWidget(self.create_stat_box("Total Tasks", self.total_tasks_label, COLORS['success']))
        stats_layout.addWidget(self.create_stat_box("Pipeline Value", self.total_value_label, COLORS['warning']))
        
        # Charts area
        charts_splitter = QSplitter(Qt.Horizontal)
        
        # Sales pipeline chart
        self.pipeline_fig, self.pipeline_ax = plt.subplots(figsize=(6, 4))
        self.pipeline_fig.patch.set_facecolor(COLORS['card'])
        self.pipeline_ax.set_facecolor(COLORS['card'])
        self.pipeline_canvas = FigureCanvas(self.pipeline_fig)
        
        # Task status chart
        self.tasks_fig, self.tasks_ax = plt.subplots(figsize=(6, 4))
        self.tasks_fig.patch.set_facecolor(COLORS['card'])
        self.tasks_ax.set_facecolor(COLORS['card'])
        self.tasks_canvas = FigureCanvas(self.tasks_fig)
        
        charts_splitter.addWidget(self.pipeline_canvas)
        charts_splitter.addWidget(self.tasks_canvas)
        
        layout.addLayout(stats_layout)
        layout.addWidget(charts_splitter)
        self.setLayout(layout)
    
    def create_stat_box(self, title, value_label, color):
        box = QFrame()
        box.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                    stop: 0 {color}20, stop: 1 {color}10);
                border: 2px solid {color}40;
                border-radius: 12px;
            }}
        """)
        box.setFixedHeight(100)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet(f"""
            QLabel {{
                color: {COLORS['text_secondary']};
                font-size: 14px;
                font-weight: bold;
            }}
        """)
        
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        
        box.setLayout(layout)
        return box
    
    def update_dashboard(self):
        # Update statistics
        total_contacts = self.db_manager.fetch_all("SELECT COUNT(*) FROM contacts")[0][0]
        total_deals = self.db_manager.fetch_all("SELECT COUNT(*) FROM sales_pipeline")[0][0]
        total_tasks = self.db_manager.fetch_all("SELECT COUNT(*) FROM tasks")[0][0]
        total_value = self.db_manager.fetch_all("SELECT SUM(value) FROM sales_pipeline")[0][0] or 0
        
        self.total_contacts_label.setText(str(total_contacts))
        self.total_deals_label.setText(str(total_deals))
        self.total_tasks_label.setText(str(total_tasks))
        self.total_value_label.setText(f"PKR{total_value:,.2f}")
        
        # Update sales pipeline chart
        self.update_pipeline_chart()
        
        # Update tasks chart
        self.update_tasks_chart()
    
    def update_pipeline_chart(self):
        self.pipeline_ax.clear()
        
        # Get deal counts by stage
        stages_data = self.db_manager.fetch_all('''
            SELECT stage, COUNT(*), SUM(value) 
            FROM sales_pipeline 
            GROUP BY stage
        ''')
        
        if stages_data:
            stages, counts, values = zip(*stages_data)
            
            colors = [COLORS['primary'], COLORS['info'], COLORS['success'], 
                     COLORS['warning'], COLORS['secondary'], COLORS['danger']]
            
            bars = self.pipeline_ax.bar(stages, counts, color=colors[:len(stages)])
            self.pipeline_ax.set_title('Deals by Stage', color=COLORS['text_primary'], fontsize=14, fontweight='bold')
            self.pipeline_ax.set_ylabel('Number of Deals', color=COLORS['text_primary'])
            self.pipeline_ax.tick_params(axis='x', rotation=45, colors=COLORS['text_primary'])
            self.pipeline_ax.tick_params(axis='y', colors=COLORS['text_primary'])
            
            # Add value labels on bars
            for bar, value in zip(bars, values):
                height = bar.get_height()
                self.pipeline_ax.text(bar.get_x() + bar.get_width()/2., height,
                                     f'PKR {value:,.0f}' if value else 'PKR 0',
                                     ha='center', va='bottom', color=COLORS['text_primary'],
                                     fontweight='bold')
        
        self.pipeline_canvas.draw()
    
    def update_tasks_chart(self):
        self.tasks_ax.clear()
        
        # Get task counts by status
        tasks_data = self.db_manager.fetch_all('''
            SELECT status, COUNT(*) FROM tasks GROUP BY status
        ''')
        
        if tasks_data:
            statuses, counts = zip(*tasks_data)
            
            colors = [COLORS['primary'], COLORS['info'], COLORS['success'], COLORS['warning']]
            wedges, texts, autotexts = self.tasks_ax.pie(counts, labels=statuses, autopct='%1.1f%%', 
                                                        colors=colors[:len(statuses)], startangle=90)
            
            self.tasks_ax.set_title('Tasks by Status', color=COLORS['text_primary'], fontsize=14, fontweight='bold')
            
            # Style the text
            for text in texts:
                text.set_color(COLORS['text_primary'])
                text.set_fontweight('bold')
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
        
        self.tasks_canvas.draw()

class ModernTabWidget(QTabWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"""
            QTabWidget::pane {{
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                background-color: {COLORS['card']};
            }}
            QTabWidget::tab-bar {{
                alignment: center;
            }}
            QTabBar::tab {{
                background-color: {COLORS['light']};
                color: {COLORS['text_secondary']};
                padding: 16px 28px;
                margin: 2px;
                border: none;
                border-radius: 6px;
                font-weight: bold;
                font-size: 14px;
            }}
            QTabBar::tab:selected {{
                background-color: {COLORS['primary']};
                color: white;
                font-size: 14px;
            }}
            QTabBar::tab:hover:!selected {{
                background-color: {COLORS['primary']}40;
                font-size: 14px;
            }}
        """)

class CRMMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db_manager = DatabaseManager()
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle(f"{SOFTWARE_INFO['name']} v{SOFTWARE_INFO['version']} - Modern CRM System")
        self.setGeometry(100, 100, 1400, 900)
        
        # Set application-wide style
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: {COLORS['background']};
                color: {COLORS['text_primary']};
            }}
            QWidget {{
                font-family: 'Segoe UI', Arial, sans-serif;
            }}
        """)
        
        # Create central widget and tabs
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        central_widget.setLayout(layout)
        
        # Header with gradient and software info
        header_widget = QWidget()
        header_layout = QHBoxLayout()
        header_widget.setLayout(header_layout)
        header_widget.setFixedHeight(80)
        header_widget.setStyleSheet(f"""
            QWidget {{
                background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0,
                    stop: 0 {COLORS['primary']}, stop: 1 {COLORS['secondary']});
                color: white;
                border: none;
            }}
        """)
        
        # Software name and version
        title_label = QLabel(f"{SOFTWARE_INFO['name']} v{SOFTWARE_INFO['version']}")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: bold;
                color: white;
                padding-left: 20px;
            }
        """)
        
        # Developer info
        developer_label = QLabel(f"by {SOFTWARE_INFO['developer']}")
        developer_label.setStyleSheet("""
            QLabel {
                font-size: 12px;
                color: rgba(255, 255, 255, 0.8);
                padding-right: 20px;
            }
        """)
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(developer_label)
        
        layout.addWidget(header_widget)
        
        # Create modern tabs
        self.tabs = ModernTabWidget()
        
        self.contact_tab = ContactManagementTab(self.db_manager)
        self.sales_tab = SalesPipelineTab(self.db_manager)
        self.tasks_tab = TaskTrackingTab(self.db_manager)
        self.reporting_tab = ReportingDashboardTab(self.db_manager)
        
        self.tabs.addTab(self.contact_tab, "Contact Management")
        self.tabs.addTab(self.sales_tab, "Sales Pipeline")
        self.tabs.addTab(self.tasks_tab, "Task Tracking")
        self.tabs.addTab(self.reporting_tab, "Reporting Dashboard")
        
        layout.addWidget(self.tabs)
        
        # Create status bar with additional info
        self.statusBar().showMessage(f"Ready - {SOFTWARE_INFO['company']} © {SOFTWARE_INFO['year']}")
        
        # Create menu bar
        self.create_menu_bar()
        
        # Refresh dashboard when switching to reporting tab
        self.tabs.currentChanged.connect(self.on_tab_changed)
    
    def create_menu_bar(self):
        menubar = self.menuBar()
        menubar.setStyleSheet(f"""
            QMenuBar {{
                background-color: {COLORS['card']};
                color: {COLORS['text_primary']};
                border-bottom: 1px solid #e2e8f0;
                padding: 5px;
            }}
            QMenuBar::item {{
                padding: 5px 10px;
                border-radius: 4px;
            }}
            QMenuBar::item:selected {{
                background-color: {COLORS['primary']};
                color: white;
            }}
            QMenu {{
                background-color: {COLORS['card']};
                color: {COLORS['text_primary']};
                border: 1px solid #e2e8f0;
                border-radius: 6px;
            }}
            QMenu::item {{
                padding: 5px 20px;
            }}
            QMenu::item:selected {{
                background-color: {COLORS['primary']};
                color: white;
            }}
        """)
        
        # Help menu
        help_menu = menubar.addMenu('Help')
        
        about_action = help_menu.addAction('About')
        about_action.triggered.connect(self.show_about_dialog)
        
        help_menu.addSeparator()
        
        exit_action = help_menu.addAction('Exit')
        exit_action.triggered.connect(self.close)
    
    def show_about_dialog(self):
        dialog = AboutDialog(self)
        dialog.exec_()
    
    def on_tab_changed(self, index):
        if self.tabs.tabText(index) == "Reporting Dashboard":
            self.reporting_tab.update_dashboard()

def main():
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Set application-wide font
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Set application name and version for task manager
    app.setApplicationName(SOFTWARE_INFO['name'])
    app.setApplicationVersion(SOFTWARE_INFO['version'])
    app.setOrganizationName(SOFTWARE_INFO['company'])
    
    window = CRMMainWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()