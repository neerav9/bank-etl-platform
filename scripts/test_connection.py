from banketl.db import get_connection


connection = get_connection()

print("Successfully connected to PostgreSQL!")

connection.close()

print("Connection closed.")