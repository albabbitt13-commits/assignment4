# Problem 1: Duplicate Tracker
# Data Structure Used: Set
# A set is good here because it does not allow duplicates and has fast lookup time.

def has_duplicates(product_ids):
    seen = set()
    for item in product_ids:
        if item in seen:
            return True
        seen.add(item)
    return False


# Problem 2: Order Manager
# Data Structure Used: Queue (implemented using a list)
# A queue works because tasks are added to the end and removed from the front.

class TaskQueue:
    def __init__(self):
        self.queue = []

    def add_task(self, task):
        self.queue.append(task)

    def remove_oldest_task(self):
        if len(self.queue) == 0:
            return None
        return self.queue.pop(0)


# Problem 3: Unique Value Counter
# Data Structure Used: Set
# A set automatically tracks unique values and makes counting easy.

class UniqueTracker:
    def __init__(self):
        self.values = set()

    def add(self, value):
        self.values.add(value)

    def get_unique_count(self):
        return len(self.values)


# -------- TESTS --------
print(has_duplicates([10, 20, 30, 20, 40]))  # True
print(has_duplicates([1, 2, 3, 4, 5]))       # False

task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
print(task_queue.remove_oldest_task())       # Email follow-up

tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
print(tracker.get_unique_count())            # 2
