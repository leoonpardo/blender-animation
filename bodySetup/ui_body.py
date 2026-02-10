import os
import sys
import subprocess
from PyQt5.QtGui import QKeySequence
from PyQt5.QtCore import QLine, Qt
from PyQt5.QtWidgets import QApplication, QCheckBox, QDialog, QDoubleSpinBox, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton, QShortcut, QSpinBox, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget,QListWidget
import json
import socket
def remove_json_list(path , keys , valuex) :
    with open(path , "r") as archivo :
        datos = json.load(archivo)
    if keys in datos :
        list_data = datos[keys]
        list_data.remove(valuex)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)
def new_item_json(path , new_item) :
    with open(path , "r") as f :
        data = json.load(f)
    data[new_item] = []
    with open(path , "w" , encoding = "utf-8") as f:
        json.dump(data , f , indent = 4 , ensure_ascii= False)
def add_json_list(path , keys , element_list):
    with open(path , "r") as f :
        data = json.load(f)
    if keys in data :
        data[keys].append(element_list)
    with open(path , "w") as f:
        json.dump(data, f , indent = 4 , ensure_ascii = False)

def cerrPort(messa):
    HOST = '127.0.0.1'
    PORT = 7002 
    ADDR = (HOST, PORT)
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(ADDR)
    client.send(str.encode(messa)) 
