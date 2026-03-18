from config.db import get_connection

class MovieService():

    def all_movies(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT top 3 id, cust_name, fecha_creacion
            FROM [Tb_Encuesta_PTM]
        """)

        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "id": row.id,
                "cust_name": row.cust_name,
                "fecha_creacion": row.fecha_creacion
            }
            for row in rows
        ]

    
    def filter_movies(self, id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, cust_name, fecha_creacion
            FROM Tb_Encuesta_PTM
            WHERE id = ?
        """, (id,))

        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                "id": row.id,
                "cust_name": row.cust_name,
                "fecha_creacion": row.fecha_creacion
            }
        return None
    
    def query_movies(self, year):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, cust_name, fecha_creacion
            FROM Tb_Encuesta_PTM
            WHERE fecha_creacion = ?
        """, (year,))

        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "id": row.id,
                "cust_name": row.cust_name,
                "fecha_creacion": row.fecha_creacion
            }
            for row in rows
        ]
    
    def new_movies(self, movie):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO Tb_Encuesta_PTM (cust_name, fecha_creacion)
            VALUES (?, ?)
        """, (movie.cust_name, movie.fecha_creacion))

        conn.commit()
        conn.close()
        return "Ingresado Correctamente"

    def update_movies(self, id, movie):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM Tb_Encuesta_PTM WHERE id = ?", (id,))
        row = cursor.fetchone()

        if not row:
            conn.close()
            return ("El ID NO existe", 400)

        cursor.execute("""
            UPDATE Tb_Encuesta_PTM
            SET cust_name = ?, fecha_creacion = ?
            WHERE id = ?
        """, (movie.cust_name, movie.fecha_creacion, id))

        conn.commit()
        conn.close()
        return ("Actualizado Correctamente", 201)

    def delete_movies(self, id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM Tb_Encuesta_PTM WHERE id = ?", (id,))
        row = cursor.fetchone()

        if not row:
            conn.close()
            return ("El ID NO existe", 400)

        cursor.execute("DELETE FROM Tb_Encuesta_PTM WHERE id = ?", (id,))
        conn.commit()
        conn.close()
        return ("Eliminado Correctamente", 201)
