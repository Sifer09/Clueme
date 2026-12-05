import sys
from PySide6.QtWidgets import QApplication
from clueme.config import load_config
from clueme.window import CluemeWindow
from clueme.hotkeys import HotkeyManager

def main():
    config = load_config()
    app = QApplication(sys.argv)
    window = CluemeWindow(config)
    hotkeys = HotkeyManager(
        capture=config.capture_hotkey,
        quit_key=config.quit_hotkey,
        reset=config.reset_hotkey,
        on_capture=window.capture_and_analyze,
        on_quit=app.quit,
        on_reset=window.clear_response,
    )
    hotkeys.start()
    window.show()
    code = app.exec()
    hotkeys.stop()
    sys.exit(code)

if __name__ == "__main__":
    main()
