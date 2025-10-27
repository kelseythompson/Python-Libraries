# Classroom dictionary, lookup program
# CSC500 

# Dictionaries for course information
course_rooms = {
    "CSC101": "3004",
    "CSC102": "4501",
    "CSC103": "6755",
    "NET110": "1244",
    "COM241": "1411"
}

course_instructors = {
    "CSC101": "Haynes",
    "CSC102": "Alvarado",
    "CSC103": "Rich",
    "NET110": "Burke",
    "COM241": "Lee"
}

course_times = {
    "CSC101": "8:00 a.m.",
    "CSC102": "9:00 a.m.",
    "CSC103": "10:00 a.m.",
    "NET110": "11:00 a.m.",
    "COM241": "1:00 p.m."
}

# Get user input
course = input("Enter a course number (e.g., CSC101): ").strip().upper()

# Check if course exists
if course in course_rooms:
    print(f"\nCourse Number: {course}")
    print(f"Room Number: {course_rooms[course]}")
    print(f"Instructor: {course_instructors[course]}")
    print(f"Meeting Time: {course_times[course]}")
else:
    print("\nCourse not found. Please check the course number and try again.")
