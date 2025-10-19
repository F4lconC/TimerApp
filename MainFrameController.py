import sys
from PyQt5.QtWidgets import QApplication, QDialog, QPushButton, QVBoxLayout, QLineEdit, QLabel
from PyQt5.QtCore import QTimer
from datetime import datetime
from MainFrameModel import MainFrameModel
from MainFrameView import MainFrameView, InputDialog


class MainFrameController():
    
    def __init__(self, model: MainFrameModel, view: MainFrameView):
        
        self.model = model
        self.view = view
        
        self.model.timer.timeout.connect(self.updateTimer)
        self.view.startButton.clicked.connect(self.startTimer)
        self.view.pauseButton.clicked.connect(self.stopTimer)
        self.view.endButton.clicked.connect(self.endSession)
        self.view.closeRequested.connect(self.closeRequested)
        self.todayTotalWork = self.model.getTotalWorkOnToday()
        self.todayTotalWork = self.formatSeconds(self.todayTotalWork)
        self.view.totalSecond.setText(self.todayTotalWork[0] + " Seconds.")
        self.view.totalMinute.setText(self.todayTotalWork[1] + " Minutes,")
        self.view.totalHour.setText(self.todayTotalWork[2] + " Hours,")

    
    def startTimer(self):
        
        self.model.timer.start(1000)
        self.view.startButton.setEnabled(False)
        self.view.pauseButton.setEnabled(True)
        self.view.endButton.hide()
        self.view.pauseButton.show()
        if self.model.timeInSeconds == 0:
            self.setStartTime()
            
        
    def setStartTime(self):
        now = datetime.now()
        self.model.clockSession.setStartingTime((now.strftime("%H:%M:%S")))
        self.model.clockSession.setDate(now.strftime("%d/%m/%y"))
        
    def stopTimer(self):
        self.model.timer.stop()
        self.view.startButton.setEnabled(True)
        self.view.pauseButton.setEnabled(False)
        self.view.endButton.show()
        self.view.pauseButton.hide()
        
    def updateTimer(self):
        self.model.timeInSeconds += 1
        self.updateClockLabels()
        self.updateTotalLabels()
    
    def updateClockLabels(self):
        
        second = int(self.view.secondLabel.text())
        if second == 59:
            self.view.secondLabel.setText("00")
            minute = int(self.view.minuteLabel.text())
            if minute == 59:
                self.view.minuteLabel.setText("00")
                hour = int(self.view.hourLabel.text())
                self.view.hourLabel.setText(("" if hour > 8 else "0") + str(hour + 1))
            else:
                self.view.minuteLabel.setText(("" if minute > 8 else "0") + str(minute+1))
        else:
            self.view.secondLabel.setText(("" if second > 8 else "0") + str(second + 1))
            
    def updateTotalLabels(self):
        
        second = int(self.view.totalSecond.text().split()[0])
        if second == 59:
            self.view.totalSecond.setText("0 Seconds.")
            minute = int(self.view.totalMinute.text().split()[0])
            if minute == 59:
                self.view.totalMinute.setText("0 Minutes,")
                hour = int(self.view.totalHour.text().split()[0])
                self.view.totalHour.setText(str(hour + 1) + (" Hours," if hour + 1 != 1 else " Hour,"))
            else:
                self.view.totalMinute.setText(str(minute+1) + (" Minutes," if minute + 1 != 1 else " Minute,"))
        else:
            self.view.totalSecond.setText(str(second + 1) + (" Seconds." if second + 1 != 1 else " Second."))
        
            
        
    def formatSeconds(self, timeInSeconds):
        
        second = str(timeInSeconds % 60)
        minute = str(timeInSeconds // 60 % 60)
        hour =str(timeInSeconds // 3600)
        return second, minute, hour
        
    def endSession(self):
        
        dialog = InputDialog()
        if dialog.exec_() == QDialog.Accepted: 
            self.model.clockSession.setTitle(dialog.sessionName)
            self.model.clockSession.setDescription(dialog.sessionDescription)
        
        self.model.clockSession.setSessionLength(self.model.timeInSeconds)
        self.model.saveSession()
        self.model.reset()
        self.resetClockLabels()
        
    def resetClockLabels(self):
        self.view.hourLabel.setText("00")
        self.view.minuteLabel.setText("00")
        self.view.secondLabel.setText("00")
        
        
    def closeRequested(self):
        
        if self.model.timeInSeconds != 0:
            self.model.clockSession.setSessionLength(self.model.timeInSeconds)
            self.model.saveSession()
        print(1)
        self.view.close()
        
        


        
if __name__ == "__main__":
    
    app = QApplication(sys.argv)
    model = MainFrameModel()
    view = MainFrameView()
    controller = MainFrameController(model, view)
    
    
    view.show()
    sys.exit(app.exec_())