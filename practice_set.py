'''SECTION A: MCQs 
 
1. What will be the output? 
   x = [1,2,3]    print(x * 2) 
a)	[1,2,3,1,2,3] 
b)	Error 
c)	[2,4,6] 
d)	None 
 
2. What is the output? 
   print(bool("")) 
a)	True 
b)	False 
c)	Error 
d)	None 
 
3. Which is mutable? 
a)	tuple 
b)	string 
c)	list 
d)	int 
 
4. What will be output?    print(10 == 10.0) 
a)	True 
b)	False 
 
SECTION B: Output Prediction 
 
5.     a = [1,2,3]    b = a 
   b.append(4)    print(a) 
 
6. 
   def func(x=[]): 
       x.append(1)        return x 
 
   print(func())    print(func()) 
 
7. 
   for i in range(5): 
       if i == 3:            break        print(i) 
 
8.	   try:        print(10/0)    except: 
       print("Error")    finally: 
       print("Done") 
 
SECTION C: Coding Questions 
 
9.	Write a program to: 
-	Take input string 
-	Count vowels and consonants 
 
10. Write a program to: 
-	Read a file 
-	Count number of lines, words and characters 
 
11. Write a program: 
-	Create a class BankAccount 
-	Methods: deposit, withdraw, check balance 
 
12. Write a program: 
-	Accept list of numbers 
-	Remove duplicates 
-	Sort it without using sort() 
 
13. Write a program using lambda + map + filter: 
   - Square only even numbers from list 
 
SECTION D: Advanced / Thinking 
 
 
16. Write a program: 
-	Simulate login system 
-	Use file to store username/password 
 
17. Exception Handling: 
-	Create custom exception "InvalidAgeError" 
-	Raise error if age < 18 
 
SECTION E: GUI + Database Based 
 
18. Create a Tkinter form: 
-	Name input 
-	Submit button 
-	Show entered name 
 
19. Python + SQL: 
-	Connect database 
-	Create table Student 
-	Insert 3 records 
-	Fetch and display all 
 
20. Build mini project: 
   STUDENT MANAGEMENT SYSTEM 
   Features: 
-	Add student 
-	View student 
-	Delete student 
-	Store data in file or database 
'''
                                                   # ANSWERS
#Q1     (iv)none


#Q2     (ii)False


#Q3     (iii)list


#Q4     (i)True


#Q5      [1, 2, 3, 4]


#Q6      [1]
#        [1, 1]


#Q7      0
#        1
#        2   

 
#Q8      Error
#        Done


#Q9
# s = input("Enter string: ")
# vowels = "aeiouAEIOU"
# v_count = sum(1 for c in s if c in vowels)
# c_count = sum(1 for c in s if c.isalpha() and c not in vowels)
# print("Vowels:", v_count)
# print("Consonants:", c_count)


#Q10
# filename = input("Enter filename: ")
# with open(filename, 'r') as f:
#     text = f.read()
# lines = text.splitlines()
# words = text.split()
# print("Lines:", len(lines))
# print("Words:", len(words))
# print("Characters:", len(text))

#Q11
# class BankAccount:
#     def __init__(self, initial_balance=0):
#         self.balance = initial_balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print(f"Successfully deposited ${amount}.")
#         else:
#             print("Deposit amount must be positive.")

#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient funds.")
#         elif amount <= 0:
#             print("Withdrawal amount must be positive.")
#         else:
#             self.balance -= amount
#             print(f"Successfully withdrew ${amount}.")

#     def check_balance(self):
#         print(f"Your current balance is: ${self.balance}")

# my_account = BankAccount(100)
# my_account.check_balance()
# my_account.deposit(50)
# my_account.withdraw(30)
# my_account.check_balance()

            
            
#Q12
# nums = [4, 2, 9, 2, 1, 4, 7, 3]

# unique_nums = []
# for n in nums:
#     if n not in unique_nums:
#         unique_nums.append(n)

# n = len(unique_nums)
# for i in range(n):
#     for j in range(0, n - i - 1):
#         if unique_nums[j] > unique_nums[j + 1]:
#             unique_nums[j], unique_nums[j + 1] = unique_nums[j + 1], unique_nums[j]

# print(unique_nums)


#Q13
# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even_squares = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, nums)))
# print(even_squares)


#Q16
# import tkinter as tk

# def show_name():
#     entered_name = name_entry.get()
#     result_label.config(text=f"Hello, {entered_name}!")

# root = tk.Tk()
# root.title("Name Form")
# root.geometry("300x200")
# root.configure(bg="lightblue")

# tk.Label(root, text="Enter Name:", bg="lightblue").pack(pady=5)

# name_entry = tk.Entry(root)
# name_entry.pack(pady=5)

