#kovic sourdif 404
#3 octobre
# Code qui retourne un str entrée par l'utilisateur

class StringFoo:
    def __init__(self):
        self.message = ""

    def set_string(self):
        self.message = input("Votre message: ")

    def print_string(self):
        print(self.message.upper())


function = StringFoo()
function.set_string()
function.print_string()






