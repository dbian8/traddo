# file: platform_demo.py
import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QPushButton,
    QTextEdit, QSplitter, QLabel, QTableWidget,
    QTableWidgetItem
)
from PyQt5.QtCore import Qt
from dataFunctions import dataRetrieve




class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Platform Demo")
        self.resize(900, 600)

        # --- widget centrale con "splitter" ---
        central = QWidget()
        main_layout = QHBoxLayout(central)

        splitter = QSplitter(Qt.Horizontal)

        # ----- colonna sinistra (bottoni) -----
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(5, 5, 5, 5)
        left_layout.setSpacing(10)

        # Aggiungi tanti pulsanti che vuoi
        btn_load_data = QPushButton("Data Load")
        btn_show_graphs = QPushButton("Graphs Load")
        btn_show_AAA = QPushButton("AAAA")
        btn_clear = QPushButton("Pulisci")

        left_layout.addWidget(btn_load_data)
        left_layout.addWidget(btn_show_graphs)
        left_layout.addStretch()        # spazi vuoto verso il basso
        left_layout.addWidget(btn_clear)

        # ----- area di destra (dove visualizzare i dati) -----
        self.right_widget = QWidget()
        right_layout = QVBoxLayout(self.right_widget)
        right_layout.setContentsMargins(5, 5, 5, 5)
        right_layout.setSpacing(10)

        # placeholder: inizio con una QTextEdit vuota
        self.display = QTextEdit()
        self.display.setReadOnly(True)
        right_layout.addWidget(self.display)

        # collega i widget allo splitter
        splitter.addWidget(left_widget)
        splitter.addWidget(self.right_widget)
        splitter.setStretchFactor(0, 1)   # colonna sinistra: meno spazio
        splitter.setStretchFactor(1, 4)   # colonna destra: più spazio

        main_layout.addWidget(splitter)
        self.setCentralWidget(central)

        # ---------- connessioni ----------
        btn_load_data.clicked.connect(self.load_data)
        btn_show_graphs.clicked.connect(self.show_table)
        btn_clear.clicked.connect(self.clear_display)

    # ---------- funzioni di esempio ----------
    def load_data(self):
        dataRetrieve.dataLoad()

    def show_table(self):
        """Mostra una tabella di esempio al posto del testo."""
        # rimuovi il widget corrente se è un QTextEdit
        for i in reversed(range(self.right_widget.layout().count())):
            widget = self.right_widget.layout().itemAt(i).widget()
            if widget:
                widget.setParent(None)

        table = QTableWidget(4, 3)
        table.setHorizontalHeaderLabels(['Nome', 'Età', 'Città'])
        data = [
            ('Marco', 28, 'Roma'),
            ('Lucia', 34, 'Milano'),
            ('Gianni', 23, 'Napoli'),
            ('Sara', 30, 'Torino')
        ]
        for row, (name, age, city) in enumerate(data):
            table.setItem(row, 0, QTableWidgetItem(name))
            table.setItem(row, 1, QTableWidgetItem(str(age)))
            table.setItem(row, 2, QTableWidgetItem(city))

        self.right_widget.layout().addWidget(table)
        # salva riferimenti per poterlo rimuovere poi
        self.current_table = table

    def clear_display(self):
        """Pulisce la visualizzazione."""
        # se vediamo una tabella la rimuoviamo
        if hasattr(self, 'current_table'):
            self.current_table.setParent(None)
            del self.current_table

        # ricrea la QTextEdit
        for i in reversed(range(self.right_widget.layout().count())):
            widget = self.right_widget.layout().itemAt(i).widget()
            if widget:
                widget.setParent(None)

        self.display = QTextEdit()
        self.display.setReadOnly(True)
        self.right_widget.layout().addWidget(self.display)
        self.display.clear()


def launchInterface():
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())
