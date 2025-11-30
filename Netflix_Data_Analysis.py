import sys
import pandas as pd
import matplotlib.pyplot as plt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton,
    QVBoxLayout, QLabel, QMessageBox
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

try:
    df = pd.read_csv("netflix_users.csv")
except FileNotFoundError:
    df = None


class NetflixApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Netflix Data Analysis")
        self.setGeometry(200, 200, 500, 450)

        self.setStyleSheet("""
            QWidget {
                background-color: #f2f2f2;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 16px;
                padding: 10px;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QLabel {
                color: #333;
            }
        """)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignTop)

        self.title = QLabel("📊 Netflix Data Analyzer")
        self.title.setFont(QFont("Arial", 22, QFont.Bold))
        self.title.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.title)
        layout.addSpacing(20)

        self.btn1 = QPushButton("📘 Age Distribution")
        self.btn1.clicked.connect(self.plot_age)
        layout.addWidget(self.btn1)

        self.btn2 = QPushButton("💳 Subscription Type Count")
        self.btn2.clicked.connect(self.plot_subscription)
        layout.addWidget(self.btn2)

        self.btn3 = QPushButton("🎭 Favorite Genre Count")
        self.btn3.clicked.connect(self.plot_genre)
        layout.addWidget(self.btn3)

        self.setLayout(layout)

    def check_df(self):
        if df is None:
            QMessageBox.warning(self, "Error", "netflix_users.csv not found!")
            return False
        return True

    def plot_age(self):
        if not self.check_df(): return
        df["Age"].plot(kind="hist", bins=10, color="#6cc070", edgecolor="black")
        plt.title("Age Distribution",
                   fontsize= 25)
        plt.xlabel("Age",
                   fontsize= 20)
        plt.ylabel("Users",
                   fontsize= 20)
        plt.tight_layout()
        plt.show()

    def plot_subscription(self):
        if not self.check_df(): return
        df["Subscription_Type"].value_counts().plot(kind="barh",
                                                    color="#6cc070",
                                                    edgecolor="black")
        plt.title("Subscription Type Count",
                   fontsize= 25)
        plt.xlabel("Type",
                   fontsize= 20)
        plt.ylabel("Users",
                   fontsize= 20)
        plt.tight_layout()
        plt.show()

    def plot_genre(self):
        if not self.check_df(): return
        df["Favorite_Genre"].value_counts().plot(kind="barh",
                                                 color="#6cc070",
                                                 edgecolor="black")
        plt.title("Favorite Genre Count",
                   fontsize= 25)
        plt.xlabel("Genre",
                   fontsize= 20)
        plt.ylabel("Users",
                   fontsize= 20)
        plt.tight_layout()
        plt.show()

app = QApplication(sys.argv)
window = NetflixApp()
window.show()
sys.exit(app.exec_())