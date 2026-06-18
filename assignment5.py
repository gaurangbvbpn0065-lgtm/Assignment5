import csv
import sqlite3

# =====================================================
# 1. CREATE CSV ADDRESS BOOK
# =====================================================

print("=" * 50)
print("ADDRESS BOOK CSV")
print("=" * 50)

filename = "address_book.csv"

# Write column headers
with open(filename, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Address", "Mobile", "Email"])

    n = int(input("Enter number of records (2-3): "))

    for i in range(n):
        print(f"\nEnter details for Person {i+1}")

        name = input("Name: ")
        address = input("Address: ")
        mobile = input("Mobile: ")
        email = input("Email: ")

        writer.writerow([name, address, mobile, email])

print("\nCSV file created successfully!")

# Display CSV Data
print("\nStored Records:")
with open(filename, "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# =====================================================
# 2. DATABASE OPERATIONS (SQLite)
# =====================================================

print("\n" + "=" * 50)
print("DATABASE OPERATIONS")
print("=" * 50)

# Create Database
conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# Create Tables

cursor.execute("""
CREATE TABLE IF NOT EXISTS Student(
    StudentID INTEGER PRIMARY KEY,
    Name TEXT,
    Age INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Course(
    CourseID INTEGER PRIMARY KEY,
    CourseName TEXT,
    Fees INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Faculty(
    FacultyID INTEGER PRIMARY KEY,
    FacultyName TEXT,
    Department TEXT
)
""")

# Insert Records

cursor.executemany(
    "INSERT INTO Student VALUES (?, ?, ?)",
    [
        (1, "Amit", 20),
        (2, "Rahul", 21),
        (3, "Priya", 19)
    ]
)

cursor.executemany(
    "INSERT INTO Course VALUES (?, ?, ?)",
    [
        (101, "Python", 15000),
        (102, "Java", 18000),
        (103, "Data Science", 25000)
    ]
)

cursor.executemany(
    "INSERT INTO Faculty VALUES (?, ?, ?)",
    [
        (1, "Dr. Sharma", "Computer"),
        (2, "Dr. Mehta", "AI"),
        (3, "Dr. Gupta", "IT")
    ]
)

conn.commit()

# SELECT Operations

print("\nAll Students:")
for row in cursor.execute("SELECT * FROM Student"):
    print(row)

print("\nStudents with Age > 19:")
for row in cursor.execute("SELECT * FROM Student WHERE Age > 19"):
    print(row)

print("\nCourses with Fees < 20000:")
for row in cursor.execute("SELECT * FROM Course WHERE Fees < 20000"):
    print(row)

# UPDATE Operation

cursor.execute("""
UPDATE Student
SET Age = 22
WHERE StudentID = 2
""")

conn.commit()

print("\nAfter Update:")
for row in cursor.execute("SELECT * FROM Student"):
    print(row)

# DELETE Operation

cursor.execute("""
DELETE FROM Faculty
WHERE FacultyID = 3
""")

conn.commit()

print("\nFaculty Table After Delete:")
for row in cursor.execute("SELECT * FROM Faculty"):
    print(row)

# Close Database

conn.close()

print("\nDatabase operations completed successfully!")