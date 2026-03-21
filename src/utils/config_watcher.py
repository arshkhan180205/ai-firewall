import threading
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import yaml

class ConfigChangeHandler(FileSystemEventHandler):
    def __init__(self, callback):
        self.callback = callback

    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith("config.yaml"):
            print("Config file changed, reloading...")
            self.callback()

class ConfigWatcher:
    def __init__(self, config_path, reload_callback):
        self.config_path = config_path
        self.reload_callback = reload_callback
        self.observer = Observer()
        self.handler = ConfigChangeHandler(self.reload_callback)

    def start(self):
        import os
        watch_dir = os.path.dirname(self.config_path) or "."
        self.observer.schedule(self.handler, path=watch_dir, recursive=False)
        self.observer.start()
        print(f"Config watcher started on {watch_dir}")

    def stop(self):
        self.observer.stop()
        self.observer.join()
