from queue_system.queue_manager import QueueManager

queue = QueueManager()

queue.enqueue("echo Hello World")
queue.enqueue("invalidcommand")

print("Jobs Added")