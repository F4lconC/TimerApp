import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QLabel, QHBoxLayout, QLineEdit, QDialog, QTextEdit, QDesktopWidget
from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtGui import QPixmap, QIcon
from globalVariables import *
from CircleButton import CircleButton
from os import path

class MainFrameView(QWidget):
    closeRequested = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        
        self.setStyleSheet(f"""
            
            QWidget {{
                background-color: {backgroundColor}
            }}
                        
            QLabel {{
                font-size: 80px;
                font-family: Arial;
                margin: 0;
                color: white;
            }}                               
        """)
        
        self.setFixedWidth(900)
        self.setFixedHeight(600)
        self.initUI()

    def initUI(self):
        
        self.totalWorkLabel = QLabel("Today you worked:")
        self.totalWorkLabel.setStyleSheet("""
            font-size: 18px;
            margin: 0;
        """)
        self.totalWorkLabel.setAlignment(Qt.AlignLeft)
        
        self.totalHour = QLabel("0 hours,")
        self.totalHour.setStyleSheet("font-size: 15px; margin: 0")
        self.totalHour.setAlignment(Qt.AlignLeft)
        
        self.totalMinute = QLabel("0 Minutes,")
        self.totalMinute.setStyleSheet("font-size: 15px; margin: 0")
        self.totalMinute.setAlignment(Qt.AlignLeft)
        
        self.totalSecond = QLabel("0 Seconds.")
        self.totalSecond.setStyleSheet("font-size: 15px; margin: 0")
        self.totalSecond.setAlignment(Qt.AlignLeft)
        
        totalWorkBottomLayout = QHBoxLayout()
        totalWorkBottomLayout.addWidget(self.totalHour)
        totalWorkBottomLayout.addWidget(self.totalMinute)
        totalWorkBottomLayout.addWidget(self.totalSecond)
        totalWorkBottomLayout.addStretch()
        
        totalWorkHlayout = QHBoxLayout()
        totalWorkHlayout.addWidget(self.totalWorkLabel)
        totalWorkHlayout.addStretch()
        
        self.totalWorkLabel.setAlignment(Qt.AlignCenter)
        totalWorkLayout = QVBoxLayout()
        totalWorkLayout.addStretch()
        totalWorkLayout.addLayout(totalWorkHlayout)
        totalWorkLayout.addLayout(totalWorkBottomLayout)
        totalWorkLayout.addStretch()
        
        
        

        self.hourLabel = QLabel("00")
        aaa = QLabel(":")
        self.minuteLabel = QLabel("00")
        aaaa = QLabel(":")
        self.secondLabel = QLabel("00")
        
        timeLayout = QHBoxLayout()
        timeLayout.addStretch()
        timeLayout.addWidget(self.hourLabel)
        timeLayout.addWidget(aaa)
        timeLayout.addWidget(self.minuteLabel)
        timeLayout.addWidget(aaaa)
        timeLayout.addWidget(self.secondLabel)
        timeLayout.addStretch()
        
        
        self.startButton = CircleButton()
        pixmap = QPixmap("/home/yusuf/Desktop/timerApp/" + path.join("icons", "play.svg"))
        icon = QIcon(pixmap)
        self.startButton.setIcon(icon)
        self.startButton.setIconSize(pixmap.size())

        
        self.endButton = CircleButton()
        
        pixmap = QPixmap("/home/yusuf/Desktop/timerApp/" + path.join("icons", "stop.svg"))
        icon = QIcon(pixmap)
        self.endButton.setIcon(icon)
        self.endButton.setIconSize(pixmap.size())
        self.endButton.hide()
        
        
        self.pauseButton = CircleButton()
        self.pauseButton.setEnabled(False)
        
        pixmap = QPixmap("/home/yusuf/Desktop/timerApp/" + path.join("icons", "pause.svg"))
        icon = QIcon(pixmap)
        self.pauseButton.setIcon(icon)
        self.pauseButton.setIconSize(pixmap.size())
        
        buttonLayout = QHBoxLayout()
        buttonLayout.addStretch(6)
        buttonLayout.addWidget(self.startButton)
        buttonLayout.addStretch(1)
        buttonLayout.addWidget(self.pauseButton)
        buttonLayout.addWidget(self.endButton)
        buttonLayout.addStretch(6)
        
        mainLayout = QVBoxLayout()
        mainLayout.addLayout(totalWorkLayout)
        mainLayout.addStretch(5)
        mainLayout.addLayout(timeLayout)
        mainLayout.addStretch(5)
        mainLayout.addLayout(buttonLayout)
        mainLayout.addStretch(5)
        
        self.setLayout(mainLayout)


    def closeEvent(self, event):
        self.closeRequested.emit()
        super().closeEvent(event)
        

class InputDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.sessionName = None
        self.sessionDescription = None
        self.setFixedWidth(450)
        self.setFixedHeight(300)
        
        self.setStyleSheet(f"""
                           
            QDialog {{
                background-color: {backgroundColor};
                padding: 20px;
            }}
                           
            QLabel {{
                color: white;
                font-size: 13px;
                margin-bottom: 0;
                margin-left:15px;
                margin-top: 24px;
                margin-right: 15px;
            }}                
            
            QLineEdit, QTextEdit {{
                border: 1px solid {buttonColor};
                border-radius: 2px;
                padding: 6px 4px;
                background-color: {buttonHoverColor};
                color: white;
                margin-left: 15px;
                margin-right: 15px;
            }}  
            
            QPushButton {{
                margin-left: 300px;
                margin-top: 20px;
                margin-right: 15px;
                font-size: 14px;
                padding: 6px 4px;
                color: white;
                background-color: {buttonColor};
                border: none;
                border-radius: 32px;
            }}
            
            QVBoxLayout {{
                margin: 30px;
            }} 
        """)

    def initUI(self):
        self.setWindowTitle('Input Dialog')
        self.setGeometry(100, 100, 300, 150)

        layout = QVBoxLayout()

        self.label1 = QLabel("Session Name:", self)
        self.nameInput = QLineEdit(self)
        layout.addWidget(self.label1)
        layout.addWidget(self.nameInput)
        layout.addStretch()

        self.label2 = QLabel('How was your session?', self)
        self.descriptionInput = QTextEdit(self)
        layout.addWidget(self.label2)
        layout.addWidget(self.descriptionInput)
        layout.addStretch()

        self.saveButton = QPushButton('Save', self)
        self.saveButton.clicked.connect(self.GetSessionInfos)
        layout.addWidget(self.saveButton)

        self.center()

        self.setLayout(layout)
        
    def center(self):
        screen = QDesktopWidget().screenGeometry()
        dialog_geometry = self.geometry()
        x = (screen.width() - dialog_geometry.width()) // 2 - 64
        y = (screen.height() - dialog_geometry.height()) // 2 - 80
        self.move(x, y)

    def GetSessionInfos(self):
        self.sessionName = self.nameInput.text()
        self.sessionDescription = self.descriptionInput.toPlainText()
        self.accept()  

        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainFrameView()
    window.show()
    sys.exit(app.exec_())