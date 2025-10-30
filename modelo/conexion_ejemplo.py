import pyodbc

class ConexionBD:
    def __init__(self):
        self.conexion = None
    
    def establecerConexionBD(self):
        try:
            self.conexion = pyodbc.connect(
                'DRIVER={SQL Server};'
                'SERVER=TU_SERVIDOR;'  # ← Cambiar
                'DATABASE=TU_BASE_DE_DATOS;'  # ← Cambiar
                'UID=TU_USUARIO;'  # ← Cambiar
                'PWD=TU_CONTRASEÑA;'  # ← Cambiar
                'Trusted_Connection=no;'
            )
            print("Conexion exitosa")
        except Exception as e:
            print(f"Error en la conexion: {e}")
    
    def cerrarConexionBD(self):
        if self.conexion:
            self.conexion.close()