class Myclass:
    __privateVar = 27

    def __priMeth(self):
        print("I am inside Myclass")

    def hello(self):
        print("Private variable value ", Myclass.__privateVar)

foo = Myclass()
foo.hello()
foo.priMeth()