# submit_btn = tk.Button(root, text="Submit", command=show_name)
# submit_btn.pack(pady=10)

# result_label = tk.Label(root, text="", bg="lightblue", font=("Arial", 12, "bold"))
# result_label.pack(pady=5)

# root.mainloop()


#Q17
class InvalidAgeError(Exception):
    """Custom exception for invalid age"""
    pass

def validate_age(age):
    """Validate age and raise InvalidAgeError if age < 18"""
    if age < 18:
        raise InvalidAgeError("Age must be at least 18 years old")
    return f"Access granted! You are {age} years old"
try:
    print(validate_age(25))  # Valid age
except InvalidAgeError as e:
    print(f"Error: {e}")

try:
    print(validate_age(15))  # Invalid age - will raise exception
except InvalidAgeError as e:
    print(f"Error: {e}")


# Q18
import tkinter as tk
from tkinter import messagebox

def show_name():
    """Display the entered name"""
    entered_name = name_entry.get()
    if entered_name.strip():  # Check if name is not empty
        result_label.config(text=f"Hello, {entered_name}!", fg="green")
        messagebox.showinfo("Success", f"Welcome, {entered_name}!")
    else:
        messagebox.showerror("Error", "Please enter a name")

# Create main window
root = tk.Tk()
root.title("Name Input Form")
root.geometry("400x250")
root.configure(bg="lightblue")

# Title label
title_label = tk.Label(root, text="Enter Your Name", bg="lightblue", 
                       font=("Arial", 14, "bold"))
title_label.pack(pady=10)

# Name input field
tk.Label(root, text="Name:", bg="lightblue", font=("Arial", 10)).pack(pady=5)
name_entry = tk.Entry(root, font=("Arial", 11), width=25)
name_entry.pack(pady=5)

# Submit button
submit_btn = tk.Button(root, text="Submit", command=show_name, 
                       bg="lightgreen", font=("Arial", 10, "bold"))
submit_btn.pack(pady=10)

