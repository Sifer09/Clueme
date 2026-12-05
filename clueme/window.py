from PySide6.QtCore import QObject, Signal, QRunnable, QThreadPool
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton, QMessageBox
from PySide6.QtGui import QFont
from clueme.assistant import CluemeAssistant
from clueme.screen import capture_primary_screen_data_url

class WorkerSignals(QObject):
    finished = Signal(str)
    failed = Signal(str)

class AnalyzeWorker(QRunnable):
    def __init__(self, assistant, image_data_url):
        super().__init__()
        self.assistant = assistant
        self.image_data_url = image_data_url
        self.signals = WorkerSignals()

    def run(self):
        try:
            self.signals.finished.emit(self.assistant.analyze(self.image_data_url))
        except Exception as exc:
            self.signals.failed.emit(str(exc))

class CluemeWindow(QWidget):
    def __init__(self, config):
        super().__init__()
        self.config = config
        self.pool = QThreadPool.globalInstance()
        self.setWindowTitle("Clueme")
        self.resize(460, 560)
        self.setMinimumSize(360, 320)
        self.setStyleSheet("""
            QWidget { background: #17191f; color: #f2f3f5; }
            QTextEdit { background: #222630; border: 1px solid #3b4250;
                        border-radius: 10px; padding: 10px; color: #f2f3f5; }
            QPushButton { background: #e58a68; color: #17191f; border: 0;
                          border-radius: 8px; padding: 10px; font-weight: 600; }
        """)
        layout = QVBoxLayout(self)
        title = QLabel("Clueme — Screen Assistant")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        self.status = QLabel("Ready. Press Alt+Enter to analyze your screen.")
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.capture_button = QPushButton("Capture and analyze")
        self.capture_button.clicked.connect(self.capture_and_analyze)
        layout.addWidget(title)
        layout.addWidget(self.status)
        layout.addWidget(self.output, 1)
        layout.addWidget(self.capture_button)

    def capture_and_analyze(self):
        if not self.capture_button.isEnabled():
            return
        try:
            image_url = capture_primary_screen_data_url()
            assistant = CluemeAssistant(
                self.config.api_key, self.config.base_url, self.config.model
            )
        except Exception as exc:
            QMessageBox.critical(self, "Clueme setup error", str(exc))
            return
        self.capture_button.setEnabled(False)
        self.status.setText("Analyzing screenshot…")
        self.output.setPlainText("Please wait while Clueme analyzes the captured screen.")
        worker = AnalyzeWorker(assistant, image_url)
        worker.signals.finished.connect(self._show_result)
        worker.signals.failed.connect(self._show_error)
        self.pool.start(worker)

    def _show_result(self, result):
        self.output.setPlainText(result)
        self.status.setText("Analysis complete.")
        self.capture_button.setEnabled(True)

    def _show_error(self, error):
        self.output.setPlainText(f"Could not analyze the screenshot:\n{error}")
        self.status.setText("Something went wrong.")
        self.capture_button.setEnabled(True)

    def clear_response(self):
        self.output.clear()
        self.status.setText("Ready.")
