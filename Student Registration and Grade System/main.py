# Initial list of students
students = {
    "Carlos Sainz": {},
    "Lando Norris": {},
    "George Russell": {}
    }

courses = ["Mathematics", "Physics", "Chemistry", "Biology", "History", "Geography", "Language", "English"]

# Function to add students
def register_student():
    name = input("\nEnter the student's name: ")
    students[name] = {}
