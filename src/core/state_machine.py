class StateMachine:
    def __init__(self):
        self.current = None

    def set(self, state):
        if self.current:
            self.current.on_exit()
        self.current = state
        self.current.on_enter()

    def handle_event(self, event):
        if self.current:
            self.current.handle_event(event)

    def update(self, dt):
        if self.current:
            self.current.update(dt)

    def draw(self, surf):
        if self.current:
            self.current.draw(surf)
