class Dog:
    animal='Dog' 
    def __init__(self, breed , colour):
        self.breed =breed
        self.colour=colour

Tommy=Dog('German shephard', 'black')
max=Dog('Husky', 'White')

print("Tommy is a {}".format(Tommy.animal))
print("Woo is a {}".format(max.animal))

print("Tommy is a {}  and is {} in colour".format(Tommy.breed, Tommy.colour))
print("Max is a {} and is {} in colour".format(max.breed, max.colour))