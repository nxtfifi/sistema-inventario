import pyodbc
class ConexionBD:
    def __init__(self):
        self.conexion=''
    
    def establecerConexionBD(self):
        try:
            self.conexion= pyodbc.connect(
                'DRIVER={ODBC Driver 17 for SQL Server};'
                'SERVER=Wats;'
                'DATABASE=bdsistema;'
                'Trusted_Connection=yes;'
            )
            print("Conexion exitosa")
        except Exception as ex:
            print("Error al conectar a la base de datos: " + str(ex))
    def cerrarConexionBD(self):
        self.conexion.close()
        
