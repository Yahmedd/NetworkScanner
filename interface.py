# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'interface.ui'
##
## Created by: Qt User Interface Compiler version 6.8.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QGraphicsView, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QStackedWidget,
    QTextBrowser, QTextEdit, QVBoxLayout, QWidget)
import resources_rc
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1303, 786)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.main_widget = QWidget(self.centralwidget)
        self.main_widget.setObjectName(u"main_widget")
        self.main_widget.setGeometry(QRect(220, 20, 841, 771))
        self.main_widget.setStyleSheet(u"")
        self.stackedWidget = QStackedWidget(self.main_widget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(0, 0, 841, 721))
        self.page_discovery = QWidget()
        self.page_discovery.setObjectName(u"page_discovery")
        self.textEdit = QTextEdit(self.page_discovery)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setGeometry(QRect(170, 180, 461, 121))
        self.layoutWidget = QWidget(self.page_discovery)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(140, 330, 542, 123))
        self.verticalLayout_5 = QVBoxLayout(self.layoutWidget)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.ip1 = QLineEdit(self.layoutWidget)
        self.ip1.setObjectName(u"ip1")
        self.ip1.setMinimumSize(QSize(51, 22))
        self.ip1.setMaximumSize(QSize(51, 22))
        self.ip1.setStyleSheet(u"background-color: rgb(170, 170, 170);")

        self.horizontalLayout_6.addWidget(self.ip1)

        self.lineEdit = QLineEdit(self.layoutWidget)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(21, 22))
        self.lineEdit.setMaximumSize(QSize(21, 22))
        self.lineEdit.setReadOnly(True)

        self.horizontalLayout_6.addWidget(self.lineEdit)

        self.ip2 = QLineEdit(self.layoutWidget)
        self.ip2.setObjectName(u"ip2")
        self.ip2.setMinimumSize(QSize(51, 22))
        self.ip2.setMaximumSize(QSize(51, 22))
        self.ip2.setStyleSheet(u"background-color: rgb(170, 170, 170);")

        self.horizontalLayout_6.addWidget(self.ip2)

        self.lineEdit_2 = QLineEdit(self.layoutWidget)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setMinimumSize(QSize(21, 22))
        self.lineEdit_2.setMaximumSize(QSize(21, 22))
        self.lineEdit_2.setReadOnly(True)

        self.horizontalLayout_6.addWidget(self.lineEdit_2)

        self.ip3 = QLineEdit(self.layoutWidget)
        self.ip3.setObjectName(u"ip3")
        self.ip3.setMinimumSize(QSize(51, 22))
        self.ip3.setMaximumSize(QSize(51, 22))
        self.ip3.setStyleSheet(u"background-color: rgb(170, 170, 170);")

        self.horizontalLayout_6.addWidget(self.ip3)

        self.lineEdit_3 = QLineEdit(self.layoutWidget)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        self.lineEdit_3.setMinimumSize(QSize(21, 22))
        self.lineEdit_3.setMaximumSize(QSize(21, 22))
        self.lineEdit_3.setReadOnly(True)

        self.horizontalLayout_6.addWidget(self.lineEdit_3)

        self.ip4 = QLineEdit(self.layoutWidget)
        self.ip4.setObjectName(u"ip4")
        self.ip4.setMinimumSize(QSize(51, 22))
        self.ip4.setMaximumSize(QSize(51, 22))
        self.ip4.setStyleSheet(u"background-color: rgb(170, 170, 170);")

        self.horizontalLayout_6.addWidget(self.ip4)

        self.lineEdit_4 = QLineEdit(self.layoutWidget)
        self.lineEdit_4.setObjectName(u"lineEdit_4")
        self.lineEdit_4.setMinimumSize(QSize(21, 22))
        self.lineEdit_4.setMaximumSize(QSize(21, 22))
        self.lineEdit_4.setReadOnly(True)

        self.horizontalLayout_6.addWidget(self.lineEdit_4)

        self.masque = QLineEdit(self.layoutWidget)
        self.masque.setObjectName(u"masque")
        self.masque.setMinimumSize(QSize(41, 22))
        self.masque.setMaximumSize(QSize(41, 22))
        self.masque.setStyleSheet(u"background-color: rgb(207, 207, 207);")

        self.horizontalLayout_6.addWidget(self.masque)


        self.horizontalLayout_9.addLayout(self.horizontalLayout_6)

        self.discovery_type = QComboBox(self.layoutWidget)
        self.discovery_type.addItem("")
        self.discovery_type.addItem("")
        self.discovery_type.setObjectName(u"discovery_type")
        self.discovery_type.setMinimumSize(QSize(200, 20))
        self.discovery_type.setMaximumSize(QSize(200, 20))

        self.horizontalLayout_9.addWidget(self.discovery_type)


        self.verticalLayout_5.addLayout(self.horizontalLayout_9)

        self.verticalSpacer_3 = QSpacerItem(20, 58, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_3)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.Analyse = QPushButton(self.layoutWidget)
        self.Analyse.setObjectName(u"Analyse")

        self.horizontalLayout_10.addWidget(self.Analyse)

        self.Refresh = QPushButton(self.layoutWidget)
        self.Refresh.setObjectName(u"Refresh")

        self.horizontalLayout_10.addWidget(self.Refresh)


        self.verticalLayout_5.addLayout(self.horizontalLayout_10)

        self.label_7 = QLabel(self.page_discovery)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(210, 30, 431, 81))
        font = QFont()
        font.setPointSize(25)
        self.label_7.setFont(font)
        self.stackedWidget.addWidget(self.page_discovery)
        self.page_scan = QWidget()
        self.page_scan.setObjectName(u"page_scan")
        self.label_4 = QLabel(self.page_scan)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(330, -10, 111, 81))
        self.label_4.setFont(font)
        self.textBrowser = QTextBrowser(self.page_scan)
        self.textBrowser.setObjectName(u"textBrowser")
        self.textBrowser.setGeometry(QRect(40, 230, 721, 441))
        self.layoutWidget1 = QWidget(self.page_scan)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(40, 80, 725, 101))
        self.verticalLayout_2 = QVBoxLayout(self.layoutWidget1)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.lineEdit_5 = QLineEdit(self.layoutWidget1)
        self.lineEdit_5.setObjectName(u"lineEdit_5")
        self.lineEdit_5.setMinimumSize(QSize(131, 22))
        self.lineEdit_5.setMaximumSize(QSize(131, 22))

        self.horizontalLayout_16.addWidget(self.lineEdit_5)

        self.scan_ip1 = QLineEdit(self.layoutWidget1)
        self.scan_ip1.setObjectName(u"scan_ip1")
        self.scan_ip1.setMinimumSize(QSize(51, 22))
        self.scan_ip1.setMaximumSize(QSize(51, 22))
        self.scan_ip1.setStyleSheet(u"background-color: rgb(170, 170, 170);")

        self.horizontalLayout_16.addWidget(self.scan_ip1)

        self.useless_8 = QLineEdit(self.layoutWidget1)
        self.useless_8.setObjectName(u"useless_8")
        self.useless_8.setMinimumSize(QSize(21, 22))
        self.useless_8.setMaximumSize(QSize(21, 22))

        self.horizontalLayout_16.addWidget(self.useless_8)

        self.scan_ip2 = QLineEdit(self.layoutWidget1)
        self.scan_ip2.setObjectName(u"scan_ip2")
        self.scan_ip2.setMinimumSize(QSize(51, 22))
        self.scan_ip2.setMaximumSize(QSize(51, 22))
        self.scan_ip2.setStyleSheet(u"background-color: rgb(170, 170, 170);")

        self.horizontalLayout_16.addWidget(self.scan_ip2)

        self.useless_7 = QLineEdit(self.layoutWidget1)
        self.useless_7.setObjectName(u"useless_7")
        self.useless_7.setMinimumSize(QSize(21, 22))
        self.useless_7.setMaximumSize(QSize(21, 22))
        self.useless_7.setReadOnly(True)

        self.horizontalLayout_16.addWidget(self.useless_7)

        self.scan_ip3 = QLineEdit(self.layoutWidget1)
        self.scan_ip3.setObjectName(u"scan_ip3")
        self.scan_ip3.setMinimumSize(QSize(51, 22))
        self.scan_ip3.setMaximumSize(QSize(51, 22))
        self.scan_ip3.setStyleSheet(u"background-color: rgb(170, 170, 170);")

        self.horizontalLayout_16.addWidget(self.scan_ip3)

        self.useless_2 = QLineEdit(self.layoutWidget1)
        self.useless_2.setObjectName(u"useless_2")
        self.useless_2.setMinimumSize(QSize(21, 22))
        self.useless_2.setMaximumSize(QSize(21, 22))
        self.useless_2.setReadOnly(True)

        self.horizontalLayout_16.addWidget(self.useless_2)

        self.scan_ip4 = QLineEdit(self.layoutWidget1)
        self.scan_ip4.setObjectName(u"scan_ip4")
        self.scan_ip4.setMinimumSize(QSize(51, 22))
        self.scan_ip4.setMaximumSize(QSize(51, 22))
        self.scan_ip4.setStyleSheet(u"background-color: rgb(170, 170, 170);")

        self.horizontalLayout_16.addWidget(self.scan_ip4)

        self.useless = QLineEdit(self.layoutWidget1)
        self.useless.setObjectName(u"useless")
        self.useless.setMinimumSize(QSize(21, 22))
        self.useless.setMaximumSize(QSize(21, 22))
        self.useless.setReadOnly(True)

        self.horizontalLayout_16.addWidget(self.useless)

        self.scan_mask = QLineEdit(self.layoutWidget1)
        self.scan_mask.setObjectName(u"scan_mask")
        self.scan_mask.setMinimumSize(QSize(51, 22))
        self.scan_mask.setMaximumSize(QSize(51, 22))
        self.scan_mask.setStyleSheet(u"background-color: rgb(170, 170, 170);")

        self.horizontalLayout_16.addWidget(self.scan_mask)

        self.comboBox = QComboBox(self.layoutWidget1)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setMinimumSize(QSize(181, 22))
        self.comboBox.setMaximumSize(QSize(181, 22))

        self.horizontalLayout_16.addWidget(self.comboBox)


        self.verticalLayout_2.addLayout(self.horizontalLayout_16)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.start_scan = QPushButton(self.layoutWidget1)
        self.start_scan.setObjectName(u"start_scan")

        self.verticalLayout_2.addWidget(self.start_scan)

        self.stackedWidget.addWidget(self.page_scan)
        self.page_dashboard = QWidget()
        self.page_dashboard.setObjectName(u"page_dashboard")
        self.label_5 = QLabel(self.page_dashboard)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(260, 10, 261, 81))
        self.label_5.setFont(font)
        self.espace_pc = QGraphicsView(self.page_dashboard)
        self.espace_pc.setObjectName(u"espace_pc")
        self.espace_pc.setGeometry(QRect(30, 120, 771, 591))
        self.stackedWidget.addWidget(self.page_dashboard)
        self.page_exit = QWidget()
        self.page_exit.setObjectName(u"page_exit")
        self.label_6 = QLabel(self.page_exit)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(330, 320, 261, 81))
        self.label_6.setFont(font)
        self.stackedWidget.addWidget(self.page_exit)
        self.layoutWidget2 = QWidget(self.centralwidget)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(0, 0, 2, 2))
        self.verticalLayout_6 = QVBoxLayout(self.layoutWidget2)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.layoutWidget3 = QWidget(self.centralwidget)
        self.layoutWidget3.setObjectName(u"layoutWidget3")
        self.layoutWidget3.setGeometry(QRect(0, 0, 2, 2))
        self.verticalLayout_7 = QVBoxLayout(self.layoutWidget3)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.layoutWidget4 = QWidget(self.centralwidget)
        self.layoutWidget4.setObjectName(u"layoutWidget4")
        self.layoutWidget4.setGeometry(QRect(0, 0, 2, 2))
        self.horizontalLayout_7 = QHBoxLayout(self.layoutWidget4)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.layoutWidget5 = QWidget(self.centralwidget)
        self.layoutWidget5.setObjectName(u"layoutWidget5")
        self.layoutWidget5.setGeometry(QRect(0, 0, 2, 2))
        self.verticalLayout_8 = QVBoxLayout(self.layoutWidget5)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.layoutWidget6 = QWidget(self.centralwidget)
        self.layoutWidget6.setObjectName(u"layoutWidget6")
        self.layoutWidget6.setGeometry(QRect(0, 20, 211, 773))
        self.gridLayout = QGridLayout(self.layoutWidget6)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.icon_text_widget = QWidget(self.layoutWidget6)
        self.icon_text_widget.setObjectName(u"icon_text_widget")
        self.icon_text_widget.setMaximumSize(QSize(220, 16777215))
        self.icon_text_widget.setStyleSheet(u"QWidget{\n"
"	background-color: rgb(0, 0, 0);\n"
"	color:white;\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"		background-color:white;\n"
"		border-radius:3px;\n"
"	}")
        self.verticalLayout_4 = QVBoxLayout(self.icon_text_widget)
        self.verticalLayout_4.setSpacing(17)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(-1, 35, -1, -1)
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_scanner2 = QLabel(self.icon_text_widget)
        self.label_scanner2.setObjectName(u"label_scanner2")
        self.label_scanner2.setMaximumSize(QSize(40, 40))
        self.label_scanner2.setPixmap(QPixmap(u":/icons/sensors_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.png"))
        self.label_scanner2.setScaledContents(True)

        self.horizontalLayout_4.addWidget(self.label_scanner2)

        self.line_scanner = QLineEdit(self.icon_text_widget)
        self.line_scanner.setObjectName(u"line_scanner")
        font1 = QFont()
        font1.setBold(True)
        self.line_scanner.setFont(font1)

        self.horizontalLayout_4.addWidget(self.line_scanner)


        self.verticalLayout_4.addLayout(self.horizontalLayout_4)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.hostdiscovery_2 = QPushButton(self.icon_text_widget)
        self.hostdiscovery_2.setObjectName(u"hostdiscovery_2")
        self.hostdiscovery_2.setMaximumSize(QSize(40, 40))
        icon = QIcon()
        icon.addFile(u":/icons/network_ping_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.hostdiscovery_2.setIcon(icon)
        self.hostdiscovery_2.setIconSize(QSize(100, 30))
        self.hostdiscovery_2.setCheckable(False)

        self.horizontalLayout_3.addWidget(self.hostdiscovery_2)

        self.hostdiscovery_3 = QPushButton(self.icon_text_widget)
        self.hostdiscovery_3.setObjectName(u"hostdiscovery_3")
        self.hostdiscovery_3.setStyleSheet(u"	QPushButton{\n"
"	padding-left: -40px\n"
"	}\n"
"\n"
"	QPushButton:hover {\n"
"    background-color: #d0d0d0;  /* Light grey background when hovered */\n"
"}\n"
"\n"
"\n"
"")
        self.hostdiscovery_3.setCheckable(False)

        self.horizontalLayout_3.addWidget(self.hostdiscovery_3)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.scan_2 = QPushButton(self.icon_text_widget)
        self.scan_2.setObjectName(u"scan_2")
        self.scan_2.setMaximumSize(QSize(40, 40))
        icon1 = QIcon()
        icon1.addFile(u":/icons/travel_explore_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.scan_2.setIcon(icon1)
        self.scan_2.setIconSize(QSize(100, 30))
        self.scan_2.setCheckable(False)

        self.horizontalLayout.addWidget(self.scan_2)

        self.scan_3 = QPushButton(self.icon_text_widget)
        self.scan_3.setObjectName(u"scan_3")
        self.scan_3.setStyleSheet(u"	QPushButton{\n"
"		padding-left: -40px\n"
"	}\n"
"	QPushButton:hover {\n"
"    background-color: #d0d0d0;  /* Light grey background when hovered */\n"
"	}\n"
"	QPushButton:pressed {\n"
"    background-color: #f0f0f0;  /* Reset to normal background color when pressed */\n"
"	}")
        self.scan_3.setCheckable(False)

        self.horizontalLayout.addWidget(self.scan_3)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.dashboard_2 = QPushButton(self.icon_text_widget)
        self.dashboard_2.setObjectName(u"dashboard_2")
        self.dashboard_2.setMaximumSize(QSize(40, 40))
        icon2 = QIcon()
        icon2.addFile(u":/icons/communities_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.dashboard_2.setIcon(icon2)
        self.dashboard_2.setIconSize(QSize(100, 30))

        self.horizontalLayout_2.addWidget(self.dashboard_2)

        self.dashboard_3 = QPushButton(self.icon_text_widget)
        self.dashboard_3.setObjectName(u"dashboard_3")
        self.dashboard_3.setStyleSheet(u"	QPushButton{\n"
"		padding-left: -40px\n"
"	}\n"
"\n"
"	QPushButton:hover {\n"
"    background-color: #d0d0d0;  \n"
"	}\n"
"	")
        self.dashboard_3.setCheckable(False)

        self.horizontalLayout_2.addWidget(self.dashboard_3)


        self.verticalLayout.addLayout(self.horizontalLayout_2)


        self.verticalLayout_4.addLayout(self.verticalLayout)

        self.verticalSpacer_2 = QSpacerItem(20, 449, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_2)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.exit_2 = QPushButton(self.icon_text_widget)
        self.exit_2.setObjectName(u"exit_2")
        self.exit_2.setMaximumSize(QSize(40, 40))
        icon3 = QIcon()
        icon3.addFile(u":/icons/logout_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.exit_2.setIcon(icon3)
        self.exit_2.setIconSize(QSize(100, 30))

        self.horizontalLayout_5.addWidget(self.exit_2)

        self.exitButton = QPushButton(self.icon_text_widget)
        self.exitButton.setObjectName(u"exitButton")
        self.exitButton.setStyleSheet(u"	QPushButton{\n"
"		padding-left: -40px\n"
"	}\n"
"	QPushButton:hover {\n"
"    background-color: #d0d0d0;  \n"
"	}\n"
"	QPushButton:pressed {\n"
"    background-color: #f0f0f0; \n"
"	}\n"
"")
        self.exitButton.setCheckable(False)

        self.horizontalLayout_5.addWidget(self.exitButton)


        self.verticalLayout_4.addLayout(self.horizontalLayout_5)


        self.gridLayout.addWidget(self.icon_text_widget, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.scan_3.clicked.connect(lambda: self.stackedWidget.setCurrentIndex(1))  # Switch to page_scan
        self.dashboard_3.clicked.connect(lambda: self.stackedWidget.setCurrentIndex(2))  # Switch to page_dashboard
        self.hostdiscovery_3.clicked.connect(lambda: self.stackedWidget.setCurrentIndex(0))  # Switch to page_discovery
        self.exitButton.clicked.connect(self.exitButton.click)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.textEdit.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:'MS Shell Dlg 2'; font-size:8.25pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:7.8pt;\">Expected format for IP address: 4 numbers between 0 and 255 separated by dots (e.g. 192.168.1.0)</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:7.8pt;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:7.8pt;\">Network mask must be a number between 0 and 32 (ex: /24)</span></p>\n"
"<p style="
                        "\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:7.8pt;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:7.8pt;\">Select the type of scan to be performed (ARP, Ping, etc.)</span></p></body></html>", None))
        self.lineEdit.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.lineEdit_2.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.lineEdit_3.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.lineEdit_4.setText(QCoreApplication.translate("MainWindow", u"/", None))
        self.discovery_type.setItemText(0, QCoreApplication.translate("MainWindow", u"ARP", None))
        self.discovery_type.setItemText(1, QCoreApplication.translate("MainWindow", u"Ping", None))

        self.Analyse.setText(QCoreApplication.translate("MainWindow", u"Analyse", None))
        self.Refresh.setText(QCoreApplication.translate("MainWindow", u"Refresh", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"HOST DISCOVERY", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Scan", None))
        self.textBrowser.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:'MS Shell Dlg 2'; font-size:8.25pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:7.8pt;\">Scan Results :</span></p></body></html>", None))
        self.lineEdit_5.setText(QCoreApplication.translate("MainWindow", u"Target IP Address: ", None))
        self.useless_8.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.useless_7.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.useless_2.setText(QCoreApplication.translate("MainWindow", u".", None))
        self.useless.setText(QCoreApplication.translate("MainWindow", u"/", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"TCP SCAN", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"UDP SCAN", None))
        self.comboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"SYN SCAN", None))
        self.comboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"DISCOVERY SCAN", None))
        self.comboBox.setItemText(4, QCoreApplication.translate("MainWindow", u"VULNERABILITY SCAN", None))
        self.comboBox.setItemText(5, QCoreApplication.translate("MainWindow", u"OS DETECTION", None))

        self.start_scan.setText(QCoreApplication.translate("MainWindow", u"Start Scan", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Dashboard", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Exit", None))
        self.label_scanner2.setText("")
        self.line_scanner.setText(QCoreApplication.translate("MainWindow", u"NetworkScanner", None))
        self.hostdiscovery_2.setText("")
        self.hostdiscovery_3.setText(QCoreApplication.translate("MainWindow", u"Host Discovery", None))
        self.scan_2.setText("")
        self.scan_3.setText(QCoreApplication.translate("MainWindow", u"Scan", None))
        self.dashboard_2.setText("")
        self.dashboard_3.setText(QCoreApplication.translate("MainWindow", u"Dashboard", None))
        self.exit_2.setText("")
        self.exitButton.setText(QCoreApplication.translate("MainWindow", u"Exit", None))
    # retranslateUi

