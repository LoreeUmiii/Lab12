from database.DB_connect import DBConnect
from model.rotta import Rotta


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO

    # Testata nel File test_dao.py
    @staticmethod
    def get_all_rotte(year):

        result = []
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        try:
            query = """SELECT * FROM rotta r 
                    WHERE anno <= %s
                    """
            cursor.execute(query, (year, ))
            for row in cursor:
                rotta = Rotta(**row)
                result.append(rotta)

        except Exception as e:
            print(f"Errore nell'esecuzione della query! ")
        finally:
            cursor.close()
            cnx.close()

        return result
