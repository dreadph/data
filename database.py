import sqlite3
# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('student_database.db')
cursor = conn.cursor()
# Create table for student information
cursor.execute('''CREATE TABLE IF NOT EXISTS students (
studentid INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
subject1 INTEGER,
subject2 INTEGER,
subject3 INTEGER,
subject4 INTEGER,
subject5 INTEGER,
totalmarks INTEGER,
percentage REAL,
grade TEXT)''')
# Input student name and marks for 5 subjects
name = input("Enter student's name: ")
subject1 = int(input("Enter marks for subject 1: "))
subject2 = int(input("Enter marks for subject 2: "))
subject3 = int(input("Enter marks for subject 3: "))
subject4 = int(input("Enter marks for subject 4: "))
subject5 = int(input("Enter marks for subject 5: "))
# Calculate total marks and percentage
totalmarks = subject1 + subject2 + subject3 + subject4 + subject5
percentage = totalmarks / 5
# Determine the grade based on percentage
if percentage >= 80:
grade = 'A'
elif percentage >= 70:
grade = 'B'
elif percentage >= 60:
grade = 'C'
elif percentage >= 40:
grade = 'D'
else:
grade = 'E'
# Insert data into the database
cursor.execute('''INSERT INTO students
(name, subject1, subject2, subject3, subject4, subject5, total_marks, percentage, grade)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
(name, subject1, subject2, subject3, subject4, subject5, total_marks, percentage, grade))
# Commit changes to the database
conn.commit()
# Display the entered data
cursor = conn.execute("Select * from students")
for row in cursor:
print(row)
# Close the database connection
conn.close()
