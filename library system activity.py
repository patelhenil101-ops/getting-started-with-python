class book:
    def __init__(self, title, author, is_borrowed):
        self.title=title
        self.author=author
        self.is_borrowed=is_borrowed

    def borrow(self):
       if self.is_borrowed==True:
            print("The book has been borrowed")
       else:
            print("The book is available")

    def show(self):
       print("Title:", self.title)
       print("Author:", self.author)
                

book1= book("Harry Potter", "J.K Rowling", False)
book1.show()
book1.borrow()

book2= book("Hunger Games", "Suzanne Collins", True)
book2.show()
book2.borrow()

book3= book("Refugee", "Alan Gratz", True)
book3.show()
book3.borrow()