from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QComboBox,
    QSpinBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QMessageBox
)

from PyQt6.QtCore import Qt
from mysql.connector import IntegrityError

from app.services.department_service import get_all_departments

from app.services.class_section_service import (
    get_all_class_sections,
    add_class_section,
    update_class_section,
    delete_class_section
)


class ClassSectionWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.selected_section_id = None

        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: white;
            }
        """)

        self.layout = QVBoxLayout()
        self.layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.layout.setContentsMargins(20, 20, 20, 20)
        self.layout.setSpacing(12)

        self.setLayout(self.layout)
        title = QLabel("Class Sections Management")
        title.setAlignment(Qt.AlignmentFlag.AlignLeft)

        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            padding: 0px;
            margin-bottom: 15px;
        """)

        self.layout.addWidget(title)
        self.department_combo = QComboBox()

        self.department_combo.setStyleSheet("""
            QComboBox {
                background-color: #252525;
                color: white;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
        """)

        self.department_combo.addItem("Select Department", None)

        departments = get_all_departments()

        for department in departments:
            self.department_combo.addItem(
                department[2],
                department[0]
            )

        self.layout.addWidget(self.department_combo)
        self.year_input = QSpinBox()

        self.year_input.setRange(1, 4)
        self.year_input.setValue(1)
        self.year_input.setPrefix("Year of Study: ")

        self.year_input.setStyleSheet("""
            QSpinBox {
                background-color: #252525;
                color: white;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
        """)

        self.layout.addWidget(self.year_input)
        self.semester_input = QSpinBox()

        self.semester_input.setRange(1, 8)
        self.semester_input.setValue(1)
        self.semester_input.setPrefix("Semester: ")

        self.semester_input.setStyleSheet("""
            QSpinBox {
                background-color: #252525;
                color: white;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
        """)

        self.layout.addWidget(self.semester_input)
        self.section_name_input = QLineEdit()

        self.section_name_input.setPlaceholderText(
            "Enter Section Name (e.g., A, B, C)"
        )

        self.section_name_input.setMaxLength(10)

        self.section_name_input.setStyleSheet("""
            QLineEdit {
                background-color: #252525;
                color: white;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
        """)

        self.layout.addWidget(self.section_name_input)
        self.student_count_input = QSpinBox()

        self.student_count_input.setRange(1, 500)
        self.student_count_input.setValue(60)
        self.student_count_input.setPrefix("Student Count: ")

        self.student_count_input.setStyleSheet("""
            QSpinBox {
                background-color: #252525;
                color: white;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
        """)

        self.layout.addWidget(self.student_count_input)
        button_layout = QHBoxLayout()
        button_layout.setSpacing(20)

        self.layout.addLayout(button_layout)
        self.add_button = QPushButton("Add Section")

        self.add_button.setStyleSheet("""
            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 12px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }
        """)

        button_layout.addWidget(self.add_button)
        self.update_button = QPushButton("Update Section")

        self.update_button.setStyleSheet("""
            QPushButton {
                background-color: #059669;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 12px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #047857;
            }
        """)

        button_layout.addWidget(self.update_button)
        self.delete_button = QPushButton("Delete Section")

        self.delete_button.setStyleSheet("""
            QPushButton {
                background-color: #dc2626;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 12px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #b91c1c;
            }
        """)

        button_layout.addWidget(self.delete_button)
        self.clear_button = QPushButton("Clear Selection")

        self.clear_button.setStyleSheet("""
            QPushButton {
                background-color: #475569;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 12px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #334155;
            }
        """)

        button_layout.addWidget(self.clear_button)
        self.table = QTableWidget()

        self.table.setColumnCount(6)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Department",
            "Year",
            "Semester",
            "Section",
            "Students"
        ])

        header = self.table.horizontalHeader()

        header.setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )

        header.setSectionResizeMode(
            1, QHeaderView.ResizeMode.Stretch
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #1e1e1e;
                color: white;
                border: 1px solid #444444;
                border-radius: 6px;
                gridline-color: #333333;
                font-size: 13px;
                selection-background-color: #2563eb;
                selection-color: white;
            }

            QHeaderView::section {
                background-color: #252525;
                color: white;
                padding: 10px;
                border: 1px solid #333333;
                font-weight: bold;
            }

            QTableWidget::item {
                padding: 8px;
            }

            QTableWidget::item:selected {
                background-color: #2563eb;
                color: white;
            }
        """)
        self.layout.addWidget(self.table, 1)
        self.load_class_sections()
        self.table.cellClicked.connect(self.select_section)
        self.clear_button.clicked.connect(self.clear_selection)
        self.add_button.clicked.connect(self.add_section)
        self.update_button.clicked.connect(self.update_section)
        self.delete_button.clicked.connect(self.delete_section)


    def load_class_sections(self):
        sections = get_all_class_sections()

        self.table.setRowCount(0)

        for row_index, section in enumerate(sections):
            self.table.insertRow(row_index)

            values = [
                section[0],
                section[2],
                section[3],
                section[4],
                section[5],
                section[6]
            ]

            for column_index, value in enumerate(values):
                item = QTableWidgetItem(str(value))

                self.table.setItem(
                    row_index,
                    column_index,
                    item
                )

    def select_section(self, row, column):
        section_id = int(self.table.item(row, 0).text())

        sections = get_all_class_sections()

        for section in sections:
            if section[0] == section_id:
                self.selected_section_id = section[0]

                department_index = self.department_combo.findData(
                    section[1]
                )

                self.department_combo.setCurrentIndex(department_index)
                self.year_input.setValue(section[3])
                self.semester_input.setValue(section[4])
                self.section_name_input.setText(section[5])
                self.student_count_input.setValue(section[6])

                break


    def clear_selection(self):
        self.selected_section_id = None

        self.department_combo.setCurrentIndex(0)
        self.year_input.setValue(1)
        self.semester_input.setValue(1)
        self.section_name_input.clear()
        self.student_count_input.setValue(60)

        self.table.clearSelection()
        self.table.setCurrentCell(-1, -1)

    def add_section(self):
        department_id = self.department_combo.currentData()
        year = self.year_input.value()
        semester = self.semester_input.value()
        section_name = self.section_name_input.text().strip().upper()
        student_count = self.student_count_input.value()

        if department_id is None:
            QMessageBox.warning(
                self, "Validation Error",
                "Please select a department."
            )
            return

        if not section_name:
            QMessageBox.warning(
                self, "Validation Error",
                "Please enter a section name."
            )
            return

        if semester not in (year * 2 - 1, year * 2):
            QMessageBox.warning(
                self, "Validation Error",
                "Semester does not match the selected year."
            )
            return

        try:
            add_class_section(
                department_id,
                year,
                semester,
                section_name,
                student_count
            )

        except IntegrityError as error:
            if error.errno == 1062:
                QMessageBox.warning(
                    self, "Duplicate Entry",
                    "This class section already exists."
                )
            else:
                QMessageBox.critical(self, "Database Error", str(error))
            return

        except Exception as error:
            QMessageBox.critical(self, "Error", str(error))
            return

        self.clear_selection()
        self.load_class_sections()

        QMessageBox.information(
            self, "Success",
            "Class section added successfully!"
        )


    def update_section(self):
        if self.selected_section_id is None:
            QMessageBox.warning(
                self, "Selection Required",
                "Please select a class section to update."
            )
            return

        department_id = self.department_combo.currentData()
        year = self.year_input.value()
        semester = self.semester_input.value()
        section_name = self.section_name_input.text().strip().upper()
        student_count = self.student_count_input.value()

        if department_id is None:
            QMessageBox.warning(
                self, "Validation Error",
                "Please select a department."
            )
            return

        if not section_name:
            QMessageBox.warning(
                self, "Validation Error",
                "Please enter a section name."
            )
            return

        if semester not in (year * 2 - 1, year * 2):
            QMessageBox.warning(
                self, "Validation Error",
                "Semester does not match the selected year."
            )
            return

        try:
            update_class_section(
                self.selected_section_id,
                department_id,
                year,
                semester,
                section_name,
                student_count
            )

        except IntegrityError as error:
            if error.errno == 1062:
                QMessageBox.warning(
                    self, "Duplicate Entry",
                    "This class section already exists."
                )
            else:
                QMessageBox.critical(
                    self, "Database Error", str(error)
                )
            return

        except Exception as error:
            QMessageBox.critical(self, "Error", str(error))
            return

        self.clear_selection()
        self.load_class_sections()

        QMessageBox.information(
            self, "Success",
            "Class section updated successfully!"
        )


    def delete_section(self):
        if self.selected_section_id is None:
            QMessageBox.warning(
                self, "Selection Required",
                "Please select a class section to delete."
            )
            return

        confirmation = QMessageBox.question(
            self,
            "Confirm Deletion",
            "Are you sure you want to delete this class section?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        try:
            deleted_rows = delete_class_section(
                self.selected_section_id
            )

        except IntegrityError as error:
            if error.errno == 1451:
                QMessageBox.warning(
                    self, "Deletion Restricted",
                    "This class section is linked to other records."
                )
            else:
                QMessageBox.critical(
                    self, "Database Error", str(error)
                )
            return

        except Exception as error:
            QMessageBox.critical(self, "Error", str(error))
            return

        self.clear_selection()
        self.load_class_sections()

        if deleted_rows == 0:
            QMessageBox.warning(
                self, "Not Found",
                "The selected class section no longer exists."
            )
            return

        QMessageBox.information(
            self, "Success",
            "Class section deleted successfully!"
        )