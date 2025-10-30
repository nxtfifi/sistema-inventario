import sys
from PyQt5 import QtCore, QtGui, QtWidgets, uic
from load.load_ui_principal import Load_ui_Principal

class Load_ui_Login(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ui_login.ui", self)
        self.show()
        self.setFixedSize(550, 550)
        self.setWindowTitle("Login")
        self.setWindowOpacity(1)
        
        self.clickPosition = None
        
        self.login_button.clicked.connect(self.validar_login)
        self.username_input_2.setEchoMode(QtWidgets.QLineEdit.Password)

        
        
    

    def validar_login(self):
        """Validar las credenciales del usuario"""
        usuario = self.username_input.text()
        contrasena = self.username_input_2.text()
        
        if self.verificar_credenciales(usuario, contrasena):
            self.abrir_ventana_principal()
        else:
            self.mostrar_error_login()
    
    def verificar_credenciales(self, usuario, contrasena):
        
        try:
            from modelo.usuariodao import UsuarioDAO
            dao=UsuarioDAO()
            resultado=dao.validar_credenciales(usuario, contrasena)
            if resultado:
                print(f"Login exitoso: {resultado['nombre_completo']}({resultado['rol']})")
                return True
            else:
                print("Credenciales incorrectas")
                return False
        except Exception as e:
            print(f"Error al verificar credenciales: {e}")
            return False
    
    def abrir_ventana_principal(self):
        try:
            self.ventana_principal = Load_ui_Principal()
            self.ventana_principal.show()
            self.close()
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"No se pudo abrir la ventana principal: {e}")
    
    def mostrar_error_login(self):
        QtWidgets.QMessageBox.warning(self, "Error de Login", "Usuario o contraseña incorrectos. \nPor favor, intente de nuevo.")
        
    def mousePressEvent(self, event):
        if event.button() == QtCore.Qt.LeftButton:
            self.clickPosition = event.globalPos()
    
    def mouseMoveEvent(self, event):
        if event.buttons() == QtCore.Qt.LeftButton and self.clickPosition:
            self.move(self.pos() + event.globalPos() - self.clickPosition)
            self.clickPosition = event.globalPos()
            event.accept()