# Result label
result_label = tk.Label(root, text="", bg="lightblue", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

# Clear button
def clear_form():
    name_entry.delete(0, tk.END)
    result_label.config(text="")

clear_btn = tk.Button(root, text="Clear", command=clear_form, 
                      bg="lightcoral", font=("Arial", 10))
clear_btn.pack(pady=5)

root.mainloop()


# Q19
import sqlite3

# Connect to database (creates if it doesn't exist)
conn = sqlite3.connect('student_database.db')
cursor = conn.cursor()

# Create table Student
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Student (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        gpa REAL NOT NULL
    )
''')

# Insert 3 sample records
students = [
    ('Alice Johnson', 20, 3.8),
    ('Bob Smith', 21, 3.6),
    ('Carol Williams', 19, 3.9)
]

cursor.executemany('''
    INSERT INTO Student (name, age, gpa) VALUES (?, ?, ?)
''', students)

# Commit the changes
conn.commit()

# Fetch and display all records
print("=" * 60)
print("STUDENT DATABASE - All Records")
print("=" * 60)

cursor.execute('SELECT * FROM Student')
records = cursor.fetchall()

for record in records:
    print(f"ID: {record[0]}, Name: {record[1]}, Age: {record[2]}, GPA: {record[3]}")

print("=" * 60)
print(f"Total Students: {len(records)}")
print("=" * 60)

# Close the connection
conn.close()


# Q20 - STUDENT MANAGEMENT SYSTEM
import sqlite3
import os

class StudentManagementSystem:
    """Complete Student Management System with Database"""
    
    def __init__(self, db_name='students.db'):
        self.db_name = db_name
        self.init_database()
    
    def init_database(self):
        """Initialize database and create table if it doesn't exist"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                roll_no TEXT UNIQUE NOT NULL,
                age INTEGER NOT NULL,
                email TEXT,
                gpa REAL
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_student(self, name, roll_no, age, email, gpa):
        """Add a new student to the database"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO students (name, roll_no, age, email, gpa) 
                VALUES (?, ?, ?, ?, ?)
            ''', (name, roll_no, age, email, gpa))
            
            conn.commit()
            conn.close()
            return True, "✓ Student added successfully!"
        
        except sqlite3.IntegrityError:
            return False, "✗ Error: Roll number already exists!"
        except Exception as e:
            return False, f"✗ Error: {str(e)}"
    
    def view_all_students(self):
        """View all students from the database"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM students')
            records = cursor.fetchall()
            conn.close()
            
            return records
        
        except Exception as e:
            return []
    
    def search_student(self, roll_no):
        """Search for a specific student by roll number"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM students WHERE roll_no = ?', (roll_no,))
            record = cursor.fetchone()
            conn.close()
            
            return record
        
        except Exception as e:
            return None
    
    def delete_student(self, roll_no):
        """Delete a student by roll number"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM students WHERE roll_no = ?', (roll_no,))
            
            if cursor.rowcount > 0:
                conn.commit()
                conn.close()
                return True, "✓ Student deleted successfully!"
            else:
                conn.close()
                return False, "✗ Student not found!"
        
        except Exception as e:
            return False, f"✗ Error: {str(e)}"
    
    def update_student(self, roll_no, name=None, age=None, email=None, gpa=None):
        """Update student information"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            updates = []
            values = []
            
            if name:
                updates.append("name = ?")
                values.append(name)
            if age:
                updates.append("age = ?")
                values.append(age)
            if email:
                updates.append("email = ?")
                values.append(email)
            if gpa:
                updates.append("gpa = ?")
                values.append(gpa)
            
            if not updates:
                return False, "✗ No fields to update!"
            
            values.append(roll_no)
            query = f"UPDATE students SET {', '.join(updates)} WHERE roll_no = ?"
            
            cursor.execute(query, values)
            conn.commit()
            conn.close()
            
            return True, "✓ Student updated successfully!"
        
        except Exception as e:
            return False, f"✗ Error: {str(e)}"
    
    def display_menu(self):
        """Display the menu"""
        print("\n" + "=" * 60)
        print(" " * 15 + "STUDENT MANAGEMENT SYSTEM")
        print("=" * 60)
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student (by Roll No)")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("=" * 60)
    
    def run(self):
        """Run the Student Management System"""
        print("\n✓ Student Management System initialized!")
        
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == '1':  # Add Student
                print("\n--- Add New Student ---")
                name = input("Enter name: ").strip()
                roll_no = input("Enter roll number: ").strip()
                try:
                    age = int(input("Enter age: ").strip())
                    email = input("Enter email: ").strip()
                    gpa = float(input("Enter GPA: ").strip())
                    
                    success, msg = self.add_student(name, roll_no, age, email, gpa)
                    print(msg)
                except ValueError:
                    print("✗ Invalid input! Age must be integer, GPA must be float.")
            
            elif choice == '2':  # View All Students
                print("\n--- All Students ---")
                records = self.view_all_students()
                
                if records:
                    print(f"\n{'ID':<3} {'Name':<15} {'Roll No':<10} {'Age':<5} {'Email':<20} {'GPA':<6}")
                    print("-" * 60)
                    for record in records:
                        print(f"{record[0]:<3} {record[1]:<15} {record[2]:<10} {record[3]:<5} {record[4]:<20} {record[5]:<6}")
                else:
                    print("✗ No students found in database.")
            
            elif choice == '3':  # Search Student
                print("\n--- Search Student ---")
                roll_no = input("Enter roll number: ").strip()
                record = self.search_student(roll_no)
                
                if record:
                    print(f"\nID: {record[0]}")
                    print(f"Name: {record[1]}")
                    print(f"Roll No: {record[2]}")
                    print(f"Age: {record[3]}")
                    print(f"Email: {record[4]}")
                    print(f"GPA: {record[5]}")
                else:
                    print("✗ Student not found!")
            
            elif choice == '4':  # Update Student
                print("\n--- Update Student ---")
                roll_no = input("Enter roll number: ").strip()
                
                if self.search_student(roll_no):
                    print("\nLeave blank to keep current value.")
                    name = input("Enter new name (or press Enter to skip): ").strip() or None
                    try:
                        age_input = input("Enter new age (or press Enter to skip): ").strip()
                        age = int(age_input) if age_input else None
                    except ValueError:
                        age = None
                    
                    email = input("Enter new email (or press Enter to skip): ").strip() or None
                    
                    try:
                        gpa_input = input("Enter new GPA (or press Enter to skip): ").strip()
                        gpa = float(gpa_input) if gpa_input else None
                    except ValueError:
                        gpa = None
                    
                    success, msg = self.update_student(roll_no, name, age, email, gpa)
                    print(msg)
                else:
                    print("✗ Student not found!")
            
            elif choice == '5':  # Delete Student
                print("\n--- Delete Student ---")
                roll_no = input("Enter roll number to delete: ").strip()
                confirm = input("Are you sure? (y/n): ").strip().lower()
                
                if confirm == 'y':
                    success, msg = self.delete_student(roll_no)
                    print(msg)
                else:
                    print("✓ Deletion cancelled.")
            
            elif choice == '6':  # Exit
                print("\n✓ Thank you for using Student Management System!")
                print("Goodbye!")
                break
            
            else:
                print("✗ Invalid choice! Please enter 1-6.")
if __name__ == "__main__":
    sms = StudentManagementSystem()
    sms.run()
