from datetime import datetime
import sqlite3


class ClockSession:
    
    def __init__(self):
        
        self.date = None
        self.startingTime = 0
        self.sessionLength = 0
        self.title = None
        self.description = None
        
        self.con = sqlite3.connect("/home/yusuf/Desktop/timerApp/database.db")
        self.cursor = self.con.cursor()
    
    def setDate(self, date):
        self.date = date
        
    def setStartingTime(self, time):
        self.startingTime = time    

    def setSessionLength(self, time):
        self.sessionLength = time
        
    def setTitle(self, title):
        self.title = title
    
    def setDescription(self, description):
        self.description = description
        
    
    def saveSession(self):
        self.cursor.execute("INSERT INTO Sessions (date, startingTime, sessionLength, title, description) VALUES (?,?,?,?,?)", (self.date, self.startingTime, self.sessionLength, self.title, self.description))
        self.con.commit()
        
    def __del__(self):
        self.con.close()