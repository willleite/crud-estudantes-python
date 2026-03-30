from db import get_connection


def create_student(nome, idade, curso):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO estudantes (nome, idade, curso) VALUES (%s, %s, %s)", (nome, idade, curso))
    conn.commit()
    conn.close()


def get_students():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM estudantes")
    data = cursor.fetchall()
    conn.close()
    return data


def update_student(id, nome, idade, curso):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE estudantes SET nome=%s, idade=%s, curso=%s WHERE id=%s",
                   (nome, idade, curso, id))
    conn.commit()
    conn.close()


def delete_student(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM estudantes WHERE id=%s", (id,))
    conn.commit()
    conn.close()