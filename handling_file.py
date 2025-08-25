file = open("myAssignment.pdf", "w")
file.write('i am writing my first line of code as a software developer.')


file = open("myAssignment.pdf", "r")
data = file.read()


file = open("myAssignment.pdf", "a")
file.write("I am adding a new line to my existing code.")


try:
    file_name = input("Please enter the file name: ")
    file = open(file_name, "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found.")

