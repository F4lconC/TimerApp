from PyQt5.QtCore import QTimer
from ClockSession import ClockSession
from datetime import datetime
import sqlite3
from pathlib import Path

class MainFrameModel:
    
    def __init__(self):
        
        if not self.checkIfDBExists():
            self.createDB()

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
        con = sqlite3.connect("./database.db")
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
    
    def checkIfDBExists(self):
        file = Path("./database.db")
        return file.is_file()
    
    def createDB(self):
            
        con = sqlite3.connect("./database.db")
        cursor = con.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            startingTime TEXT NOT NULL,
            sessionLength INTEGER NOT NULL,
            title TEXT NOT NULL,
            description TEXT
        )
        """)
        print("created")
        con.commit()
        cursor.execute("""SELECT name FROM sqlite_master 
    WHERE type='table';""")
        print(cursor.fetchall())
        con.close()

if __name__ == "__main__":
        
    a = MainFrameModel()
    a.getTotalWorkOnToday()