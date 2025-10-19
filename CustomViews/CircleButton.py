from PyQt5.QtWidgets import QPushButton
from globalVariables import * 
from PyQt5.QtCore import Qt

class CircleButton(QPushButton):
    
    def __init__(self):
        super().__init__()
        
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedHeight(buttonHeight)
        self.setFixedWidth(buttonWidth)
        
        # Store the style properties
        self.borderRadius = borderRadius
        self.buttonColor = buttonColor
        self.buttonHoverColor = buttonHoverColor
        self.buttonclickColor = buttonClickColor
        
        # Set the button style
        self.setStyleSheet(self.get_button_style())
        

    def get_button_style(self):
        return f"""
            QPushButton {{
                border: 2px solid {self.buttonColor};
                border-radius: {self.borderRadius}px;
                background-color: {self.buttonColor};
            }}
            QPushButton:hover {{
                background-color: {self.buttonHoverColor};
            }}                   
            QPushButton:pressed {{
                background-color: {self.buttonclickColor}
            }}
            QPushButton:disabled {{
                background-color: rgba(62,62,62,40)
            }}
        """
