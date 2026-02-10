import socket
import os
import sys
import subprocess
from PyQt5.QtGui import QKeySequence
from PyQt5.QtCore import QLine, Qt
from PyQt5.QtWidgets import QApplication, QCheckBox, QDialog, QDoubleSpinBox, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton, QShortcut, QSpinBox, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
import json
def cerrPort(messa):
    HOST = '127.0.0.1'
    PORT = 7002 
    ADDR = (HOST, PORT)
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(ADDR)
    client.send(str.encode(messa)) 
class select_control(QDialog):
    def __init__(self) :
        super().__init__()
        self.setWindowTitle("select ctrl")        
        self.resize(100,100)
        self.setStyleSheet("""
        
        QWidget {
            background-color: #2b2b2b;
            color: #f0f0f0;
            font-family: Consolas, monospace;
            font-size: 14px;
        }
        QTableWidget {
            gridline-color: #444;
            background-color: #3c3c3c;
            alternate-background-color: #2b2b2b;
            selection-background-color: #007acc;
            selection-color: #ffffff;
        }
        QHeaderView::section {
            background-color: #444;
            color: #f0f0f0;
            padding: 4px;
            border: 1px solid #555;
        }
        QPushButton {
            background-color: #007acc;
            color: #ffffff;
            border-radius: 4px;
            padding: 6px;
        }
        QPushButton:hover {
            background-color: #005f99;
        b}
        """)
        main_layout = QVBoxLayout()
        self.ctrl_label = QLabel("select ctrl")
        main_layout.addWidget(self.ctrl_label)
        self.setLayout(main_layout)
        self.set_atajo("w", self.close) 
        self.set_atajo("U", self.sel_jaw) 
        self.set_atajo("M", self.sel_corner) 
        self.set_atajo("B", self.sel_head) 
        self.set_atajo("K", self.sel_up_eye) 
        self.set_atajo("P", self.sel_down_eye) 
        self.set_atajo("O", self.sel_brow) 
 
    def sel_up_eye(self): 
        try:
            self.itemsMul = ["show_ctrl","show_up_eye"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("up eye")
        except:
                print("no se pudo enviar el mensaje") 

    def sel_down_eye(self): 
        try:
            self.itemsMul = ["show_ctrl","show_down_eye"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("down eye")
        except:
                print("no se pudo enviar el mensaje")
                
    def sel_brow(self): 
        try:
            self.itemsMul = ["show_ctrl","show_brow"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("brow eye")
        except:
                print("no se pudo enviar el mensaje")
    def sel_head(self): 
        try:
            self.itemsMul = ["show_ctrl","show_head"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("select head")
        except:
                print("no se pudo enviar el mensaje") 

 
    def sel_corner(self): 
        try:
            self.itemsMul = ["show_ctrl","show_corner"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("select corner")
        except:
                print("no se pudo enviar el mensaje") 
    def sel_jaw(self):       
        try:
            self.itemsMul = ["show_ctrl","show_jaw"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("select jaw")
        except:
            print("no se pudo enviar el mensaje") 
    def set_atajo(self,key , evento): 

        self.shot_cut = QShortcut(QKeySequence(key),self)  
        self.shot_cut.activated.connect(evento) 

class value_force(QDialog):
    def __init__(self,forcex, parent):
        super().__init__()
        self.setWindowTitle("force value")
        self.parent = parent
        self.forcex = forcex
        self.resize(100, 100)
        self.setStyleSheet("""
        
        QWidget {
            background-color: #2b2b2b;
            color: #f0f0f0;
            font-family: Consolas, monospace;
            font-size: 14px;
        }
        QTableWidget {
            gridline-color: #444;
            background-color: #3c3c3c;
            alternate-background-color: #2b2b2b;
            selection-background-color: #007acc;
            selection-color: #ffffff;
        }
        QHeaderView::section {
            background-color: #444;
            color: #f0f0f0;
            padding: 4px;
            border: 1px solid #555;
        }
        QPushButton {
            background-color: #007acc;
            color: #ffffff;
            border-radius: 4px;
            padding: 6px;
        }
        QPushButton:hover {
            background-color: #005f99;
        b}
        """)
        main_layout = QVBoxLayout()
        h_layout = QHBoxLayout()
        main_layout.addLayout(h_layout)
        self.label_force = QPushButton("force : ")
        self.force_value = QDoubleSpinBox()
        self.scale_value = QLabel("0.01")
        self.force_value.setDecimals(2)
        self.force_value.setValue(self.forcex)
        h_layout.addWidget(self.label_force)
        h_layout.addWidget(self.force_value)
        h_layout.addWidget(self.scale_value)
        self.setLayout(main_layout)
        self.set_atajo("w", self.closex) 
        self.set_atajo("u", self.switch_mode) 
        self.set_atajo("Space", self.minus_value) 
        self.set_atajo(";", self.plus_value) 
        self.switch_mode = 1
        self.listvalue = [0.01, 1, 0.1]
        self.liststr = ["1", "2", "3"]
        self.index = 2
    def closex(self) : 
        forcex = self.force_value.value()
        self.parent.set_forcex(forcex)
        self.close()
    def switch_mode(self): 
        if self.switch_mode == 1 :
            self.switch_mode = 2
            self.label_force.setText("scale : ")
        else:
            self.switch_mode = 1
            self.label_force.setText("force : ")
    def plus_value(self): 
        if self.switch_mode == 1 :
            value = self.force_value.value()
            new_value = value + self.listvalue[self.index]
            self.force_value.setValue(new_value)
    def minus_value(self): 
        if self.switch_mode == 1 :
            value = self.force_value.value()
            new_value = value - self.listvalue[self.index]
            self.force_value.setValue(new_value)
        elif self.switch_mode == 2 :
                self.scale_value.setText(self.liststr[self.index])
                if self.index == 2:
                    self.index = -1    
                self.index = self.index + 1
    def set_atajo(self,key , evento): 

        self.shot_cut = QShortcut(QKeySequence(key),self)  
        self.shot_cut.activated.connect(evento) 
               
class hotkey_info(QDialog):
    def __init__(self):  
        super().__init__() 
        self.setWindowTitle("hotkey_info") 
        self.resize(650,400) 
        self.setStyleSheet("""

        QWidget {
            background-color: #2b2b2b;
            color: #f0f0f0;
            font-family: Consolas, monospace;
            font-size: 14px;
        }
        QTableWidget {
            gridline-color: #444;
            background-color: #3c3c3c;
            alternate-background-color: #2b2b2b;
            selection-background-color: #007acc;
            selection-color: #ffffff;
        }
        QHeaderView::section {
            background-color: #444;
            color: #f0f0f0;
            padding: 4px;
            border: 1px solid #555;
        }
        QPushButton {
            background-color: #007acc;
            color: #ffffff;
            border-radius: 4px;
            padding: 6px;
        }
        QPushButton:hover {
            background-color: #005f99;
        }
        """)
        self.table = QTableWidget()
        self.table.setRowCount(6)   # Número de filas
        self.table.setColumnCount(6)  # Número de columnas
        self.table.setHorizontalHeaderLabels(["modo", "1", "2", "3", "4", "5"])
        self.table.verticalHeader().setVisible(False)
        # Insertar datos
        datos = [
            ("E", "head range", "-", "-", "brow range","eye range"),
            ("T", "-", "head force", "blink eye", "-","-"),
        ]

        for fila, (nombre, edad, ciudad,po , pg ,od) in enumerate(datos):
            self.table.setItem(fila, 0, QTableWidgetItem(nombre))
            self.table.setItem(fila, 1, QTableWidgetItem(edad))
            self.table.setItem(fila, 2, QTableWidgetItem(ciudad))
            self.table.setItem(fila, 3, QTableWidgetItem(po))
            self.table.setItem(fila, 4, QTableWidgetItem(pg))
            self.table.setItem(fila, 5, QTableWidgetItem(od))

        
        layout_main = QVBoxLayout() 
        layout_main.addWidget(self.table)
        self.setLayout(layout_main) 
        
    def set_atajo(self,key , evento): 
        self.shot_cut = QShortcut(QKeySequence(key),self)  
        self.shot_cut.activated.connect(evento) 
        
class key_audio_formato(QDialog):
    def __init__(self):  
        super().__init__() 
        self.setWindowTitle("import audio") 
        self.resize(300,100) 
        self.set_atajo("Space", self.close) 
        self.setStyleSheet("""
        QWidget {
            background-color: #2b2b2b;
            color: #f0f0f0;
            font-family: Consolas, monospace;
            font-size: 14px;
        }
        QTableWidget {
            gridline-color: #444;
            background-color: #3c3c3c;
            alternate-background-color: #2b2b2b;
            selection-background-color: #007acc;
            selection-color: #ffffff;
        }
        QHeaderView::section {
            background-color: #444;
            color: #f0f0f0;
            padding: 4px;
            border: 1px solid #555;
        }
        QPushButton {
            background-color: #007acc;
            color: #ffffff;
            border-radius: 4px;
            padding: 6px;
        }
        QPushButton:hover {
            background-color: #005f99;
        }
        """)
        
        label_info = QPushButton("path:") 
        self.path = QLineEdit()
        layox_hori = QHBoxLayout()
        ext = QLabel(".m4a") 
        self.path.setText("/home/espiderman/Videos/aa")
        layout_main = QVBoxLayout() 
        layout_main.addLayout(layox_hori)
        layout_main.addWidget(label_info) 
        layox_hori.addWidget(self.path) 
        layox_hori.addWidget(ext) 
        self.setLayout(layout_main) 
        
    def set_atajo(self,key , evento): 
        self.shot_cut = QShortcut(QKeySequence(key),self)  
        self.shot_cut.activated.connect(evento) 
               
class VentanaBlender(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("title")
        self.resize(200, 100)
        self.boton = QPushButton("1") 
        self.boton.clicked.connect(self.setMensaje) 
        self.setWindowFlags(self.windowFlags() | Qt.WindowStaysOnTopHint)
        self.setStyleSheet("""
        QWidget {
            background-color: #2b2b2b;
            color: #f0f0f0;
            font-family: Consolas, monospace;
            font-size: 14px;
        }
        QTableWidget {
            gridline-color: #444;
            background-color: #3c3c3c;
            alternate-background-color: #2b2b2b;
            selection-background-color: #007acc;
            selection-color: #ffffff;
        }
        QHeaderView::section {
            background-color: #444;
            color: #f0f0f0;
            padding: 4px;
            border: 1px solid #555;
        }
        QPushButton {
            background-color: #007acc;
            color: #ffffff;
            border-radius: 4px;
            padding: 6px;
        }
        QPushButton:hover {
            background-color: #005f99;
        }
        """)
        self.atrr_list = ["rotation_euler","rotation_euler","rotation_euler","location","location","location"]
        self.axis_list = ["X","Y","Z","X","Y","Z"]
        self.layout_main =  QVBoxLayout() 
        self.main_horizon = QHBoxLayout() 
        self.horizo_layout = QHBoxLayout() 
        self.main_horizon.addWidget(self.boton) 
        self.label_scale = QLabel("scale") 
                
        self.scale_value = QDoubleSpinBox() 
        self.scale_value.setDecimals(2)
        self.check = QCheckBox()
        self.check.setChecked(1)
        
        self.scale_value.setMinimum(-4) 
        self.scale_value.setMaximum(3) 
        self.scale_value.setValue(1) 
        self.layout_main.addLayout(self.main_horizon) 
        self.horizo_layout.addWidget(self.check) 
        self.horizo_layout.addWidget(self.label_scale) 
        self.horizo_layout.addWidget(self.scale_value) 
        self.layout_main.addLayout(self.horizo_layout) 
        self.modex = 1    
        self.setLayout(self.layout_main) 
        self.set_atajo("Space", self.prev_mov) 
        self.set_atajo("N", self.switch_rig) 
        self.set_atajo("e", self.set_lip_map) 
        self.set_atajo("esc",self.close_ui) 
        self.set_atajo("F1", self.hotkey_ui) 
        self.set_atajo("F", self.formato_audio) 
        self.set_atajo("Backspace", self.set_mode) 
        self.set_atajo("Tab", self.set_modex) 
        self.set_atajo(";",self.next_mov) 
        self.set_atajo("O",self.start_key) 
        self.set_atajo("U",self.end_key) 
        self.set_atajo("W",self.remove_keys_betewen) 
        self.set_atajo("Return",self.play_anim) 
        self.set_atajo("M",self.invert_scale) 
        self.set_atajo("K",self.play_blastx) 
        self.set_atajo("I",self.play_ffmpeg) 
        self.set_atajo("T",self.neutro_value) 
        self.ruta = "/home/espiderman/Documents/blender/scripts/lipSetup/data_anim.json"
        self.set_atajo("P",self.switch) 
        self.set_atajo("A",self.offset_frame) 
        self.set_atajo("x",self.copy_end_range) 
        self.set_atajo("S",self.force_ui) 
        self.set_atajo("D",self.show_select_ctrl) 
        self.set_atajo("h",self.save_file) 
        self.idx = 0
        self.value_attr = [] 
    def copy_end_range(self): 
         respu = QMessageBox.information(self , "aviso" , "se copiara al final del rango",
            QMessageBox.Yes | QMessageBox.No
         )
         if respu == QMessageBox.Yes :
             try:
                self.itemsMul = ["copy_end_range",self.value_attr[0], self.value_attr[1]] 
                self.setWindowTitle("copy end")
                self.label_scale.setText("scale :")
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
             except:
                print("no se pudo enviar el mensaje") 


    def save_file(self): 
         respu = QMessageBox.information(self , "aviso" , "desea guardar el archivo",
            QMessageBox.Yes | QMessageBox.No
         )
         if respu == QMessageBox.Yes :
             try:
                self.itemsMul = ["save"] 
                self.setWindowTitle("save")
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
             except:
                print("no se pudo enviar el mensaje") 

        
    def switch_rig(self):
        resp = QMessageBox.information(self , "se cambiara de rig", 
            "Rig : snow" , QMessageBox.Yes|QMessageBox.No
        )
        if resp == QMessageBox.Yes :
            try:
                self.itemsMul = ["switch","snow"]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
                self.setWindowTitle("rig : snow")
            except:
                    print("no se pudo enviar el mensaje") 
        

    def show_select_ctrl(self):
        uix = select_control() 
        uix.exec()

    def set_forcex(self , forcex):
        self.scale_value.setValue(forcex)
 
    def invert_scale(self): 
        valuex = self.scale_value.value()*-1
        self.scale_value.setValue(valuex)
    def force_ui(self): 
        force = self.scale_value.value()
        uix = value_force(force,parent=self) 
        uix.exec()
                
    def offset_frame(self): 
        try:
            self.itemsMul = ["offset_frame"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("mov <- 40")
        except:
                print("no se pudo enviar el mensaje") 
        
    def neutro_value(self): 
        try:
            if self.modex == 4:       
                self.itemsMul = ["neutro_value","corner"]      
                self.setWindowTitle("neutro corner")
            elif self.modex == 3:       
                resp = QMessageBox.information(self , "aviso" ,
                    "aplicara auto blink eyes" , 
                    QMessageBox.Yes | QMessageBox.No
                )
                if resp == QMessageBox.Yes :
                    force = str(self.scale_value.value()) 
                    estado = str(self.check.checkState())
                    self.itemsMul = ["neutro_value","blink_eyes",estado, force]      
                    self.setWindowTitle("blink eyes")
            elif self.modex == 2:       
                force = str(self.scale_value.value()) 
                estado = str(self.check.checkState())
                self.itemsMul = ["paste_curve_single_head", force]      
                self.setWindowTitle("head force")
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
                print("no se pudo enviar el mensaje") 
         
    def play_ffmpeg(self): 
        with open(self.ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)
        xruta= datos["current_video"]
        subprocess.run([
            "ffplay",
            "-loop", "0",
            "-autoexit",
            xruta 
        ])
        self.setWindowTitle("play video")
    def play_blastx(self): 
        try:
            if self.modex == 5:
                self.itemsMul = ["play_blastx", "current"]      
                self.setWindowTitle("play blast current")
                
            else :     
                self.itemsMul = ["play_blastx", "full"]      
                self.setWindowTitle("play blast full")
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
                print("no se pudo enviar el mensaje") 
    def play_anim(self): 
        try:
            self.itemsMul = ["play_anim"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("play blender")
        except:
                print("no se pudo enviar el mensaje")
                
         
    def end_key(self): 
        try:
            self.itemsMul = ["end_key"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("END del twen")
        except:
                print("no se pudo enviar el mensaje") 
         
    def remove_keys_betewen(self): 
        try:
            if self.modex == 3: 
                self.itemsMul = ["remove_betwen_key" , "single"]      
                self.setWindowTitle("del single jaw")
            elif self.modex == 4 : 
                self.itemsMul = ["remove_betwen_key" , "corner"]      
                self.setWindowTitle("key corner")
            elif self.modex == 2 : 
                self.itemsMul = ["remove_betwen_key", "betewn"]      
                self.setWindowTitle("del range jaw")
            elif self.modex == 1 : 
                self.itemsMul = ["remove_betwen_key", "del_corner"]      
                self.setWindowTitle("del single corner")
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
                print("no se pudo enviar el mensaje") 
        
    def start_key(self): 
        try:
            self.itemsMul = ["start_key"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("START del twen")
        except:
                print("no se pudo enviar el mensaje") 
         
            
    def set_modex(self): 
        if self.modex ==3: 
            self.modex = 4 
        else : 
            self.modex = 3 
        self.boton.setText(str(self.modex)) 
         
        
    def set_mode(self): 
        if self.modex == 1:
            self.modex = 2 
        else : 
            self.modex = 1 
        self.boton.setText(str(self.modex)) 
    def hotkey_ui(self): 
        uix = hotkey_info() 
        uix.exec()
       
    def formato_audio(self): 
        uix = key_audio_formato() 
        uix.exec()
       
    def set_atajo(self,key , evento): 
        self.shot_cut = QShortcut(QKeySequence(key),self)  
        self.shot_cut.activated.connect(evento) 
                
    def close_ui(self):                
        try:
            cerrPort("cerrar")  
            print("cerrando server") 
        except:
            print("no se pudo enviar el mensaje cerrar") 
            
        self.close()
    def next_mov(self):
        try:
            if self.modex == 1 : 
                self.itemsMul = ["next_valle"]      
            elif self.modex == 2 :    
                self.itemsMul = ["next_cima"]      
            elif self.modex== 3:
                self.itemsMul = ["next_key"]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
            elif self.modex== 5:
                self.value_attr = []
                if self.idx > 5 :
                    self.idx = 0
                attx = f"{self.atrr_list[self.idx]}{self.axis_list[self.idx]}"
                self.label_scale.setText(attx)
                self.value_attr.append(self.atrr_list[self.idx])
                self.value_attr.append(self.axis_list[self.idx])
                self.idx = self.idx + 1 
            elif self.modex==4:
                force = str(self.scale_value.value()) 
                self.itemsMul = ["next_corner","corner",force]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
            print("mensaje enviado") 
        except:
            print("no se pudo enviar el mensaje") 
            
    def switch(self): 
        if self.modex == 4 or self.modex == 3: 
            self.modex = 5 
        self.boton.setText(str(self.modex))
    def prev_mov(self): 
        try:
            if self.modex == 1 : 
                self.itemsMul = ["prev_valle"]      
            elif self.modex == 2 :    
                self.itemsMul = ["prev_cima"]      
            elif self.modex== 3:
                self.itemsMul = ["prev_key"]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
            elif self.modex== 5:
                self.value_attr = []
                if self.idx < -5 :
                    self.idx = 5
                attx = f"{self.atrr_list[self.idx]}{self.axis_list[self.idx]}"
                self.label_scale.setText(attx)
                self.value_attr.append(self.atrr_list[self.idx])
                self.value_attr.append(self.axis_list[self.idx])
                self.idx = self.idx - 1 
            elif self.modex== 4:
                force = str(self.scale_value.value()) 
                self.itemsMul = ["prev_corner", "corner", force]      
            print("mensaje enviado") 
        except:
            print("no se pudo enviar el mensaje") 
    def set_lip_map(self): 
        resp = QMessageBox.information(self , "aviso" , 
            "copiar keys : jaw -> head ",
            QMessageBox.Yes | QMessageBox.No
        )
        if resp == QMessageBox.Yes : 
            try:
                if self.modex == 1: 
                    scalex = str(self.scale_value.value())
                    self.itemsMul = ["head_range" , scalex]      
                    self.setWindowTitle("head")
                    print(scalex)
                    
                elif self.modex== 4:
                    scalex = str(self.scale_value.value())
                    self.itemsMul = ["eye_brow_range" , scalex]      
                    self.setWindowTitle("eye brow")
                elif self.modex == 5: 
                    #el valor de la fuerza calsa por 0.05
                    scalex = str(self.scale_value.value())
                    self.itemsMul = ["eye_range", scalex]      
                    self.setWindowTitle("eye range")
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
            except:
                print("no se pudo enviar el mensaje") 
    def setMensaje(self): 
        print("manuel")  
        

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    window = VentanaBlender()
    window.show()
    sys.exit(app.exec_())


