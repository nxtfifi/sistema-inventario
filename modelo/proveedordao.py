from modelo.conexion import ConexionBD
from modelo.proveedor import Proveedor


class ProveedorDAO:
    """Data Access Object para operaciones de proveedores"""
    
    def __init__(self):
        self.conexion = ConexionBD()
        self.proveedor = Proveedor()
    
    
    def selectProveedores(self):
        """Obtener todos los proveedores"""
        try:
            self.conexion.establecerConexionBD()
            cursor = self.conexion.conexion.cursor()
            
            # Ejecutar procedimiento almacenado
            sp = "exec [dbo].[sp_listar_proveedor]"
            cursor.execute(sp)
            datos = cursor.fetchall()
            
            cursor.close()
            self.conexion.cerrarConexionBD()
            return datos
            
        except Exception as e:
            print(f"Error al listar proveedores: {e}")
            return []
    
    
    def InsertProveedor(self):
        """Insertar un nuevo proveedor"""
        try:
            self.conexion.establecerConexionBD()
            sp = "exec [dbo].[sp_insertar_proveedor] @nombre=?, @telefono=?, @direccion=?"
            param = (
                self.proveedor.nombre,
                self.proveedor.telefono,
                self.proveedor.direccion
            )
            cursor = self.conexion.conexion.cursor()
            cursor.execute(sp, param)
            cursor.commit()
            self.conexion.cerrarConexionBD()
            print("Proveedor insertado correctamente")
            
        except Exception as e:
            print(f"Error al insertar proveedor: {e}")
    
    
    def UpdateProveedor(self):
        """Actualizar un proveedor existente"""
        try:
            self.conexion.establecerConexionBD()
            sp = "exec [dbo].[sp_actualizar_proveedor] @id_proveedor=?, @nombre=?, @telefono=?, @direccion=?"
            param = (
                self.proveedor.id_proveedor,
                self.proveedor.nombre,
                self.proveedor.telefono,
                self.proveedor.direccion
            )
            cursor = self.conexion.conexion.cursor()
            cursor.execute(sp, param)
            cursor.commit()
            self.conexion.cerrarConexionBD()
            print("Proveedor actualizado correctamente")
            
        except Exception as e:
            print(f"Error al actualizar proveedor: {e}")
    
    
    def DeleteProveedor(self):
        """Eliminar un proveedor"""
        try:
            self.conexion.establecerConexionBD()
            sp = "exec [dbo].[sp_eliminar_proveedor] @id_proveedor=?"
            param = (self.proveedor.id_proveedor,)
            cursor = self.conexion.conexion.cursor()
            cursor.execute(sp, param)
            cursor.commit()
            self.conexion.cerrarConexionBD()
            print("Proveedor eliminado correctamente")
            
        except Exception as e:
            print(f"Error al eliminar proveedor: {e}")
    
    
    def buscarProveedor(self):
        """Buscar un proveedor por nombre"""
        try:
            self.conexion.establecerConexionBD()
            cursor = self.conexion.conexion.cursor()
            
            sp = "exec [dbo].[sp_buscar_proveedor] @nombre=?"
            cursor.execute(sp, (self.proveedor.nombre,))
            datos = cursor.fetchall()
            
            cursor.close()
            self.conexion.cerrarConexionBD()
            return datos
            
        except Exception as e:
            print(f"Error al buscar proveedor: {e}")
            return []