from app.database.connection import get_connection

def get_all_classrooms():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            SELECT
                classroom_id,
                room_number,
                room_type,
                capacity
            FROM classrooms
            ORDER BY classroom_id
        """

        cursor.execute(query)
        classrooms = cursor.fetchall()

        return classrooms

    finally:
        cursor.close()
        connection.close()

def add_classroom(room_number, room_type, capacity):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO classrooms (
                room_number,
                room_type,
                capacity
            )
            VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (room_number, room_type, capacity)
        )

        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def update_classroom(classroom_id, room_number, room_type, capacity):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            UPDATE classrooms
            SET
                room_number = %s,
                room_type = %s,
                capacity = %s
            WHERE classroom_id = %s
        """

        cursor.execute(
            query,
            (room_number, room_type, capacity, classroom_id)
        )

        connection.commit()

        return cursor.rowcount

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def delete_classroom(classroom_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            DELETE FROM classrooms
            WHERE classroom_id = %s
        """

        cursor.execute(query, (classroom_id,))

        connection.commit()

        return cursor.rowcount

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()