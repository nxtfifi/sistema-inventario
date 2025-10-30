from modelo.conexion import ConexionBD
class Usuario:
    def __init__(self):
        self.id_usuario = None
        self.usuario= ""
        self.contrasena= ""
        self.nombre_completo= ""
        self.rol=""
    
class UsuarioDAO:
    def __init__(self):
        self.conexion = ConexionBD()
        self.usuario= Usuario()
    
    def validar_credenciales(self, usuario, contrasena):
        try:
            self.conexion.establecerConexionBD()
            cursor = self.conexion.conexion.cursor()
            sp="exec [dbo].[sp_validar_usuario] @usuario=?, @contrasena=?"
            cursor.execute(sp, (usuario, contrasena))
            resultado = cursor.fetchone()
            cursor.close()
            if resultado:
                return {
                    "id_usuario": resultado[0],
                    "usuario": resultado[1],
                    "nombre_completo": resultado[2],
                    "rol": resultado[3]
                }
            return None
        except Exception as e:
            print(f"Error al validar credenciales: {e}")
            return None