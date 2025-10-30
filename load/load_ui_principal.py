import sys
from PyQt5 import QtCore, QtGui, QtWidgets, uic


class Load_ui_Principal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ui_principal.ui", self)
        self.show()
        self.setFixedSize(500, 500)
        self.setWindowTitle("Ventana Principal")
        self.setWindowOpacity(1)
        self.actionProductos.triggered.connect(self.abrir_catalogo_productos)
        self.actionProveedores.triggered.connect(self.abrir_catalogo_proveedores)
        self.actionCerrar_sesi_n.triggered.connect(self.cerrar_sesion)
        
    def abrir_catalogo_productos(self):
        print("click en productos")
        from load.load_ui_productos import Load_ui_productos
        self.ventana_productos = Load_ui_productos()
        self.ventana_productos.show()
        self.close()
    
    def abrir_catalogo_proveedores(self):
        print("click en proveedores")
        from load.load_ui_proveedores import Load_ui_proveedores
        self.ventana_proveedores = Load_ui_proveedores()
        self.ventana_proveedores.show()
        self.close()
    
    def cerrar_sesion(self):
        from load.load_ui_login import Load_ui_Login
        self.ventana_login = Load_ui_Login()
        self.ventana_login.show()
        self.close()