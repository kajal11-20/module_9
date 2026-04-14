class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change):
        self.current_speed += change

        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed

        if self.current_speed < 0:
            self.current_speed = 0

    # drive method
    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours


# main program
car = Car("ABC-123", 142)

# set example values
car.current_speed = 60
car.travelled_distance = 2000

# drive for 1.5 hours
car.drive(1.5)

print("Travelled distance:", car.travelled_distance)