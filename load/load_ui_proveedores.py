#1.- Importar librerías
import sys
from PyQt5 import QtCore
from PyQt5.QtCore import QPropertyAnimation
from PyQt5 import QtCore, QtGui, QtWidgets, uic  
from modelo.proveedordao import ProveedorDAO


class Load_ui_proveedores(QtWidgets.QMainWindow):

    #2.- Cargar archivo .ui
    def __init__(self): 
        super().__init__() 
        
        # Cargar archivo .ui
        uic.loadUi("ui/ui_proveedores.ui", self)
        
        # Instancia de ProveedorDAO
        self.proveedordao = ProveedorDAO()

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
        self.accion_guardar.clicked.connect(self.guardar_proveedor)
        self.buscar_guardar.clicked.connect(self.buscar_guardar_proveedor)
        
        self.accion_actualizar.clicked.connect(self.actualizar_proveedor)
        self.buscar_actualizar.clicked.connect(self.buscar_actualizar_proveedor)
        
        self.accion_eliminar.clicked.connect(self.eliminar_proveedor)
        self.buscar_eliminar.clicked.connect(self.buscar_eliminar_proveedor)
        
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
        """Limpiar los datos del proveedor en memoria"""
        self.proveedordao.proveedor.id_proveedor = ""
        self.proveedordao.proveedor.nombre = ""
        self.proveedordao.proveedor.telefono = ""
        self.proveedordao.proveedor.direccion = ""


    #Operaciones con el modelo de datos            
    def guardar_proveedor(self):
        """Guardar un nuevo proveedor"""
        if (self.sku_agregar.text() == "" or 
            self.descripcion_agregar.text() == "" or 
            self.existencia_agregar.text() == ""):
            self.label.setText("Todos los campos son obligatorios")
        else:
            self.proveedordao.proveedor.nombre = str(self.sku_agregar.text()).upper()
            self.proveedordao.proveedor.telefono = str(self.descripcion_agregar.text())
            self.proveedordao.proveedor.direccion = str(self.existencia_agregar.text())
        
            self.proveedordao.InsertProveedor()
            
            # Limpiar campos
            self.label.setText("Proveedor añadido exitosamente")
            self.sku_agregar.setText("")
            self.descripcion_agregar.setText("")
            self.existencia_agregar.setText("")


    def buscar_guardar_proveedor(self):
        """Buscar proveedor en la página de agregar"""
        self.proveedordao.proveedor.nombre = str(self.sku_agregar.text()).upper()
        datos = self.proveedordao.buscarProveedor()

        if datos == [] or datos is None:
            self.label.setText("No existe ese proveedor")
        else:
            data = datos[0]
            self.label.setText("")
            self.proveedordao.proveedor.id_proveedor = int(data[0])
            self.sku_agregar.setText(str(data[1]).upper())
            self.descripcion_agregar.setText(str(data[2]))
            self.existencia_agregar.setText(str(data[3]))


    def actualizar_proveedor(self):
        """Actualizar un proveedor existente"""
        if (self.sku_actualizar.text() == "" or 
            self.descripcion_actualizar.text() == "" or 
            self.existencia_actualizar.text() == ""):
            self.label.setText("Todos los campos son obligatorios")
        else:
            self.proveedordao.proveedor.nombre = str(self.sku_actualizar.text()).upper()
            self.proveedordao.proveedor.telefono = str(self.descripcion_actualizar.text())
            self.proveedordao.proveedor.direccion = str(self.existencia_actualizar.text())
            
            self.proveedordao.UpdateProveedor()
            
            self.label.setText("Proveedor actualizado exitosamente")
            self.sku_actualizar.setText("")
            self.descripcion_actualizar.setText("")
            self.existencia_actualizar.setText("")


    def buscar_actualizar_proveedor(self):
        """Buscar proveedor en la página de actualizar"""
        self.proveedordao.proveedor.nombre = str(self.sku_actualizar.text()).upper()
        datos = self.proveedordao.buscarProveedor()

        if datos == [] or datos is None:
            self.label.setText("No existe ese proveedor")
        else:
            data = datos[0]
            self.label.setText("")
            self.proveedordao.proveedor.id_proveedor = int(data[0])
            self.sku_actualizar.setText(str(data[1]).upper())
            self.descripcion_actualizar.setText(str(data[2]))
            self.existencia_actualizar.setText(str(data[3]))


    def eliminar_proveedor(self):
        """Eliminar un proveedor"""
        if (self.sku_eliminar.text() == "" or 
            self.descripcion_eliminar.text() == "" or 
            self.existencia_eliminar.text() == ""):
            self.label.setText("Todos los campos son obligatorios")
        else:
            self.proveedordao.DeleteProveedor()
            
            self.label.setText("Proveedor eliminado exitosamente")
            self.sku_eliminar.setText("")
            self.descripcion_eliminar.setText("")
            self.existencia_eliminar.setText("")


    def buscar_eliminar_proveedor(self):
        """Buscar proveedor en la página de eliminar"""
        self.proveedordao.proveedor.nombre = str(self.sku_eliminar.text()).upper()
        datos = self.proveedordao.buscarProveedor()

        if datos == [] or datos is None:
            self.label.setText("No existe ese proveedor")
        else:
            data = datos[0]
            self.label.setText("")
            self.proveedordao.proveedor.id_proveedor = int(data[0])
            self.sku_eliminar.setText(str(data[1]))
            self.descripcion_eliminar.setText(str(data[2]))
            self.existencia_eliminar.setText(str(data[3]))


    def buscar_general(self):
        """Buscar proveedor en la página de buscar"""
        self.proveedordao.proveedor.nombre = str(self.sku_buscar.text()).upper()
        datos = self.proveedordao.buscarProveedor()

        if datos == [] or datos is None:
            self.label.setText("No existe ese proveedor")
        else:
            data = datos[0]
            self.label.setText("")
            self.proveedordao.proveedor.id_proveedor = int(data[0])
            self.sku_buscar.setText(str(data[1]))
            self.descripcion_buscar.setText(str(data[2]))
            self.existencia_buscar.setText(str(data[3]))


    def limpiar_general(self):
        """Limpiar campos de la página de buscar"""
        self.sku_buscar.setText("")
        self.descripcion_buscar.setText("")
        self.existencia_buscar.setText("")


    def actualizar_tabla(self):
        """Actualizar la tabla de proveedores con los datos de la BD"""
        datos = self.proveedordao.selectProveedores()
        
        if datos is None:
            datos = []
            
        self.tabla_productos.setRowCount(len(datos))
        fila = 0
        
        for item in datos:
            self.tabla_productos.setItem(fila, 0, QtWidgets.QTableWidgetItem(str(item[1])))  # Nombre
            self.tabla_productos.setItem(fila, 1, QtWidgets.QTableWidgetItem(str(item[2])))  # Teléfono
            self.tabla_productos.setItem(fila, 2, QtWidgets.QTableWidgetItem(str(item[3])))  # Dirección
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