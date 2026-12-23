"""Main window layout and style."""
from ipaddress import ip_address

from PySide6.QtCore import QRectF, QSize, Qt, Signal
from PySide6.QtGui import QColor, QFontDatabase, QIcon, QPainter, QPen
from PySide6.QtWidgets import (QAbstractItemView, QButtonGroup, QComboBox, QHBoxLayout, QHeaderView, QLabel,
                               QLineEdit, QPlainTextEdit, QPushButton, QStackedWidget, QTableWidget, QToolTip,
                               QVBoxLayout, QWidget)

import resources_rc  # noqa: F401  (registers the icons)

ICON = ":/icons/{}_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.png"
ACCENT = "#4cc38a"

STYLE = """
* { font-size: 14px; color: #ededed; }
QMainWindow, #content, QMessageBox, QFileDialog { background: #141415; }
#sidebar { background: #0f0f10; border-right: 1px solid #262628; }
#brand { font-size: 16px; font-weight: 600; padding: 4px 12px 20px; }
#sidebar QPushButton { text-align: left; border: 0; border-radius: 8px; padding: 0 12px; height: 36px;
                       background: transparent; color: #a1a1a6; }
#sidebar QPushButton:hover { color: #ededed; }
#sidebar QPushButton:checked { background: #232325; color: #ededed; }
#title { font-size: 24px; font-weight: 600; }
#hint, #status { color: #a1a1a6; }
QLineEdit, QComboBox { background: #19191b; border: 1px solid #4a4a4f; border-radius: 8px; padding: 0 12px; height: 38px; }
QLineEdit:focus, QComboBox:focus { border-color: #4cc38a; }
QComboBox::drop-down { border: 0; width: 28px; }
QComboBox QAbstractItemView { background: #19191b; border: 1px solid #38383b; selection-background-color: #2c2c2f; }
QPushButton { background: #232325; border: 1px solid #38383b; border-radius: 8px; padding: 0 16px; height: 38px; }
QPushButton:hover { background: #2c2c2f; }
QPushButton:focus { border-color: #4cc38a; }
QPushButton#primary { background: #4cc38a; border-color: #4cc38a; color: #0b1a12; font-weight: 600; }
QPushButton#primary:hover { background: #62cf9a; }
QPushButton:disabled, QPushButton#primary:disabled { background: #1c1c1e; border-color: #262628; color: #85858b; }
QPlainTextEdit, QTableWidget { background: #19191b; border: 1px solid #262628; border-radius: 12px; }
QPlainTextEdit { padding: 12px; }
QTableWidget { gridline-color: transparent; selection-background-color: #2c2c2f; selection-color: #ededed; }
QTableWidget::item { padding: 0 12px; border-bottom: 1px solid #262628; }
QHeaderView { background: transparent; }
QHeaderView::section { background: transparent; color: #a1a1a6; border: 0; border-bottom: 1px solid #262628; padding: 8px 12px; }
QScrollBar:vertical { background: transparent; width: 12px; }
QScrollBar::handle:vertical { background: #38383b; border-radius: 4px; margin: 2px; min-height: 32px; }
QScrollBar::add-line, QScrollBar::sub-line, QScrollBar::add-page, QScrollBar::sub-page { background: none; height: 0; }
QToolTip { background: #232325; color: #ededed; border: 1px solid #38383b; padding: 4px; }
"""


