import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1SG23BT004",   
    database="testdb"
)

cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    salary FLOAT,
    department VARCHAR(50)
)
""")

print("Table created successfully")

# Insert 5 records
employees = [
    (1, "Alice", 60000, "HR"),
    (2, "Bob", 45000, "IT"),
    (3, "Charlie", 70000, "Finance"),
    (4, "David", 55000, "IT"),
    (5, "Eve", 40000, "HR")
]

cursor.executemany("INSERT INTO employees VALUES (%s, %s, %s, %s)", employees)
conn.commit()

print("Records inserted successfully")

# Fetch all records
cursor.execute("SELECT * FROM employees")
rows = cursor.fetchall()

print("\nAll Employees:")
for row in rows:
    print(row)

# Close connection
cursor.close()
conn.close()
# Fetch employees with salary greater than 50000
cursor.execute("SELECT * FROM employees WHERE salary > 50000")

print("Employees with salary > 50000:")
results = cursor.fetchall()

for row in results:
    print(row)

update_query = """
UPDATE employees
SET salary = salary + 5000
WHERE name = 'Bob'
"""

cursor.execute(update_query)
conn.commit()

print("Bob's salary updated successfully!")

# Verify update
cursor.execute("SELECT * FROM employees WHERE name = 'Bob'")
print(cursor.fetchone())

delete_query = "DELETE FROM employees WHERE name = 'David'"

cursor.execute(delete_query)
conn.commit()

print("David's record deleted successfully!")

# Verify deletion
cursor.execute("SELECT * FROM employees")
print("Remaining employees:")
for row in cursor.fetchall():
    print(row)