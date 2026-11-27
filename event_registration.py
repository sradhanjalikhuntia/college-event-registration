
class Event:
    def __init__(self):
        self.seats = 2

    def register(self):
        if self.seats > 0:
            self.seats -= 1
            return "Registration Successful"
        return "Seats Full"


event = Event()
print(event.register())
print(event.register())
print(event.register())
