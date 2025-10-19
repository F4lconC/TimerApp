import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QLabel
from PyQt5.QtCore import QTimer

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("QTimer Example")
        self.setGeometry(100, 100, 300, 200)

        # Create a central widget and set it as the central widget of the window
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        # Create a layout
        self.layout = QVBoxLayout()
        self.central_widget.setLayout(self.layout)

        # Create a label to display the timer count
        self.label = QLabel("Timer Count: 0")
        self.layout.addWidget(self.label)

        # Create a button to start the timer
        self.start_button = QPushButton("Start Timer")
        self.start_button.clicked.connect(self.start_timer)
        self.layout.addWidget(self.start_button)

        # Create a button to stop the timer
        self.stop_button = QPushButton("Stop Timer")
        self.stop_button.clicked.connect(self.stop_timer)
        self.layout.addWidget(self.stop_button)

        # Initialize the timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)

        # Timer count
        self.timer_count = 0

    def start_timer(self):
        self.timer.start(1000)  # Start the timer with a 1-second interval (1000 ms)
        self.timer_count = 2000  # Reset the count
        self.label.setText("Timer Count: 0")  # Reset the label

    def stop_timer(self):
        self.timer.stop()  # Stop the timer

    def update_timer(self):
        self.timer_count += 1  # Increment the timer count
        self.label.setText(f"Timer Count: {self.timer_count}")  # Update the label

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
