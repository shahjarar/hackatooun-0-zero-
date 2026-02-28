import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class MarkdownHandler(FileSystemEventHandler):
    """
    Handles file system events for markdown files
    """
    def __init__(self, inbox_dir, needs_action_dir):
        self.inbox_dir = inbox_dir
        self.needs_action_dir = needs_action_dir

    def on_created(self, event):
        """
        Triggered when a new file is created in the watched directory
        """
        # Check if the created file is a .md file and not a directory
        if not event.is_directory and event.src_path.endswith('.md'):
            print(f"New markdown file detected: {event.src_path}")

            # Process the new markdown file
            self.process_markdown_file(event.src_path)

    def process_markdown_file(self, file_path):
        """
        Reads the markdown file and creates a response in Needs_Action
        """
        try:
            # Read the content of the new markdown file
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Get the original filename without path
            original_filename = os.path.basename(file_path)

            # Create a response filename
            response_filename = f"response_{original_filename}"
            response_path = os.path.join(self.needs_action_dir, response_filename)

            # Create the response content with title and summary
            response_content = f"# Response to: {original_filename}\n\n"
            response_content += "## Summary\n"
            response_content += f"This is an automated response to the file '{original_filename}'.\n\n"
            response_content += "## Original Content\n"
            response_content += f"{content}\n\n"
            response_content += "## Next Steps\n"
            response_content += "- Review the content\n"
            response_content += "- Take necessary actions\n"
            response_content += "- Update status as needed\n"

            # Write the response to the Needs_Action directory
            with open(response_path, 'w', encoding='utf-8') as f:
                f.write(response_content)

            print(f"Response created: {response_path}")

        except Exception as e:
            print(f"Error processing file {file_path}: {e}")

def main():
    # Define the directories to watch and respond to
    inbox_dir = "vault/Inbox/"
    needs_action_dir = "vault/Needs_Action/"

    # Create the directories if they don't exist
    os.makedirs(inbox_dir, exist_ok=True)
    os.makedirs(needs_action_dir, exist_ok=True)

    # Create event handler
    event_handler = MarkdownHandler(inbox_dir, needs_action_dir)

    # Create observer
    observer = Observer()
    observer.schedule(event_handler, inbox_dir, recursive=False)

    # Start the observer
    observer.start()
    print(f"Watching {inbox_dir} for new .md files...")

    try:
        # Keep the script running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        # Stop the observer when interrupted
        observer.stop()
        print("\nStopping file watcher...")

    # Wait for the observer to finish
    observer.join()

if __name__ == "__main__":
    main()