from db import get_conn


def create_table():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    age INTEGER NOT NULL
                )
            """)

    print("Table created successfully!")


def add_student(name, age):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO students (name, age) VALUES (%s, %s) RETURNING id",
                (name, age)
            )

            student_id = cur.fetchone()[0]

    print(f"Student added successfully! ID: {student_id}")


def get_students():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, age FROM students ORDER BY id")

            students = cur.fetchall()

    print("\nAll Students:")

    for student in students:
        print(student)


# Run the program
create_table()

add_student("Dilip", 22)
add_student("Rahul", 21)

get_students()