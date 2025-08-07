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

        self.setLayout(vbox_layout)

        self.time_label.setAlignment(Qt.AlignCenter)

        hbox_layout = QHBoxLayout()

        hbox_layout.addWidget(self.start_button)
        hbox_layout.addWidget(self.stop_button)
        hbox_layout.addWidget(self.reset_button)

        vbox_layout.addLayout(hbox_layout)

        self.setStyleSheet("""
                           QPushButton, QLabel{
                               font-family: Calibri;
                               font-weight: bold;
                               padding: 20px;
                               border-radius: 20px;
                           }
                           QPushButton{
                               font-size: 60px;
                           }
                           QLabel{
                               font-size: 120px;
                               background-color: hsl(200, 100%, 85%);
                           }
                           """)

        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
        self.timer.timeout.connect(self.update_display)

    def start(self):
        self.timer.start(10)

    def stop(self):
        self.timer.stop

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0, 0)
        self.time_label.setText(self.format_time(self.time))

    def format_time(self, time):
        hours = time.hour()
        minutes = time.minute()
        seconds = time.second()
        milliseconds = time.msec() // 10
        return f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"

    def update_display(self):
        self.time = self.time.addMSecs(10)
        self.time_label.setText(self.format_time(self.time))


def main():
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
