import time
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import logging

logging.basicConfig(level=logging.INFO)

class DropHandler(FileSystemEventHandler):
    def __init__(self, inbox_path: Path, needs_action_path: Path):
        self.inbox = inbox_path
        self.needs_action = needs_action_path

    def on_created(self, event):
        if event.is_directory:
            return
        source = Path(event.src_path)
        if source.parent != self.inbox:
            return

        dest = self.needs_action / f"FILE_{source.name}.md"
        content = f"""---
type: file_drop
original_name: {source.name}
created: {time.strftime("%Y-%m-%d %H:%M:%S")}
status: pending
---

New file dropped: {source.name}
Please process this file.
"""
        dest.write_text(content)
        logging.info(f"Created task file: {dest}")

def start_watcher():
    project_root = Path(__file__).parent
    inbox = project_root / "Inbox"
    needs_action = project_root / "Needs_Action"

    inbox.mkdir(exist_ok=True)
    needs_action.mkdir(exist_ok=True)

    event_handler = DropHandler(inbox, needs_action)
    observer = Observer()
    observer.schedule(event_handler, str(inbox), recursive=False)
    observer.start()

    logging.info("Watcher started. Drop files in 'Inbox' folder...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    start_watcher()
