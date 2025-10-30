#1.- Importar librerias
import sys
from PyQt5 import QtCore
from PyQt5.QtCore import QPropertyAnimation
from PyQt5 import QtCore, QtGui, QtWidgets, uic  
from modelo.productodao import ProductosAct


class Load_ui_productos(QtWidgets.QMainWindow):

    #2.- Cargar archivo .ui
    def __init__(self): 
        super().__init__() 
        
        # Cargar archivo .ui
        uic.loadUi("ui/ui_productos.ui", self)
        
        # Instancia de ProductosAct
        self.productodao = ProductosAct()

        #3.5 Fijar ancho columnas
        #eliminar barra y de titulo - opacidad
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)
        
        #3.- Configurar contenedores
        #Cerrar ventana
        self.boton_salir.clicked.connect(self.volver_principal)
        # mover ventana
        self.frame_superior.mouseMoveEvent = self.mover_ventana
        #menu lateral
        self.boton_menu.clicked.connect(self.mover_menu)
        
        #Fijar ancho columnas
        self.tabla_productos.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        
        #4.- Conectar botones a funciones
        
        #acceder a las paginas
        self.boton_agregar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_agregar))
        self.boton_buscar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_buscar))
        self.boton_actualizar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_actualizar))
        self.boton_eliminar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_eliminar))
        self.boton_consultar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_consultar))
        
        # Botones de acciones
        self.accion_guardar.clicked.connect(self.guardar_producto)
        self.buscar_guardar.clicked.connect(self.buscar_guardar_producto)
        
        self.accion_actualizar.clicked.connect(self.actualizar_producto)
        self.buscar_actualizar.clicked.connect(self.buscar_actualizar_producto)
        
        self.accion_eliminar.clicked.connect(self.eliminar_producto)
        self.buscar_eliminar.clicked.connect(self.buscar_eliminar_producto)
        
        self.accion_limpiar.clicked.connect(self.limpiar_general)
        self.buscar_buscar.clicked.connect(self.buscar_general)
        
        self.boton_refresh.clicked.connect(self.actualizar_tabla)
        
        # Limpiar campos al cambiar de página
        self.boton_actualizar.clicked.connect(self.limpiar)
        self.boton_agregar.clicked.connect(self.limpiar)
        self.boton_consultar.clicked.connect(self.limpiar)
        self.boton_eliminar.clicked.connect(self.limpiar)
        self.boton_buscar.clicked.connect(self.limpiar)
        
        self.show()


    def limpiar(self):
        """Limpiar los datos del producto en memoria"""
        self.productodao.producto.id_product = ""
        self.productodao.producto.clave = ""
        self.productodao.producto.descripcion = ""
        self.productodao.producto.existencia = ""
        self.productodao.producto.precio = ""


    #Operaciones con el modelo de datos            
    def guardar_producto(self):
        """Guardar un nuevo producto"""
        if (self.sku_agregar.text() == "" or 
            self.descripcion_agregar.text() == "" or 
            self.existencia_agregar.text() == "" or 
            self.precio_agregar.text() == ""):
            self.label.setText("Todos los campos son obligatorios")
        else:
            self.productodao.producto.clave = str(self.sku_agregar.text()).upper()
            self.productodao.producto.descripcion = str(self.descripcion_agregar.text()).lower()
            self.productodao.producto.existencia = int(self.existencia_agregar.text())
            self.productodao.producto.precio = float(self.precio_agregar.text())
        
            self.productodao.InsertProducto()
            
            # Limpiar campos
            self.label.setText("Producto añadido exitosamente")
            self.sku_agregar.setText("")
            self.descripcion_agregar.setText("")
            self.existencia_agregar.setText("")
            self.precio_agregar.setText("")


    def buscar_guardar_producto(self):
        """Buscar producto en la página de agregar"""
        self.productodao.producto.clave = str(self.sku_agregar.text()).upper()
        datos = self.productodao.buscarProducto()

        if datos == [] or datos is None:
            self.label.setText("No existe ese producto")
        else:
            data = datos[0]
            self.label.setText("")
            self.productodao.producto.id_product = int(data[0])
            self.sku_agregar.setText(str(data[1]).upper())
            self.descripcion_agregar.setText(str(data[2]).lower())
            self.existencia_agregar.setText(str(data[3]))
            self.precio_agregar.setText(str(data[4]))


    def actualizar_producto(self):
        """Actualizar un producto existente"""
        if (self.sku_actualizar.text() == "" or 
            self.descripcion_actualizar.text() == "" or 
            self.existencia_actualizar.text() == "" or 
            self.precio_actualizar.text() == ""):
            self.label.setText("Todos los campos son obligatorios")
        else:
            self.productodao.producto.clave = str(self.sku_actualizar.text()).upper()
            self.productodao.producto.descripcion = str(self.descripcion_actualizar.text()).lower()
            self.productodao.producto.existencia = int(self.existencia_actualizar.text())
            self.productodao.producto.precio = float(self.precio_actualizar.text())
            
            self.productodao.UpdateProducto()
            
            self.label.setText("Producto actualizado exitosamente")
            self.sku_actualizar.setText("")
            self.descripcion_actualizar.setText("")
            self.existencia_actualizar.setText("")
            self.precio_actualizar.setText("")


    def buscar_actualizar_producto(self):
        """Buscar producto en la página de actualizar"""
        self.productodao.producto.clave = str(self.sku_actualizar.text()).upper()
        datos = self.productodao.buscarProducto()

        if datos == [] or datos is None:
            self.label.setText("No existe ese producto")
        else:
            data = datos[0]
            self.label.setText("")
            self.productodao.producto.id_product = int(data[0])
            self.sku_actualizar.setText(str(data[1]).upper())
            self.descripcion_actualizar.setText(str(data[2]).lower())
            self.existencia_actualizar.setText(str(data[3]))
            self.precio_actualizar.setText(str(data[4]))


    def eliminar_producto(self):
        """Eliminar un producto"""
        if (self.sku_eliminar.text() == "" or 
            self.descripcion_eliminar.text() == "" or 
            self.existencia_eliminar.text() == "" or 
            self.precio_eliminar.text() == ""):
            self.label.setText("Todos los campos son obligatorios")
        else:
            self.productodao.DeleteProducto()
            
            self.label.setText("Producto eliminado exitosamente")
            self.sku_eliminar.setText("")
            self.descripcion_eliminar.setText("")
            self.existencia_eliminar.setText("")
            self.precio_eliminar.setText("")


    def buscar_eliminar_producto(self):
        """Buscar producto en la página de eliminar"""
        self.productodao.producto.clave = str(self.sku_eliminar.text()).upper()
        datos = self.productodao.buscarProducto()

        if datos == [] or datos is None:
            self.label.setText("No existe ese producto")
        else:
            data = datos[0]
            self.label.setText("")
            self.productodao.producto.id_product = int(data[0])
            self.sku_eliminar.setText(str(data[1]))
            self.descripcion_eliminar.setText(str(data[2]))
            self.existencia_eliminar.setText(str(data[3]))
            self.precio_eliminar.setText(str(data[4]))


    def buscar_general(self):
        """Buscar producto en la página de buscar"""
        self.productodao.producto.clave = str(self.sku_buscar.text()).upper()
        datos = self.productodao.buscarProducto()

        if datos == [] or datos is None:
            self.label.setText("No existe ese producto")
        else:
            data = datos[0]
            self.label.setText("")
            self.productodao.producto.id_product = int(data[0])
            self.sku_buscar.setText(str(data[1]))
            self.descripcion_buscar.setText(str(data[2]))
            self.existencia_buscar.setText(str(data[3]))
            self.precio_buscar.setText(str(data[4]))


    def limpiar_general(self):
        """Limpiar campos de la página de buscar"""
        self.sku_buscar.setText("")
        self.descripcion_buscar.setText("")
        self.existencia_buscar.setText("")
        self.precio_buscar.setText("")


    def actualizar_tabla(self):
        """Actualizar la tabla de productos con los datos de la BD"""
        datos = self.productodao.selectProductos()
        
        if datos is None:
            datos = []
            
        self.tabla_productos.setRowCount(len(datos))
        fila = 0
        
        for item in datos:
            self.tabla_productos.setItem(fila, 0, QtWidgets.QTableWidgetItem(str(item[1])))  # SKU
            self.tabla_productos.setItem(fila, 1, QtWidgets.QTableWidgetItem(str(item[2])))  # Descripción
            self.tabla_productos.setItem(fila, 2, QtWidgets.QTableWidgetItem(str(item[3])))  # Existencia
            self.tabla_productos.setItem(fila, 3, QtWidgets.QTableWidgetItem(str(item[4])))  # Precio
            fila += 1


    ## mover ventana
    def mousePressEvent(self, event):
        self.clickPosition = event.globalPos()
        
    def mover_ventana(self, event):
        if self.isMaximized() == False:			
            if event.buttons() == QtCore.Qt.LeftButton:
                self.move(self.pos() + event.globalPos() - self.clickPosition)
                self.clickPosition = event.globalPos()
                event.accept()

        if event.globalPos().y() <= 20:
            self.showMaximized()
        else:
            self.showNormal()

    
    #7.- Mover menú
    def mover_menu(self):
        if True:			
            width = self.frame_lateral.width()
            widthb = self.boton_menu.width()
            normal = 0
            if width == 0:
                extender = 200
                self.boton_menu.setText("Menú")
            else:
                extender = normal
                self.boton_menu.setText("")
                
            self.animacion = QPropertyAnimation(self.frame_lateral, b'minimumWidth')
            self.animacion.setDuration(300)
            self.animacion.setStartValue(width)
            self.animacion.setEndValue(extender)
            self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacion.start()
            
            self.animacionb = QPropertyAnimation(self.boton_menu, b'minimumWidth')
            self.animacionb.setStartValue(width)
            self.animacionb.setEndValue(extender)
            self.animacionb.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacionb.start()
            
    def volver_principal(self):
        """Volver a la ventana principal"""
        from load.load_ui_principal import Load_ui_Principal
        self.ventana_principal = Load_ui_Principal()
        self.ventana_principal.show()
        self.close()