class AddressMap(QWidget):
    """One square per address of a /24 or smaller network. Hosts that answered are filled."""

    host_clicked = Signal(str)
    COLUMNS, GAP = 32, 4

    def __init__(self):
        super().__init__()
        self.addresses, self.active = [], set()
        self.setMouseTracking(True)
        self.setMinimumHeight(196)

    def set_network(self, network, active):
        self.active = set(active)
        self.addresses = ([str(a) for a in network] if network is not None and network.num_addresses <= 256
                          else sorted(self.active, key=ip_address))
        self.update()

    def _cell(self):
        rows = max(1, -(-len(self.addresses) // self.COLUMNS))
        return min((self.width() + self.GAP) / self.COLUMNS, (self.height() + self.GAP) / rows, 30)

    def _address_at(self, pos):
        cell = self._cell()
        column, row = int(pos.x() // cell), int(pos.y() // cell)
        index = row * self.COLUMNS + column
        return self.addresses[index] if column < self.COLUMNS and index < len(self.addresses) else None

    def paintEvent(self, _event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        cell = self._cell()
        size = cell - self.GAP
        for i, address in enumerate(self.addresses):
            square = QRectF(i % self.COLUMNS * cell + .5, i // self.COLUMNS * cell + .5, size - 1, size - 1)
            on = address in self.active
            painter.setPen(QPen(QColor(ACCENT if on else "#38383b"), 1))
            painter.setBrush(QColor(ACCENT) if on else Qt.NoBrush)
            painter.drawRoundedRect(square, 3, 3)

    def mouseMoveEvent(self, event):
        address = self._address_at(event.position())
        self.setCursor(Qt.PointingHandCursor if address in self.active else Qt.ArrowCursor)
        if address:
            QToolTip.showText(event.globalPosition().toPoint(), address, self)

    def mousePressEvent(self, event):
        address = self._address_at(event.position())
        if event.button() == Qt.LeftButton and address in self.active:
            self.host_clicked.emit(address)


class Ui_MainWindow:
    def setupUi(self, window):
        window.setWindowTitle("Network Scanner")
        window.resize(1120, 720)
        window.setMinimumSize(880, 560)
        window.setStyleSheet(STYLE)
        root = QWidget(objectName="content")
        window.setCentralWidget(root)
        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.stackedWidget = QStackedWidget()
        layout.addWidget(self._sidebar())
        layout.addWidget(self.stackedWidget, 1)

        self.discovery_target = QLineEdit(placeholderText="192.168.1.0/24", accessibleName="Network to discover")
        self.discovery_type = QComboBox(accessibleName="Discovery method")
        self.discovery_type.addItems(["Standard", "ARP", "Ping"])
        self.Analyse = QPushButton("Find hosts", objectName="primary")
        self.Refresh = QPushButton("Clear")
        self.discovery_output = self._output("Hosts that answer will be listed here")
        self._page("Host discovery", "Enter a network you are allowed to test, as an address and prefix",
                   [self.discovery_target, self.discovery_type, self.Analyse, self.Refresh], [self.discovery_output])

        self.scan_target = QLineEdit(placeholderText="192.168.1.10", accessibleName="Address to scan")
        self.comboBox = QComboBox(accessibleName="Scan type")
        self.start_scan = QPushButton("Start scan", objectName="primary")
        self.scan_output = self._output("Open ports, services and script results will be listed here")
        self._page("Scan", "Enter one address. SYN, UDP and OS scans may need administrator rights",
                   [self.scan_target, self.comboBox, self.start_scan], [self.scan_output])

        self.address_map = AddressMap()
        self.host_table = QTableWidget(0, 4)
        self.host_table.setHorizontalHeaderLabels(["Address", "Name", "MAC address", "Vendor"])
        self.host_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.host_table.horizontalHeader().setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.host_table.verticalHeader().hide()
        self.host_table.verticalHeader().setDefaultSectionSize(40)
        self.host_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.host_table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.host_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.host_table.setShowGrid(False)
        self.dashboard_hint = self._page("Dashboard", "Run a host discovery to fill this page", [],
                                         [self.address_map, self.host_table])

    def _sidebar(self):
        bar = QWidget(objectName="sidebar")
        bar.setFixedWidth(240)
        box = QVBoxLayout(bar)
        box.setContentsMargins(12, 24, 12, 16)
        box.setSpacing(4)
        box.addWidget(QLabel("Network Scanner", objectName="brand"))
        self.nav = QButtonGroup(bar)
        for i, (text, icon) in enumerate([("Host discovery", "radar"), ("Scan", "travel_explore"),
                                          ("Dashboard", "communities")]):
            button = QPushButton(QIcon(ICON.format(icon)), "  " + text, checkable=True)
            button.setIconSize(QSize(18, 18))
            self.nav.addButton(button, i)
            box.addWidget(button)
        self.nav.button(0).setChecked(True)
        self.nav.idClicked.connect(self.stackedWidget.setCurrentIndex)
        self.stackedWidget.currentChanged.connect(lambda i: self.nav.button(i).setChecked(True))
        box.addStretch()
        self.status = QLabel("Ready", objectName="status", wordWrap=True)
        self.status.setContentsMargins(12, 0, 12, 12)
        self.exportButton = QPushButton("Export results")
        self.exitButton = QPushButton("Exit")
        box.addWidget(self.status)
        box.addWidget(self.exportButton)
        box.addWidget(self.exitButton)
        return bar

    @staticmethod
    def _output(placeholder):
        output = QPlainTextEdit(readOnly=True, placeholderText=placeholder)
        installed = QFontDatabase.families()
        family = next((f for f in ("Cascadia Mono", "Consolas", "Menlo", "DejaVu Sans Mono") if f in installed),
                      QFontDatabase.systemFont(QFontDatabase.FixedFont).family())
        output.setStyleSheet(f'font-family: "{family}"; font-size: 14px;')
        return output

    def _page(self, title, hint, controls, content):
        page = QWidget(objectName="content")
        box = QVBoxLayout(page)
        box.setContentsMargins(32, 28, 32, 32)
        box.setSpacing(0)
        box.addWidget(QLabel(title, objectName="title"))
        box.addSpacing(4)
        label = QLabel(hint, objectName="hint")
        box.addWidget(label)
        box.addSpacing(24)
        if controls:
            row = QHBoxLayout()
            row.setSpacing(12)
            for control in controls:
                row.addWidget(control, 1 if isinstance(control, QLineEdit) else 0)
            box.addLayout(row)
            box.addSpacing(24)
        for i, widget in enumerate(content):
            if i:
                box.addSpacing(24)
            box.addWidget(widget, 1 if i == len(content) - 1 else 0)
        self.stackedWidget.addWidget(page)
        return label
