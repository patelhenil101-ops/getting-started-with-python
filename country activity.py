class India():
    def capital(self):
        print("The capital of India is New Delhi")

    def language(self):
        print("The widely spoken language in India is Hindi")

    def type(self):
        print("India is a developing country")

class USA():
    def capital(self):
        print("The capital of USA is Washington")

    def language(self):
        print("The widely spoken language in the US is English")

    def type(self):
        print("USA is a developed country.")


obj_ind=India()
obj_usa=USA()

for country in(obj_ind, obj_usa):
    country.capital()
    country.language()
    country.type()



