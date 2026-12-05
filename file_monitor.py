from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os
import time


class CanaryHandler(FileSystemEventHandler):

    def on_modified(self, event):
        if not event.is_directory:
            print(f"[ALERT] Modified: {event.src_path}")

    def on_deleted(self, event):
        if not event.is_directory:
            print(f"[ALERT] Deleted: {event.src_path}")

    def on_moved(self, event):
        if not event.is_directory:
            print(f"[ALERT] Renamed: {event.src_path} -> {event.dest_path}")


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

WATCH_PATH = os.path.join(BASE_DIR, "decoy_environment")

print("=" * 50)
print("CANARYGUARD MONITORING SYSTEM")
print("=" * 50)
print("Watching Folder:", WATCH_PATH)

event_handler = CanaryHandler()

observer = Observer()

observer.schedule(
    event_handler,
    WATCH_PATH,
    recursive=False
)

observer.start()

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    observer.stop()

observer.join()