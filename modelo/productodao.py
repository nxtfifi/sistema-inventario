from modelo.conexion import ConexionBD
from modelo.producto import Producto

class ProductosAct():

    def __init__(self):
        self.conexion = ConexionBD()
        self.producto = Producto()

    def selectProductos(self):
        self.conexion.establecerConexionBD()
        cursor =  self.conexion.conexion.cursor()
        query = "SELECT * FROM producto"
        cursor.execute(query)
        datos= cursor.fetchall()
        cursor.close()
        self.conexion.cerrarConexionBD()
        return datos

    def InsertProducto(self):
        self.conexion.establecerConexionBD()
        sp = "exec [dbo].[sp_insertar_producto] @clave=?, @descripcion=?, @existencia=?, @precio=?"
        param = (self.producto.clave,self.producto.descripcion, self.producto.existencia,self.producto.precio )
        cursor =  self.conexion.conexion.cursor()
        cursor.execute(sp, param)
        cursor.commit()
        self.conexion.cerrarConexionBD()
        print("ok")
    
    def UpdateProducto(self):
        self.conexion.establecerConexionBD()
        sp = "exec [dbo].[sp_actualizar_producto] @id_producto=?,@clave=?, @descripcion=?, @existencia=?, @precio=?"
        param = (self.producto.id_product,self.producto.clave,self.producto.descripcion, self.producto.existencia,self.producto.precio )
        cursor =  self.conexion.conexion.cursor()
        cursor.execute(sp, param)
        cursor.commit()
        self.conexion.cerrarConexionBD()
        print("ok")

    def DeleteProducto(self):
        self.conexion.establecerConexionBD()
        sp = "exec [dbo].[sp_eliminar_producto] @id_producto=?"
        param = (self.producto.id_product, )
        cursor =  self.conexion.conexion.cursor()
        cursor.execute(sp, param)
        cursor.commit()
        self.conexion.cerrarConexionBD()
        print("ok")

    def CountProducto(self):
        self.conexion.establecerConexionBD()
        funcion = "SELECT [dbo].[fn_contar_productos]()"
        cursor =  self.conexion.conexion.cursor()
        cursor.execute(funcion)
        cantidad = cursor.fetchone()
        print(cantidad[0])
        # cursor.commit()
        self.conexion.cerrarConexionBD()
        print("ok")
    
    def buscarProducto(self):
        self.conexion.establecerConexionBD()
        cursor =  self.conexion.conexion.cursor()
        sp = "exec [dbo].[sp_buscar_producto] @clave=?"
        cursor.execute(sp, (self.producto.clave,))
        datos= cursor.fetchall()
        cursor.close()
        self.conexion.cerrarConexionBD()
        return datos


# a = ProductosAct()
# a.InsertProducto()
# a.selectProductos()
# a.UpdateProducto()
# a.DeleteProducto()
# a.CountProducto()