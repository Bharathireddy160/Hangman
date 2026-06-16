class StateManager:
    def __init__(self, start_state):
        self.current = start_state

    def switch(self, new_state):
        self.current = new_state

    def handle_event(self, event):
        self.current.handle_event(event)

    def update(self):
        self.current.update()

    def draw(self, screen):
        self.current.draw(screen)