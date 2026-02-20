class Door:
    def __init__(self, is_open=False):
        self.is_open = is_open
    
    def open(self):
        if not self.is_open:
            self.is_open = True
            print("Door is now open")
        else:
            print("Door is already open")
    
    def close(self):
        if self.is_open:
            self.is_open = False
            print("Door is now closed")
        else:
            print("Door is already closed")
    
    def toggle(self):
        if self.is_open:
            self.close()
        else:
            self.open()
    
    def status(self):
        return "open" if self.is_open else "closed"


# Example usage
if __name__ == "__main__":
    my_door = Door()
    print(f"Door status: {my_door.status()}")
    
    my_door.open()
    print(f"Door status: {my_door.status()}")
    
    my_door.close()
    print(f"Door status: {my_door.status()}")
    
    my_door.toggle()
    print(f"Door status: {my_door.status()}")