import mysql.connector as db_connector
from mysql.connector import Error


def createDB(db_name, host="localhost", user="root", password="Bernice1028"):
    """This function creates a new database and take the following parameters:
    @param: db_name
    @param: host
    @param: user
    @param: password
    """
    # vars
    db_connection = None
    cursor = None
    try:
        # Sets up the connection
        db_connection = db_connector.connect(host=host, user=user, password=password)

        if db_connection.is_connected():
            print("Successfully Connected to MySQL database")

            # Query
            query = """CREATE DATABASE IF NOT EXISTS `%s`"""

            # Create cursor and execute query
            cursor = db_connection.cursor()
            cursor.execute(query, (db_name,))

            print(f"Table {db_name} created!")
    except Error as e:
        print(e)
    finally:
        if cursor is not None:
            cursor.close()
        if db_connection is not None and db_connection.is_connected():
            db_connection.close()


createDB("test_db_1")
createDB(db_name="test_db_1", password="my-password")


import mysql.connector
from mysql.connector import Error

# ---------------------------------------------------
# DATABASE CONNECTION
# ---------------------------------------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Bernice1028",   # <-- change to YOUR password
        database="registrationdb"    # all lowercase
    )

# ---------------------------------------------------
# 1. CREATE TABLE + INSERT INITIAL USERS
# ---------------------------------------------------
def generate_user_table():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Users (
                email    VARCHAR(100) PRIMARY KEY,
                name     VARCHAR(50),
                password VARCHAR(30)
            )
        """)
        connection.commit()
        print("Users table created successfully.")

        insert_query = "INSERT IGNORE INTO Users (email, name, password) VALUES (%s, %s, %s)"
        users = [
            ('ywbaek@perscholas.org',  'young',   'letsgomets'),
            ('mcordon@perscholas.org', 'marcial',  'perscholas'),
            ('mhaseeb@perscholas.org', 'haseeb',   'platform')
        ]
        cursor.executemany(insert_query, users)
        connection.commit()
        print("Initial users inserted successfully.")

    except Error as e:
        print("Error:", e)

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

# ---------------------------------------------------
# 2. GET ALL USERS
# ---------------------------------------------------
def get_all_users():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT email, name, password FROM Users")
        users = cursor.fetchall()

        print("\nAll Users:")
        for email, name, password in users:
            print(f"  Email: {email}, Name: {name}, Password: {password}")

        return users

    except Error as e:
        print("Error:", e)

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

# ---------------------------------------------------
# 3. GET USER BY NAME
# ---------------------------------------------------
def get_user_by_name(name):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT email, password FROM Users WHERE name = %s", (name,))
        user = cursor.fetchone()

        if user:
            print(f"\nUser found: Email: {user[0]}, Password: {user[1]}")
        else:
            print("\nNo user found with that name.")

        return user

    except Error as e:
        print("Error:", e)

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

# ---------------------------------------------------
# 4. VALIDATE USER
# ---------------------------------------------------
def validate_user(email, password):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM Users WHERE email = %s AND password = %s", (email, password))
        user = cursor.fetchone()
        return user is not None

    except Error as e:
        print("Error:", e)
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

# ---------------------------------------------------
# 5. UPDATE USER
# ---------------------------------------------------
def update_user(email, name, password):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "UPDATE Users SET name = %s, password = %s WHERE email = %s",
            (name, password, email)
        )
        connection.commit()

        if cursor.rowcount > 0:
            print("User updated successfully.")
            return True
        else:
            print("No user found with that email.")
            return False

    except Error as e:
        print("Error:", e)
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

# ---------------------------------------------------
# TESTING THE FUNCTIONS
# ---------------------------------------------------
if __name__ == "__main__":
    print("\n--- Generating User Table ---")
    generate_user_table()

    print("\n--- Getting All Users ---")
    get_all_users()

    print("\n--- Getting User by Name (young) ---")
    get_user_by_name("young")

    print("\n--- Validating User Login ---")
    print("Login valid?", validate_user("ywbaek@perscholas.org", "letsgomets"))

    print("\n--- Updating User ---")
    update_user("ywbaek@perscholas.org", "young_updated", "newpass123")

    print("\n--- Users After Update ---")
    get_all_users()

connection = None
try:
    # Connect to the server ONLY (not a specific DB)
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root'
    )

    if connection.is_connected():
        cursor = connection.cursor()
        
        # The SQL command to create the database
        db_name = "RegistrationDB"
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        
        print(f"Database '{db_name}' created successfully!")

except Error as e:
    print(f"Error while connecting to MySQL: {e}")

finally:
    if connection is not None and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")

       
  # 2. GET ALL USERS
# ---------------------------------------------------
def get_all_users():
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT email, name, password FROM Users")
        users = cursor.fetchall()

        print("\nAll Users:")
        for email, name, password in users:
            print(f"Email: {email}, Name: {name}, Password: {password}")

        return users

    except Error as e:
        print("Error:", e)

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()