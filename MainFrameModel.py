from ast import main
from PyQt5.QtCore import QTimer
from ClockSession import ClockSession
from datetime import datetime
import sqlite3


class MainFrameModel:
    
    def __init__(self):
        
        self.timer = QTimer()
        
        self.dailyGoal = 7

        self.timeInSeconds = 0
        
        self.clockSession = ClockSession()

    
    def saveSession(self):
        self.clockSession.saveSession()
    
    def reset(self):
        
        self.timeInSeconds = 0
        self.clockSession = ClockSession()
        
    def getTotalWorkOnToday(self):
        today = datetime.now().strftime("%d/%m/%y")
        con = sqlite3.connect("/home/yusuf/Desktop/timerApp/database.db")
        cursor = con.cursor()
        cursor.execute(f"""
            SELECT SUM(sessionLength) from Sessions
            WHERE date = '{today}'
            GROUP BY date
        """)    
        work = cursor.fetchone()
        
        if work is None:
            work = 0
        else:
            work = work[-1]
        
        con.close()
        return work
        
        
if __name__ == "__main__":
        
    a = MainFrameModel()
    a.getTotalWorkOnToday()