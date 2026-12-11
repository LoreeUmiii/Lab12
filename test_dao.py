from database.dao import DAO

db = DAO()

lista = db.get_all_rotte(1950)
for row in lista:
    print(f"{row}")