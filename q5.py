'''
Question:
Define a class which has at least two methods:

getString: to get a string from console input
printString: to print the string in upper case.
Also please include simple test function to test the class methods.

Hints:
Use init method to construct some parameters
'''

class Q5:
    def __init__(self):
        self.input_string = ''

    def get_string(self):
        self.input_string = str(input())

    def print_string(self):
        print(self.input_string)


q5 = Q5()
q5.get_string()
q5.print_string()