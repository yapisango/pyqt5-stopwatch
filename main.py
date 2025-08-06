import sys
from PyQt5.QtWidgets import (QWidget, QApplication,
                             QLabel, QPushButton,
                             QVBoxLayout, QHBoxLayout)
from PyQt5.QtCore import QTimer, QTime, Qt


class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time = QTime(0, 0, 0, 0)
        self.time_label = QLabel("00:00:00.00", self)
        self.start_button = QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)
        self.reset_button = QPushButton("Reset", self)
        self.timer = QTimer()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Stop Watch")
        self.setGeometry(250, 100, 500, 500)

        vbox_layout = QVBoxLayout()

        vbox_layout.addWidget(self.time_label)
        vbox_layout.addWidget(self.start_button)
        vbox_layout.addWidget(self.stop_button)
        vbox_layout.addWidget(self.reset_button)

        self.setLayout(vbox_layout)

        self.time_label.setAlignment(Qt.AlignCenter)

    def start_button(self):
        pass

    def sop_button(self):
        pass

    def reset_button(self):
        pass

    def format_time(self, time):
        pass

    def update_display(self):
        pass


def main():
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
