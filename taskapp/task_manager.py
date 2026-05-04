class Task: 
    def __init__(self, name):
        self.name = name
        self.done = False

    def mark_done(self):
        self.done =True
    
    def rename(self, new_name):
        self.name = new_name


class TaskManager:
        def __init__(self):
            self.tasks = []
        
        def add_task(self, name):
             self.tasks.append(Task(name))

        def delete_task(self, index):
             if 0 <= index < len(self.tasks):
                  self.tasks.pop(index)

        def edit_task(self, index, new_name):
             if 0 <= index < len(self.tasks):
                  self.tasks[index].rename(new_name)

        def toggle_task(self, index):
             if 0 <= index < len(self.tasks):
                  task = self.tasks[index]
                  task.done = not task.done
             
                  
             



