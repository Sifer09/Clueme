from pynput import keyboard

class HotkeyManager:
    def __init__(self, capture, quit_key, reset, on_capture, on_quit, on_reset):
        self.mapping = {
            capture.lower().replace(" ", ""): on_capture,
            quit_key.lower().replace(" ", ""): on_quit,
            reset.lower().replace(" ", ""): on_reset,
        }
        self.listener = None

    def start(self):
        self.listener = keyboard.GlobalHotKeys(self.mapping)
        self.listener.start()

    def stop(self):
        if self.listener:
            self.listener.stop()
