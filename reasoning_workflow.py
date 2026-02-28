import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from datetime import datetime

class TaskPlanner(FileSystemEventHandler):
    """
    Handles incoming tasks and creates detailed plan files
    without executing the tasks themselves.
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
            print(f"New task file detected: {event.src_path}")
            self.create_plan_file(event.src_path)

    def create_plan_file(self, task_file_path):
        """
        Reads the task file and creates a detailed plan in Needs_Action
        """
        try:
            # Read the content of the task file
            with open(task_file_path, 'r', encoding='utf-8') as f:
                task_content = f.read()

            # Get the original filename without path
            original_filename = os.path.basename(task_file_path)

            # Create a timestamp for the plan file
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            # Create the plan filename
            plan_filename = f"Plan_{timestamp}.md"
            plan_path = os.path.join(self.needs_action_dir, plan_filename)

            # Create the plan content with the required sections
            plan_content = f"# Task Plan\n\n"
            plan_content += f"## Original Task\n{task_content}\n\n"
            plan_content += "## Objective\n"
            plan_content += "To complete the task described in the original file according to specified requirements.\n\n"
            plan_content += "## Step-by-Step Plan\n"
            plan_content += "- [ ] Analyze the original task requirements\n"
            plan_content += "- [ ] Gather necessary resources and information\n"
            plan_content += "- [ ] Execute the steps outlined in the task\n"
            plan_content += "- [ ] Verify the results meet the requirements\n"
            plan_content += "- [ ] Document the outcome\n\n"
            plan_content += "## Priority\n"
            plan_content += "Medium\n\n"
            plan_content += "## Requires Human Approval?\n"
            plan_content += "Yes\n\n"
            plan_content += "## Suggested Output\n"
            plan_content += "The deliverable specified in the original task file.\n"

            # Write the plan to the Needs_Action directory
            with open(plan_path, 'w', encoding='utf-8') as f:
                f.write(plan_content)

            print(f"Plan created: {plan_path}")

        except Exception as e:
            print(f"Error creating plan for file {task_file_path}: {e}")

def main():
    # Define the directories to watch and respond to
    inbox_dir = "vault/Inbox/"
    needs_action_dir = "vault/Needs_Action/"

    # Create the directories if they don't exist
    os.makedirs(inbox_dir, exist_ok=True)
    os.makedirs(needs_action_dir, exist_ok=True)

    # Create event handler
    event_handler = TaskPlanner(inbox_dir, needs_action_dir)

    # Create observer
    observer = Observer()
    observer.schedule(event_handler, inbox_dir, recursive=False)

    # Start the observer
    observer.start()
    print(f"Monitoring {inbox_dir} for new tasks...")

    try:
        # Keep the script running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        # Stop the observer when interrupted
        observer.stop()
        print("\nStopping task planner...")

    # Wait for the observer to finish
    observer.join()

if __name__ == "__main__":
    main()