class select_control(QDialog):
    def __init__(self,scale,rig_caracter,parent) :
        super().__init__()
        self.setWindowTitle("select ctrl")        
        self.scale_value = scale
        self.parent=parent
        self.rig_caracter = rig_caracter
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
        self.ctrl_label = QLabel("rig : " + self.rig_caracter)
        self.label_modex = QLabel("3")
        self.modex = 3
        main_layout.addWidget(self.ctrl_label)
        main_layout.addWidget(self.label_modex)
        self.setLayout(main_layout)
        self.set_atajo("A",self.offset_frame) 
        self.set_atajo("Space", self.prev_mov) 
        self.set_atajo("Backspace", self.set_mode) 
        self.set_atajo("Tab", self.set_modex) 
        self.set_atajo(";", self.next_mov) 
        self.set_atajo("w", self.close_ui) 
        self.set_atajo("U", self.sel_head) 
        self.set_atajo("M", self.spine_a) 
        self.set_atajo("c", self.spine_b) 
        self.set_atajo("K", self.spine_c) 
        self.set_atajo("P", self.switch) 
        self.set_atajo("s", self.spine_d) 
        self.set_atajo("o", self.fingera) 
        self.set_atajo("l", self.fingerb) 
        self.set_atajo("y", self.fingerc) 
        self.set_atajo("j", self.fingerd) 
        self.set_atajo("q", self.fingere) 
        self.set_atajo("h", self.root) 
        self.set_atajo("n", self.shoulder) 
        self.set_atajo("i", self.ik_leg) 
        self.set_atajo("t", self.pv_leg) 
        self.set_atajo("v", self.arm_a) 
        self.set_atajo("d", self.arm_b) 
        self.set_atajo("e", self.arm_c) 
        self.set_atajo("Return",self.play_anim) 
        self.set_atajo("r", self.switch_r_ctrl) 
        self.set_atajo("x", self.single_key_frame) 
        self.set_atajo("z", self.switch_jump_key) 
        self.set_atajo("f", self.all_fingers) 
        self.set_atajo("b",self.force_ui) 
        self.r_switch = "on"
 
            
    def switch_jump_key(self): 
        self.modex = 7
        self.label_modex.setText(str(self.modex))
    def set_forcex(self , forcex):
        self.scale_value = forcex
        self.label_modex.setText(str(self.modex))
    def force_ui(self): 
        force = self.scale_value
        uix = value_force(force,self.modex,parent=self) 
        uix.exec()
         
    def all_fingers(self) :
        try:
            self.itemsMul = ["show_ctrl","all_fingers"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
                print("no se pudo enviar el mensa")
    def close_ui(self):                
        self.parent.set_axis(self.modex)
        self.close()
        
    def single_key_frame(self): 
        try:
            self.itemsMul = ["anima_tools","single_key_frame"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("play blender")
        except:
                print("no se pudo enviar el mensa")
    def play_anim(self): 
        try:
            self.itemsMul = ["play_anim"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("play blender")
        except:
                print("no se pudo enviar el mensaje")
                
        
    def offset_frame(self): 
        try:
            self.itemsMul = ["offset_frame"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("mov <- 40")
        except:
                print("no se pudo enviar el mensaje") 
        
    def next_mov(self):
        try:
            scalex = str(self.scale_value)
            if self.modex == 0 : 
                self.itemsMul = ["next_rot_x", scalex]      
            elif self.modex == 1 :    
                self.itemsMul = ["next_rot_y", scalex]      
            elif self.modex == 2 :    
                self.itemsMul = ["next_rot_z", scalex]      
            elif self.modex== 3:
                self.itemsMul = ["next_key"]      
            elif self.modex== 7:
                self.itemsMul = ["jump_next_key"]      
            elif self.modex== 4:
                self.itemsMul = ["next_loc_x", scalex]      
            elif self.modex== 5:
                self.itemsMul = ["next_loc_y", scalex]      
            elif self.modex== 6:
                self.itemsMul = ["next_loc_z", scalex]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
            print("no se pudo enviar el mensaje") 
            
    def switch(self): 
        self.modex = 3 
        self.label_modex.setText(str(self.modex))
    def prev_mov(self): 
        try:
            scalex = str(self.scale_value)
            if self.modex == 0 : 
                self.itemsMul = ["prev_rot_x", scalex]      
            elif self.modex == 1 :    
                self.itemsMul = ["prev_rot_y", scalex]      
            elif self.modex == 2 :    
                self.itemsMul = ["prev_rot_z", scalex]      
            elif self.modex== 3:
                self.itemsMul = ["prev_key"]      
            elif self.modex== 7:
                self.itemsMul = ["jump_prev_key"]      
            elif self.modex== 4:
                self.itemsMul = ["prev_loc_x", scalex]      
            elif self.modex== 5:
                self.itemsMul = ["prev_loc_y", scalex]      
            elif self.modex== 6:
                self.itemsMul = ["prev_loc_z", scalex]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
            print("no se pudo enviar el mensaje") 
    
    def set_modex(self): 
        if self.modex ==4: 
            self.modex = 5 
        elif self.modex == 5: 
            self.modex = 6 
        elif self.modex == 6 :
            self.modex = 4
        else : 
            self.modex = 4
        self.label_modex.setText(str(self.modex)) 
         
    def set_mode(self): 
        if self.modex == 1:
            self.modex = 2 
        elif self.modex == 2 :
            self.modex = 0
        elif self.modex == 0 :
            self.modex = 1
        else :
            self.modex = 0
        self.label_modex.setText(str(self.modex)) 

    def switch_r_ctrl(self): 
          
         try:
            self.itemsMul = ["show_ctrl","r_switch",self.r_switch]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText(f"R ctrl : {self.r_switch}")
            if self.r_switch == "on" :
                self.r_switch = "off"
            else :      
                self.r_switch = "on"
         except:
                print("no se pudo enviar el mensaje") 


    def sel_head(self): 
        try:
            self.itemsMul = ["show_ctrl","head"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("head")
        except:
                print("no se pudo enviar el mensaje") 

    def arm_c(self): 
        try:
            self.itemsMul = ["show_ctrl","arm_c"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("arm_c")
        except:
                print("no se pudo enviar el mensaje") 

    def arm_b(self): 
        try:
            self.itemsMul = ["show_ctrl","arm_b"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("arm_b")
        except:
                print("no se pudo enviar el mensaje") 

    def arm_a(self): 
        try:
            self.itemsMul = ["show_ctrl","arm_a"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("arm_a")
        except:
                print("no se pudo enviar el mensaje") 

    def spine_a(self): 
        try:
            self.itemsMul = ["show_ctrl","spine_a"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("spine_a")
        except:
                print("no se pudo enviar el mensaje")
                
    def spine_b(self): 
        try:
            self.itemsMul = ["show_ctrl","spine_b"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("spine_b")
        except:
                print("no se pudo enviar el mensaje")
    def spine_c(self): 
        try:
            self.itemsMul = ["show_ctrl","spine_c"]     
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("spine_c")
        except:
                print("no se pudo enviar el mensaje") 
    def spine_d(self): 
        try:
            self.itemsMul = ["show_ctrl","spine_d"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("spine_d")
        except:
                print("no se pudo enviar el mensaje") 
    def fingera(self):       
        try:
            self.itemsMul = ["show_ctrl","fingera"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("fingera")
        except:
            print("no se pudo enviar el mensaje") 
    def fingerb(self):       
        try:
            self.itemsMul = ["show_ctrl","fingerb"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("fingerb")
        except:
            print("no se pudo enviar el mensaje") 
    def fingerc(self):       
        try:
            self.itemsMul = ["show_ctrl","fingerc"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("fingerc")
        except:
            print("no se pudo enviar el mensaje") 
    def fingerd(self):       
        try:
            self.itemsMul = ["show_ctrl","fingerd"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("fingerd")
        except:
            print("no se pudo enviar el mensaje") 
            
    def pv_leg(self):       
        try:
            self.itemsMul = ["show_ctrl","pv_leg"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("pv_leg")
        except:
            print("no se pudo enviar el mensaje") 
    def ik_leg(self):       
        try:
            self.itemsMul = ["show_ctrl","ik_leg"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("ik_leg")
        except:
            print("no se pudo enviar el mensaje") 
    def root(self):       
        try:
            self.itemsMul = ["show_ctrl","root"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("root")
        except:
            print("no se pudo enviar el mensaje") 
    def fingere(self):       
        try:
            self.itemsMul = ["show_ctrl","fingere"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("fingere")
        except:
            print("no se pudo enviar el mensaje") 
    def shoulder(self):       
        try:
            self.itemsMul = ["show_ctrl","shoulder"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.ctrl_label.setText("shoulder")
        except:
            print("no se pudo enviar el mensaje") 
    def set_atajo(self,key , evento): 

        self.shot_cut = QShortcut(QKeySequence(key),self)  
        self.shot_cut.activated.connect(evento) 

class value_force(QDialog):
    def __init__(self,forcex,mode, parent):
        super().__init__()
        self.setWindowTitle("force value")
        self.parent = parent
        self.forcex = forcex
        self.axis_mode = mode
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
        self.force_value.setDecimals(2)
        self.force_value.setValue(self.forcex)
        self.force_value.setMinimum(-877)
        h_layout.addWidget(self.label_force)
        h_layout.addWidget(self.force_value)
        self.label_modex = QLabel("3")
        self.label_modex.setText(str(self.axis_mode)) 
        main_layout.addWidget(self.label_modex)
        self.setLayout(main_layout)
        self.set_atajo("A",self.offset_frame) 
        self.set_atajo("b", self.mov_right_offset) 
        self.set_atajo("p", self.switch) 
        self.set_atajo("u", self.mov_left_offset) 
        self.set_atajo("m", self.tercios_machine) 
        self.set_atajo("o", self.mov_key_frame) 
        self.set_atajo("k", self.twin_machine) 
        self.set_atajo("w", self.closex) 
        self.set_atajo("Backspace", self.set_mode) 
        self.set_atajo("Tab", self.set_modex) 
        self.set_atajo("z",self.switch_jump_key) 
        self.set_atajo("Space", self.minus_value) 
        self.set_atajo("Return",self.play_anim) 
        self.set_atajo(";", self.plus_value) 
        self.set_atajo("h", self.switch_scale_force) 
        self.switch_force = 1
        self.scale_force = 1
            
    def switch_jump_key(self): 
        self.axis_mode = 7
        self.label_modex.setText(str(self.axis_mode))
    def tercios_machine(self):
        resp = QMessageBox.information(self, "aviso" , "se aplicaran tercios_machine",
           QMessageBox.Yes | QMessageBox.No 
        )
        if resp == QMessageBox.Yes :
            attr = {0: "rotation_euler", 1: "rotation_euler", 2: "rotation_euler", 4: "location", 5: "location", 6: "location"}
            axis = {0:"X", 1:"Y", 2:"Z", 4:"X", 5:"Y", 6:"Z"}
            try :
                if self.axis_mode == 3:
                    tw_mode = "intermedios_tercios_all"
                    self.itemsMul = ["anima_tools",tw_mode]      
                else: 
                    tw_mode = "intermedios_tercios"
                    self.itemsMul = ["anima_tools",tw_mode, attr[self.axis_mode], axis[self.axis_mode]]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
                self.setWindowTitle("tercios")
            except:
                print("no se pudo enviar el mensaje") 

    def set_modex(self): 
        if self.axis_mode ==4: 
            self.axis_mode = 5 
        elif self.axis_mode == 5: 
            self.axis_mode = 6 
        elif self.axis_mode == 6 :
            self.axis_mode = 4
        else : 
            self.axis_mode = 4
        self.label_modex.setText(str(self.axis_mode)) 
         
    def set_mode(self): 
        if self.axis_mode == 1:
            self.axis_mode = 2 
        elif self.axis_mode == 2 :
            self.axis_mode = 0
        elif self.axis_mode == 0 :
            self.axis_mode = 1
        else :
            self.axis_mode = 0
        self.label_modex.setText(str(self.axis_mode)) 
                 
    def play_anim(self): 
        try:
            self.itemsMul = ["play_anim"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("play blender")
        except:
                print("no se pudo enviar el mensaje")
                
    def offset_frame(self): 
        try:
            self.itemsMul = ["offset_frame"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("mov <- 40")
        except:
                print("no se pudo enviar el mensaje") 
            
    def switch(self): 
        self.axis_mode = 3 
        self.label_modex.setText(str(self.axis_mode))
           
    def mov_key_frame(self) :
        try :
            attr = {0: "rotation_euler", 1: "rotation_euler", 2: "rotation_euler", 4: "location", 5: "location", 6: "location"}
            axis = {0:"X", 1:"Y", 2:"Z", 4:"X", 5:"Y", 6:"Z"}
            forx = str(self.force_value.value())
            self.itemsMul = ["anima_tools","mov_key_frame", attr[self.axis_mode], axis[self.axis_mode], forx]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("mov")
        except:
            print("no se pudo enviar el mensaje") 

    def twin_machine(self) :
        resp = QMessageBox.information(self, "aviso" , "se aplicaran tw_machine",
           QMessageBox.Yes | QMessageBox.No 
        )
        if resp == QMessageBox.Yes :
            attr = {0: "rotation_euler", 1: "rotation_euler", 2: "rotation_euler", 4: "location", 5: "location", 6: "location"}
            axis = {0:"X", 1:"Y", 2:"Z", 4:"X", 5:"Y", 6:"Z"}
            try :
                forx= str(self.force_value.value() / 10)
                if self.axis_mode == 3:
                    self.itemsMul = ["anima_tools","twin_machine_all", forx]      
                else: 
                    self.itemsMul = ["anima_tools","twin_machine", attr[self.axis_mode], axis[self.axis_mode], forx]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
                self.setWindowTitle("twn machine")
            except:
                print("no se pudo enviar el mensaje") 
    def mov_right_offset(self) :
        try :
            self.itemsMul = ["anima_tools","mov_right_offset"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("offset frame")
        except:
            print("no se pudo enviar el mensaje") 
            
    def mov_left_offset(self) :
        try :
            self.itemsMul = ["anima_tools","mov_left_offset"]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("offset arm")
        except:
            print("no se pudo enviar el mensaje") 
    def closex(self) : 
        forcex = self.force_value.value()
        self.parent.set_forcex(forcex)
        self.close()
    def plus_value(self): 
        if self.axis_mode == 3:
            try :
                self.itemsMul = ["next_key"]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
            except:
                print("no se pudo enviar el mensaje") 
        elif self.axis_mode== 7:
             try :
                self.itemsMul = ["jump_next_key"]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
             except:
                print("no se pudo enviar el mensaje") 
        else :   
            new_value = self.force_value.value() + 1*self.scale_force
            self.force_value.setValue(new_value)
    def minus_value(self): 
        if self.axis_mode == 3:
            try :
                self.itemsMul = ["prev_key"]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
            except:
                print("no se pudo enviar el mensaje") 
        elif self.axis_mode== 7:
            try :
                self.itemsMul = ["jump_prev_key"]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
            except:
                print("no se pudo enviar el mensaje") 
        else :   
            new_value = self.force_value.value() - 1*self.scale_force
            self.force_value.setValue(new_value)
    def switch_scale_force(self) :
        if self.switch_force == 1 :
            self.scale_force = 1
            self.switch_force = 0
        else :
            self.scale_force = 0.1 
            self.switch_force = 1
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
            ("R", "head range", "-", "-", "brow range","eye range"),
            ("T", "-", "-", "blink eye", "-","-"),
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
        
class template_full_body(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("template animation")
        self.resize(400,200)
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
         
        self.label_info = QLabel("modes :") 
        layout_main = QVBoxLayout() 
        layout_b = QHBoxLayout() 
        layout_main.addWidget(self.label_info) 
        self.list_scenas = QListWidget()
        self.list_scenas.setCurrentRow(0)
        layout_main.addWidget(self.list_scenas)
        self.setLayout(layout_main) 
        self.set_atajo(";",self.next_item)
        self.set_atajo("u", self.set_blender_range)
        self.set_atajo("w", self.close)
        self.current_scena = "empty"
        self.path ="/home/espiderman/Documents/blender/scripts/lipSetup/data_anim.json"  
        self.cargar_scenas()
        self.switch_range = 0
    def set_blender_range(self):       
        resp = QMessageBox.information(self , "aviso",
            "se aplicara full body keys",
            QMessageBox.Yes | QMessageBox.No
        )
        if resp == QMessageBox.Yes :
            try : 
                index = self.list_scenas.currentRow()
                str_idx = str(self.list_scenas.currentRow())
                self.itemsMul = ["anima_tools" ,"full_template_keys", str_idx] 
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
            except : 
                print("no se pudo mandar el mensaje")        
                
    def next_item(self):
         fila_actual = self.list_scenas.currentRow()
         total_filas = self.list_scenas.count()
         sigiente_fila = (fila_actual + 1 )% total_filas
         self.list_scenas.setCurrentRow(sigiente_fila)

    def cargar_scenas(self): 
        valores = ["up_spine - hips : 4-5-6 -> arm : 3-5",
                   "hips - up_spine : 4-5-6 -> arm : 3-5",
                   "up_spine - hips : 3-5 -> arm : 4-5-6",
                   "hips - up_spine : 3-5 -> arm : 4-5-6",
                   "hips - up_spine : 5-5 -> arm : 5-5"
        ]
        for valor in valores:
            self.list_scenas.addItem(valor)


    def set_atajo(self,key , evento): 
        self.shot_cut = QShortcut(QKeySequence(key),self)  
        self.shot_cut.activated.connect(evento) 
        

        
class scena_info(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("scena info")
        self.resize(200,100)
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
         
        self.label_info = QLabel("scenas :") 
        layout_main = QVBoxLayout() 
        layout_b = QHBoxLayout() 
        layout_main.addWidget(self.label_info) 
        self.list_scenas = QListWidget()
        self.list_scenas.setCurrentRow(0)
        self.new_item = QLineEdit()
        layout_main.addWidget(self.list_scenas)
        layout_main.addWidget(self.new_item)
        self.setLayout(layout_main) 
        self.set_atajo(";",self.next_item)
        self.set_atajo("a", self.view_list_range)       
        self.set_atajo("s", self.capture_range_anim)
        self.set_atajo("d", self.create_new_item)
        self.set_atajo("f", self.cargar_scenas)
        self.set_atajo("Space", self.del_range)
        self.set_atajo("u", self.set_blender_range)
        self.set_atajo("w", self.close)
        self.current_scena = "empty"
        self.path ="/home/espiderman/Documents/blender/scripts/lipSetup/data_anim.json"  
        self.cargar_scenas()
        self.switch_range = 0
    def set_blender_range(self):       
        try : 
            item = self.list_scenas.currentItem()
            self.itemsMul = ["switch_range",item.text()]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except : 
            print("no se pudo mandar el mensaje")
    def del_range(self) :        
        respuesta = QMessageBox.question(
                self , "confirmacion",
                "desea eliminar el rango" ,
                QMessageBox.Yes | QMessageBox.No
        )
        if respuesta == QMessageBox.Yes :
            item = self.list_scenas.currentItem()
            if item:
                self.list_scenas.takeItem(self.list_scenas.row(item))
                remove_json_list(self.path , self.current_scena , item.text())
            
    def create_new_item(self): 
        resp = QMessageBox.information(self , "aviso" ,
            "se creara una nueva scena !" , QMessageBox.Yes|QMessageBox.No
        )
        if resp == QMessageBox.Yes : 

            if self.switch_range == 0 :       
                new_item =self.new_item.text()
                if not new_item.strip() :
                    QMessageBox.information(self, "error" , "el campo esta vacio") 
                else : 
                    new_item_json(self.path, new_item)
                    self.list_scenas.addItem(new_item)
                    add_json_list(self.path, "scenas" , new_item ) 
                    self.current_scena = new_item
            else : 
                QMessageBox.information(self , "error" , "no view scene")
    def capture_range_anim(self): 
    
        if self.switch_range == 1 :
                try:
                    self.itemsMul = ["save_range", self .current_scena]      
                    resultado = '#' + ','.join(self.itemsMul)
                    cerrPort(resultado)  
                    with open(self.path, "r") as archivo :   
                        data = json.load(archivo)
                    if self.current_scena in data :
                        QMessageBox.information(self , "ok" , "rango de animacion guardado")
                        self.cargar_scenas()
                    else :
                        QMessageBox.information(self, "error" ,f"no existe la scena {self.current_scena}")
                    self.setWindowTitle(self.current_scena)
                except:
                    QMessageBox.information(self, "errr" ,"no se pudo enviar el mensaje") 
        else : 
            QMessageBox.information(self, "error" , "no view animacion range")
 
    def cargar_scenas(self):
        self.setWindowTitle("scenas")
        self.list_scenas.clear() 
        with open(self.path, "r") as archivo : 
            datos = json.load(archivo)
        if "scenas" in datos :
            valores = datos["scenas"]
            for valor in valores:
                self.list_scenas.addItem(valor)
        self.switch_range = 0
            
    def view_list_range(self):       
        if self.switch_range == 0 :
             item_actual = self.list_scenas.currentItem()
             if item_actual:
                nombre = item_actual.text()
                with open(self.path , "r") as archivo :
                    datos = json.load(archivo)
                if nombre in datos :
                    self.setWindowTitle(nombre)
                    self.label_info.setText("range animation :")
                    self.list_scenas.clear() 
                    self.current_scena= nombre
                    valores = datos[nombre]
                    for valor in valores:
                        self.list_scenas.addItem(valor)
                    self.switch_range = 1
        else :            
            QMessageBox.information(self , "error" , "no view scene")
        
            
    def next_item(self):
         fila_actual = self.list_scenas.currentRow()
         total_filas = self.list_scenas.count()
         sigiente_fila = (fila_actual + 1 )% total_filas
         self.list_scenas.setCurrentRow(sigiente_fila)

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
        self.layout_main =  QVBoxLayout() 
        self.main_horizon = QHBoxLayout() 
        self.horizo_layout = QHBoxLayout() 
        self.main_horizon.addWidget(self.boton) 
        label_scale = QLabel("scale") 
        self.rig_caracter = "rain"        
        self.scale_value = QDoubleSpinBox() 
        self.scale_value.setDecimals(2)
        self.scale_value.setMinimum(-655)
        self.check = QCheckBox()
        self.check.setChecked(1)
        self.scale_value.setValue(9) 
        self.layout_main.addLayout(self.main_horizon) 
        self.horizo_layout.addWidget(self.check) 
        self.horizo_layout.addWidget(label_scale) 
        self.horizo_layout.addWidget(self.scale_value) 
        self.layout_main.addLayout(self.horizo_layout) 
        self.modex = 1   
        self.setLayout(self.layout_main) 
        self.set_atajo("Space", self.prev_mov) 
        self.set_atajo("N", self.switch_rig) 
        self.set_atajo("R", self.paste_keys) 
        self.set_atajo("e", self.copy_keys) 
        
        self.set_atajo("g", self.paste_keys_relatives) 
        self.set_atajo("j", self.copy_keys_relative) 
        self.set_atajo("esc",self.close_ui) 
        self.set_atajo("F1", self.hotkey_ui) 
        self.set_atajo("Backspace", self.set_mode) 
        self.set_atajo("Tab", self.set_modex) 
        self.set_atajo(";",self.next_mov) 
        self.set_atajo("O",self.start_key) 
        self.set_atajo("U",self.end_key) 
        self.set_atajo("W",self.remove_keys_betewen) 
        self.set_atajo("Return",self.play_anim) 
        self.set_atajo("K",self.play_blastx) 
        self.set_atajo("I",self.play_ffmpeg) 
        self.set_atajo("T",self.neutro_value) 
        self.set_atajo("P", self.switch) 
        self.set_atajo("A",self.offset_frame) 
        self.set_atajo("b",self.force_ui) 
        self.set_atajo("y",self.ui_scene) 
        self.set_atajo("D",self.show_select_ctrl) 
        self.set_atajo("z",self.switch_jump_key) 
        self.set_atajo("f",self.full_template_keys) 
        self.set_atajo("m",self.full_machine) 
        self.set_atajo("q",self.paste_curve_single) 
        self.set_atajo("h",self.savex) 
        
            
    def savex(self): 
         respu = QMessageBox.information(self , "aviso" , "desea guardar el archivo",
            QMessageBox.Yes | QMessageBox.No
         )
         if respu == QMessageBox.Yes :
             try:
                self.itemsMul = ["anima_tools", "save"] 
                self.setWindowTitle("save")
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
             except:
                print("no se pudo enviar el mensaje") 
        
    def paste_curve_single(self): 
         resp = QMessageBox.information(self, "aviso" ,     
            "pagar con offset value" ,           
            QMessageBox.Yes | QMessageBox.No
         )
         if resp == QMessageBox.Yes :
             try:
                scalex = str(self.scale_value.value())
                attr = {0: "rotation_euler", 1: "rotation_euler", 2: "rotation_euler", 4: "location", 5: "location", 6: "location"}
                axis = {0:"X", 1:"Y", 2:"Z", 4:"X", 5:"Y", 6:"Z"}
                self.itemsMul = ["anima_tools", "paste_curve_single", attr[self.modex],axis[self.modex],scalex]      
                self.setWindowTitle("curve paste")
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
             except:
                print("no se pudo enviar el mensaje") 
    def ui_scene(self):
         uix = scena_info() 
         uix.exec()
    def set_axis(self, mode) :
        self.modex = mode
        self.boton.setText(str(self.modex))
    def switch_rig(self):
        resp = QMessageBox.information(self, "aviso",
            "se cambiara de rig a snow",
            QMessageBox.Yes | QMessageBox.No
        )
        if resp == QMessageBox.Yes :
            try:
                self.itemsMul = ["switch","snow"]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
                self.rig_caracter = "snow"
                self.setWindowTitle("rig : snow")
            except:
                    print("no se pudo enviar el mensaje") 
            

    def show_select_ctrl(self):
        uix = select_control(self.scale_value.value(),self.rig_caracter,self) 
        uix.exec()

    def set_forcex(self , forcex):
        self.scale_value.setValue(forcex)
  
    def full_template_keys(self): 
        uix = template_full_body() 
        uix.exec()
    def full_machine(self): 
        resp = QMessageBox.information(self , "aviso" , "se pegara la ", 
            QMessageBox.Yes | QMessageBox.No
        )
        if resp == QMessageBox.Yes :
            try :
                self.itemsMul = ["anima_tools","full_machine"]      
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
                self.setWindowTitle("full auto tw machine")
            except:
                print("no se pudo enviar el mensaje") 
    def force_ui(self): 
        force = self.scale_value.value()
        uix = value_force(force,self.modex,parent=self) 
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
                force = str(self.scale_value.value()) 
                estado = str(self.check.checkState())
                self.itemsMul = ["neutro_value","jaw",estado, force]      
                self.setWindowTitle("blink eyes")
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
                print("no se pudo enviar el mensaje") 
         
    def play_ffmpeg(self): 
        ruta = "/home/espiderman/Documents/blender/scripts/lipSetup/data_anim.json"
        with open(ruta, "r", encoding="utf-8") as f:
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
        try :
            attr = {0: "rotation_euler", 1: "rotation_euler", 2: "rotation_euler", 4: "location", 5: "location", 6: "location"}
            axis = {0:"X", 1:"Y", 2:"Z", 4:"X", 5:"Y", 6:"Z"}
            self.itemsMul = ["anima_tools","remove_single", attr[self.modex], axis[self.modex]]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            self.setWindowTitle("del")
            self.modex = 3
            self.boton.setText("3")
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
        if self.modex ==4: 
            self.modex = 5 
        elif self.modex == 5: 
            self.modex = 6 
        elif self.modex == 6 :
            self.modex = 4
        else : 
            self.modex = 4
        self.boton.setText(str(self.modex)) 
         
        
    def set_mode(self): 
        if self.modex == 1:
            self.modex = 2 
        elif self.modex == 2 :
            self.modex = 0
        elif self.modex == 0 :
            self.modex = 1
        else :
            self.modex = 0
        self.boton.setText(str(self.modex)) 
    def hotkey_ui(self): 
        uix = hotkey_info() 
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
            scalex = str(self.scale_value.value())
            if self.modex == 0 : 
                self.itemsMul = ["next_rot_x", scalex]      
            elif self.modex == 1 :    
                self.itemsMul = ["next_rot_y", scalex]      
            elif self.modex == 2 :    
                self.itemsMul = ["next_rot_z", scalex]      
            elif self.modex== 3:
                self.itemsMul = ["next_key"]      
            elif self.modex== 7:
                self.itemsMul = ["jump_next_key"]      
            elif self.modex== 4:
                self.itemsMul = ["next_loc_x", scalex]      
            elif self.modex== 5:
                self.itemsMul = ["next_loc_y", scalex]      
            elif self.modex== 6:
                self.itemsMul = ["next_loc_z", scalex]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
            print("no se pudo enviar el mensaje") 
            
    def switch_jump_key(self): 
        self.modex = 7
        self.boton.setText(str(self.modex))
    def switch(self): 
        self.modex = 3
        self.boton.setText(str(self.modex))
    def prev_mov(self): 
        try:
            scalex = str(self.scale_value.value())
            if self.modex == 0 : 
                self.itemsMul = ["prev_rot_x", scalex]      
            elif self.modex == 1 :    
                self.itemsMul = ["prev_rot_y", scalex]      
            elif self.modex == 2 :    
                self.itemsMul = ["prev_rot_z", scalex]      
            elif self.modex== 3:
                self.itemsMul = ["prev_key"]      
            elif self.modex== 7:
                self.itemsMul = ["jump_prev_key"]      
            elif self.modex== 4:
                self.itemsMul = ["prev_loc_x", scalex]      
            elif self.modex== 5:
                self.itemsMul = ["prev_loc_y", scalex]      
            elif self.modex== 6:
                self.itemsMul = ["prev_loc_z", scalex]      
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
            print("mensaje enviado") 
        except:
            print("no se pudo enviar el mensaje") 
    def copy_keys_relative(self): 
         try:
            attr = {0: "rotation_euler", 1: "rotation_euler", 2: "rotation_euler", 4: "location", 5: "location", 6: "location"}
            axis = {0:"X", 1:"Y", 2:"Z", 4:"X", 5:"Y", 6:"Z"}
            self.itemsMul = ["anima_tools", "copy_keys_frames_relative", attr[self.modex],axis[self.modex]]      
            self.setWindowTitle("copy relative")
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
         except:
            print("no se pudo enviar el mensaje") 
    def copy_keys(self): 
        try:
            attr = {0: "rotation_euler", 1: "rotation_euler", 2: "rotation_euler", 4: "location", 5: "location", 6: "location"}
            axis = {0:"X", 1:"Y", 2:"Z", 4:"X", 5:"Y", 6:"Z"}
            self.itemsMul = ["anima_tools" , "copy_keys_frames",attr[self.modex],axis[self.modex]]      
            self.setWindowTitle("copy")
            resultado = '#' + ','.join(self.itemsMul)
            cerrPort(resultado)  
        except:
            print("no se pudo enviar el mensaje") 
    def paste_keys(self): 
        resp = QMessageBox.information(self, "aviso" , "pegar, no offset value , inverso por defecto",
            QMessageBox.Yes | QMessageBox.No
        )
        if resp == QMessageBox.Yes :    
            try:
                self.itemsMul = ["anima_tools" ,"paste_keys_frames"] 
                self.setWindowTitle("paste")
                resultado = '#' + ','.join(self.itemsMul)
                cerrPort(resultado)  
            except:
                print("no se pudo enviar el mensaje") 
    def paste_keys_relatives(self): 
        resp = QMessageBox.information(self, "aviso" , "pegar, no offset value , inverso por defecto",
            QMessageBox.Yes | QMessageBox.No
        )
        if resp == QMessageBox.Yes :    
            try:
                attr = {0: "rotation_euler", 1: "rotation_euler", 2: "rotation_euler", 4: "location", 5: "location", 6: "location"}
                axis = {0:"X", 1:"Y", 2:"Z", 4:"X", 5:"Y", 6:"Z"}
                estado = str(self.check.checkState())
                self.itemsMul = ["anima_tools", "paste_keys_frames_relative", attr[self.modex] , axis[self.modex],estado]      
                self.setWindowTitle("paste relative")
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



