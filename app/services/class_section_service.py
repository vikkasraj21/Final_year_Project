from app.database.connection import get_connection

def get_all_class_sections():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            SELECT
                cs.section_id,
                cs.department_id,
                d.department_name,
                cs.year_of_study,
                cs.semester,
                cs.section_name,
                cs.student_count
            FROM class_sections cs
            INNER JOIN departments d
                ON cs.department_id = d.department_id
            ORDER BY cs.section_id
        """

        cursor.execute(query)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

def add_class_section(
    department_id,
    year_of_study,
    semester,
    section_name,
    student_count
):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO class_sections (
                department_id,
                year_of_study,
                semester,
                section_name,
                student_count
            )
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            department_id,
            year_of_study,
            semester,
            section_name,
            student_count
        )

        cursor.execute(query, values)
        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def update_class_section(
    section_id,
    department_id,
    year_of_study,
    semester,
    section_name,
    student_count
):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            UPDATE class_sections
            SET department_id = %s,
                year_of_study = %s,
                semester = %s,
                section_name = %s,
                student_count = %s
            WHERE section_id = %s
        """

        values = (
            department_id,
            year_of_study,
            semester,
            section_name,
            student_count,
            section_id
        )

        cursor.execute(query, values)
        connection.commit()

        return cursor.rowcount

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def delete_class_section(section_id):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            DELETE FROM class_sections
            WHERE section_id = %s
        """

        cursor.execute(query, (section_id,))
        connection.commit()

        return cursor.rowcount

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()