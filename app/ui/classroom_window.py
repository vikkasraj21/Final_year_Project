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

from app.services.classroom_service import (
    get_all_classrooms,
    add_classroom,
    update_classroom,
    delete_classroom
)

class ClassroomWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.selected_classroom_id = None
        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: white;
            }
        """)
        self.layout = QVBoxLayout()

        self.layout.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        self.layout.setContentsMargins(20, 20, 20, 20)
        self.layout.setSpacing(12)

        self.setLayout(self.layout)
        title = QLabel("Classroom Management")

        title.setAlignment(
            Qt.AlignmentFlag.AlignLeft
        )

        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: white;
            margin-bottom: 15px;
        """)

        self.layout.addWidget(title)
        self.room_number_input = QLineEdit()

        self.room_number_input.setPlaceholderText(
            "Enter Room Number (e.g., C101, LAB101)"
        )

        self.room_number_input.setMaxLength(20)

        self.room_number_input.setStyleSheet("""
            QLineEdit {
                background-color: #252525;
                color: white;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
        """)

        self.layout.addWidget(self.room_number_input)
        self.room_type_combo = QComboBox()

        self.room_type_combo.addItem("Select Room Type", None)
        self.room_type_combo.addItem("Classroom", "Classroom")
        self.room_type_combo.addItem("Lab", "Lab")

        self.room_type_combo.setStyleSheet("""
            QComboBox {
                background-color: #252525;
                color: white;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
        """)

        self.layout.addWidget(self.room_type_combo)
        self.capacity_input = QSpinBox()

        self.capacity_input.setRange(1, 500)
        self.capacity_input.setValue(60)
        self.capacity_input.setPrefix("Capacity: ")

        self.capacity_input.setStyleSheet("""
            QSpinBox {
                background-color: #252525;
                color: white;
                border: 1px solid #444444;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
            }
        """)

        self.layout.addWidget(self.capacity_input)
        button_layout = QHBoxLayout()

        button_layout.setSpacing(20)

        self.layout.addLayout(button_layout)
        self.add_button = QPushButton("Add Classroom")

        self.add_button.setStyleSheet("""
            QPushButton {
                background-color: #2563eb;
                color: white;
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
        self.update_button = QPushButton("Update Classroom")

        self.update_button.setStyleSheet("""
            QPushButton {
                background-color: #059669;
                color: white;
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
        self.delete_button = QPushButton("Delete Classroom")

        self.delete_button.setStyleSheet("""
            QPushButton {
                background-color: #dc2626;
                color: white;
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

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Room Number",
            "Room Type",
            "Capacity"
        ])

        header = self.table.horizontalHeader()

        header.setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        header.setSectionResizeMode(
            0, QHeaderView.ResizeMode.ResizeToContents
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
        self.load_classrooms()

        self.table.cellClicked.connect(self.select_classroom)

        self.clear_button.clicked.connect(self.clear_selection)

        self.add_button.clicked.connect(self.add_classroom)

        self.update_button.clicked.connect(self.update_classroom)

        self.delete_button.clicked.connect(self.delete_classroom)

    def load_classrooms(self):
        classrooms = get_all_classrooms()

        self.table.setRowCount(0)

        for classroom in classrooms:
            row_position = self.table.rowCount()

            self.table.insertRow(row_position)

            for column, value in enumerate(classroom):
                self.table.setItem(
                    row_position,
                    column,
                    QTableWidgetItem(str(value))
                )

    def select_classroom(self, row, column):
        self.selected_classroom_id = int(
            self.table.item(row, 0).text()
        )

        room_number = self.table.item(row, 1).text()
        room_type = self.table.item(row, 2).text()
        capacity = int(self.table.item(row, 3).text())

        self.room_number_input.setText(room_number)

        index = self.room_type_combo.findData(room_type)
        self.room_type_combo.setCurrentIndex(index)

        self.capacity_input.setValue(capacity)

    def clear_selection(self):
        self.selected_classroom_id = None

        self.room_number_input.clear()

        self.room_type_combo.setCurrentIndex(0)

        self.capacity_input.setValue(60)

        self.table.clearSelection()

        self.table.setCurrentCell(-1, -1)

    def add_classroom(self):
        room_number = self.room_number_input.text().strip().upper()
        room_type = self.room_type_combo.currentData()
        capacity = self.capacity_input.value()

        if not room_number:
            QMessageBox.warning(
                self,
                "Validation Error",
                "Please enter the room number."
            )
            return

        if room_type is None:
            QMessageBox.warning(
                self,
                "Validation Error",
                "Please select the room type."
            )
            return

        try:
            add_classroom(room_number, room_type, capacity)

        except IntegrityError as error:
            if error.errno == 1062:
                QMessageBox.warning(
                    self,
                    "Duplicate Entry",
                    "This room number already exists."
                )
            else:
                QMessageBox.critical(
                    self,
                    "Database Error",
                    str(error)
                )
            return

        except Exception as error:
            QMessageBox.critical(
                self,
                "Error",
                str(error)
            )
            return

        self.clear_selection()
        self.load_classrooms()

        QMessageBox.information(
            self,
            "Success",
            "Classroom added successfully!"
        )

    def update_classroom(self):
        if self.selected_classroom_id is None:
            QMessageBox.warning(
                self,
                "Selection Required",
                "Please select a classroom to update."
            )
            return

        room_number = self.room_number_input.text().strip().upper()
        room_type = self.room_type_combo.currentData()
        capacity = self.capacity_input.value()

        if not room_number:
            QMessageBox.warning(
                self,
                "Validation Error",
                "Please enter the room number."
            )
            return

        if room_type is None:
            QMessageBox.warning(
                self,
                "Validation Error",
                "Please select the room type."
            )
            return

        try:
            update_classroom(
                self.selected_classroom_id,
                room_number,
                room_type,
                capacity
            )

        except IntegrityError as error:
            if error.errno == 1062:
                QMessageBox.warning(
                    self,
                    "Duplicate Entry",
                    "This room number already exists."
                )
            else:
                QMessageBox.critical(
                    self,
                    "Database Error",
                    str(error)
                )
            return

        except Exception as error:
            QMessageBox.critical(
                self,
                "Error",
                str(error)
            )
            return

        self.clear_selection()
        self.load_classrooms()

        QMessageBox.information(
            self,
            "Success",
            "Classroom updated successfully!"
        )

    def delete_classroom(self):
        if self.selected_classroom_id is None:
            QMessageBox.warning(
                self,
                "Selection Required",
                "Please select a classroom to delete."
            )
            return

        confirmation = QMessageBox.question(
            self,
            "Confirm Deletion",
            "Are you sure you want to delete this classroom?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        try:
            deleted_rows = delete_classroom(
                self.selected_classroom_id
            )

        except IntegrityError as error:
            if error.errno == 1451:
                QMessageBox.warning(
                    self,
                    "Deletion Restricted",
                    "This classroom is linked to other records."
                )
            else:
                QMessageBox.critical(
                    self,
                    "Database Error",
                    str(error)
                )
            return

        except Exception as error:
            QMessageBox.critical(
                self,
                "Error",
                str(error)
            )
            return

        self.clear_selection()
        self.load_classrooms()

        if deleted_rows == 0:
            QMessageBox.warning(
                self,
                "Not Found",
                "The selected classroom no longer exists."
            )
        else:
            QMessageBox.information(
                self,
                "Success",
                "Classroom deleted successfully!"
            )