
import math
import threading 
import socket
import bpy
import json
import os
import queue
from bpy_extras import anim_utils

    # ========= CONFIG =========
JSON_PATH = "/home/espiderman/Documents/cppApps/exporDataAudio/audio_data.json"
ARMATURE_NAME = "RIG-rain"
BONE_NAME = "MSTR-Jaw" 
JSON_ANIM ="/home/espiderman/Documents/blender/scripts/lipSetup/data_anim.json" 
def switch_rig_animation(rig):
    global ARMATURE_NAME,BONE_NAME
    if rig == "rain" :
        ARMATURE_NAME = "RIG-rain"
        BONE_NAME = "MSTR-Jaw"
    elif rig == "snow" :
        ARMATURE_NAME = "RIG-Snow"
        BONE_NAME = "Jaw"
def hide_bone(lista):
    obj = bpy.context.object
    if obj and obj.type == 'ARMATURE':
        if bpy.context.mode != 'POSE':
            bpy.ops.object.mode_set(mode='POSE')
        for pb in obj.pose.bones:
            if pb.name in lista:
                pb.hide = False
                pb.select = True
            else:
                pb.hide = True
def get_valles_data(offset):
    with open("/home/espiderman/Documents/cppApps/exporDataAudio/audio_data.json", "r") as f:
        data = json.load(f)

    frames = data["frames"]

    valles = []

    for i in range(1, len(frames) - 1):
        prev_v = frames[i-1]["value"]
        curr_v = frames[i]["value"]
        next_v = frames[i+1]["value"]

        # valle local, ignorando ceros
        if (
            curr_v != 0 and
            curr_v < prev_v and
            curr_v < next_v
        ):
            valles.append({
                "frame": frames[i]["frame"],
                "value": curr_v
            })

    # Imprimir valles
    fram_valle = [] 
    for valle in valles:
        #print(f"Valle en frame {valle['frame']} → value = {valle['value']}")
        framex = valle['frame'] + offset
        fram_valle.append(framex) 
        
    return fram_valle 
                
def play_blast():
    carpeta = "/home/espiderman/Videos"
    archivos_encontrados = [f for f in os.listdir(carpeta) if f.endswith(".mkv") and f.startswith("manu")]
    if archivos_encontrados:
       for archivo in archivos_encontrados:
            os.remove(os.path.join(carpeta, archivo))

    start_frame = bpy.context.scene.frame_start
    end_frame = bpy.context.scene.frame_end

    # Configuración del directorio y nombre del archivo de salida
    output_path = f"/home/espiderman/Videos/m{start_frame}-{end_frame}_blender.mkv"
    # Configuración del renderizado
    scene = bpy.context.scene
    scene.render.image_settings.file_format = 'FFMPEG'  # Formato FFmpeg
    scene.render.ffmpeg.format = 'MKV'  # Contenedor Matroska
    scene.render.ffmpeg.codec = 'H264'  # Códec H.264
    scene.render.ffmpeg.constant_rate_factor = 'HIGH'  # Calidad alta
    scene.render.ffmpeg.ffmpeg_preset = 'GOOD'  # Preset para balance de velocidad y calidad
    scene.render.filepath = output_path  # Ruta del archivo de salida
    # Renderizar la animación
    bpy.ops.render.opengl(animation=True)  # Re       
    return output_path 
def get_pico_data(offset):
    with open("/home/espiderman/Documents/cppApps/exporDataAudio/audio_data.json", "r") as f:
        data = json.load(f)

    frames = data["frames"]

    picos = []

    for i in range(1, len(frames) - 1):
        prev_v = frames[i-1]["value"]
        curr_v = frames[i]["value"]
        next_v = frames[i+1]["value"]

        if curr_v > prev_v and curr_v > next_v:
            picos.append({
                "frame": frames[i]["frame"],
                "value": curr_v
            })

    # Imprimir picos
    fram_picos = [] 
    for pico in picos:
        #print(f"Pico en frame {pico['frame']} → value = {pico['value']}")
        framex = pico['frame']+ offset
        fram_picos.append(framex) 
    return fram_picos 
 
def remove_betwen(start_frame,end_frame):

    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    bone_name = BONE_NAME
    
    if anim_data and anim_data.action:
        channelbag = anim_utils.action_get_channelbag_for_slot(anim_data.action, anim_data.action_slot)
        if channelbag:
            for fcurve in channelbag.fcurves:
                if fcurve.data_path == f'pose.bones["{bone_name}"].rotation_euler' and fcurve.array_index == 0:
                    # Recorremos los keyframes por índice en orden inverso
                    for i in range(len(fcurve.keyframe_points)-1, -1, -1):
                        kp = fcurve.keyframe_points[i]
                        if start_frame < kp.co.x < end_frame:
                            fcurve.keyframe_points.remove(kp)
                    fcurve.update()
            print("Keyframes eliminados correctamente.")
        else:
            print("Channel bag vacío.")
    else:
        print("No hay animación o acción asignada.")
  
def remove_single(bone_name,rot_mode):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    current_frame = bpy.context.scene.frame_current

    if anim_data and anim_data.action:
        channelbag = anim_utils.action_get_channelbag_for_slot(anim_data.action, anim_data.action_slot)
        if channelbag:
            for fcurve in channelbag.fcurves:
                # Solo la rotación X del hueso "maria"
                if rot_mode == 1 :
                    if fcurve.data_path == f'pose.bones["{bone_name}"].rotation_euler' and fcurve.array_index == 0:
                        # Buscar keyframes exactamente en el frame actual
                        for i in range(len(fcurve.keyframe_points)-1, -1, -1):
                            kp = fcurve.keyframe_points[i]
                            if int(kp.co.x) == current_frame:
                                fcurve.keyframe_points.remove(kp)
                        fcurve.update()
                else:    
                    if fcurve.data_path == f'pose.bones["{bone_name}"].location' and fcurve.array_index == 2:
                        # Buscar keyframes exactamente en el frame actual
                        for i in range(len(fcurve.keyframe_points)-1, -1, -1):
                            kp = fcurve.keyframe_points[i]
                            if int(kp.co.x) == current_frame:
                                fcurve.keyframe_points.remove(kp)
                        fcurve.update()
            print(f"Keyframes en frame {current_frame} eliminados.")
        else:
            print("Channel bag vacío.")
    else:
        print("No hay animación o acción asignada.")
            
def set_audio_lip(offset,scale):
    # Set FPS
    bpy.context.scene.render.fps = 24
    with open(JSON_PATH, "r") as f: data = json.load(f)

    frames = data["frames"]
    armature = bpy.data.objects[ARMATURE_NAME]
    bone =armature.pose.bones[BONE_NAME]

    for entry in frames:

        frame = entry["frame"] 
        value = entry["value"]
        bone.rotation_euler.x = value*scale
        bone.keyframe_insert(data_path="rotation_euler", index=0 ,frame=frame + offset)
def set_audio_lip_range(offset,scale, start,end):
    # Set FPS
    bpy.context.scene.render.fps = 24
    with open(JSON_PATH, "r") as f: data = json.load(f)

    frames = data["frames"]
    armature = bpy.data.objects[ARMATURE_NAME]
    bone =armature.pose.bones[BONE_NAME]
    
    for entry in frames:
         
        frame = entry["frame"] 
        local_frame = frame + offset
        if  start <= local_frame <= end :
            value = entry["value"]
            bone.rotation_euler.x = value*scale
            bone.keyframe_insert(data_path="rotation_euler", index=0 ,frame=local_frame)

def show_message_in_ui(message):
            # Muestra un mensaje en el área de   la UI de Blender
    bpy.context.window_manager.popup_menu(
        lambda self, context: self.layout.label(text=message),
        title="Mensaje",
        icon='INFO'
    )
valles = [1,5]
cima = [5, 6]
twent_key = [1, 6]
def selCtrl(message):
    global valles , cima  
    resultado = message[1:]
    lista = resultado.split(',')
    
    if lista[0] == "lipsync" :
        offsetx = int(lista[1]) 
        scalex = float(lista[2]) 
        set_audio_lip(offsetx, scalex) 
        valles = get_valles_data(offsetx) 
        cima = get_pico_data(offsetx) 
    elif lista[0] == "lip_reload" :
        offsetx = int(lista[1]) 
        valles = get_valles_data(offsetx) 
        cima = get_pico_data(offsetx) 
        
    elif lista[0] == "lip_range" :
        offsetx = int(lista[1]) 
        scalex = float(lista[2]) 
        set_audio_lip_range(offsetx, scalex, twent_key[0], twent_key[1]) 
        
    elif lista[0] == "focus_graph_editor": 
        for area in bpy.context.screen.areas:
            if area.type == 'GRAPH_EDITOR':
                for region in area.regions:
                    if region.type == 'WINDOW':
                        with bpy.context.temp_override(
                            area=area,
                            region=region
                        ):
                            bpy.ops.graph.view_frame()
                        break
    elif lista[0] == "switch_range": 
        
        rangex = lista[1]
        a, b = map(int, rangex.split("-"))
        bpy.context.scene.frame_start = a
        bpy.context.scene.frame_end = b 
        
    elif lista[0] == "prev_corner": 
        if lista[1] == "jaw" :
            armature = bpy.data.objects[ARMATURE_NAME]
            frame_actual = bpy.context.scene.frame_current
            bone =armature.pose.bones[BONE_NAME]
            scalex = float(lista[2])
            valuex = bone.rotation_euler.x
            bone.rotation_euler.x = valuex - math.radians(0.5*scalex)
            bone.keyframe_insert(data_path="rotation_euler", index=0 ,frame=frame_actual)
    elif lista[0] == "prev_key": 
        bpy.ops.screen.frame_offset(delta=-1)
        
    elif lista[0] == "next_corner": 
        if lista[1] == "jaw" : 
            armature = bpy.data.objects[ARMATURE_NAME]
            frame_actual = bpy.context.scene.frame_current
            bone =armature.pose.bones[BONE_NAME]
            valuex = bone.rotation_euler.x
            scalex = float(lista[2])
            bone.rotation_euler.x = valuex + math.radians(0.5*scalex)
            bone.keyframe_insert(data_path="rotation_euler", index=0 ,frame=frame_actual)
                   
    elif lista[0] == "save_range": 
        name_key = lista[1] 
        path = JSON_ANIM
        start_frame = bpy.context.scene.frame_start
        end_frame = bpy.context.scene.frame_end
        valuex = f"{start_frame}-{end_frame}"
        with open(path, "r") as archivo :
            data = json.load(archivo)
        if valuex not in data[name_key] :
            data[name_key].append(valuex)           
            with open(path , "w") as archivo :
                json.dump(data, archivo , indent = 4) 
        else :               
            show_message_in_ui(f"el rango ya existe {valuex}")
    elif lista[0] == "next_key": 
        bpy.ops.screen.frame_offset(delta=1)  
        
    elif lista[0] == "end_key": 
        frame_actual = bpy.context.scene.frame_current
        twent_key[1] = frame_actual 
        show_message_in_ui(f"{twent_key[0]} -- {frame_actual}") 
        
    elif lista[0] == "remove_betwen_key": 
        if lista[1] == "betewn" : 
            remove_betwen(twent_key[0],twent_key[1]) 
        elif lista[1] == "single":
            frame_actual = bpy.context.scene.frame_current
            remove_single(BONE_NAME, 1) 
        elif lista[1] == "del_corner":
            remove_single("ACT-Lips_Corner.L", 2) 
            remove_single("ACT-Lips_Corner.R", 2) 
        elif lista[1] == "corner":
            armature = bpy.data.objects[ARMATURE_NAME]
            bone =armature.pose.bones["ACT-Lips_Corner.L"]
            frame_actual = bpy.context.scene.frame_current
            valuex = bone.location.z
            bone.location.z = valuex
            bone.keyframe_insert(data_path="location", index=2 ,frame=frame_actual)
            bone =armature.pose.bones["ACT-Lips_Corner.R"]
            bone.location.z = valuex
            bone.keyframe_insert(data_path="location", index=2 ,frame=frame_actual)
    elif lista[0] == "play_anim": 
        bpy.ops.screen.animation_play()
    elif lista[0] == "show_corner": 
        hide_bone(["ACT-Lips_Corner.L", "ACT-Lips_Corner.R"])    
    elif lista[0] == "show_jaw": 
        hide_bone([BONE_NAME])    
    elif lista[0] == "play_blastx": 
        hide_bone(["FK-Head"])    
        if lista[1]== "full":       
            path_video =play_blast() 
        else :
            f_start = bpy.context.scene.frame_start
            f_end = bpy.context.scene.frame_end
            frame_actual = bpy.context.scene.frame_current
            bpy.context.scene.frame_start = frame_actual - 40 
            bpy.context.scene.frame_end = frame_actual + 40 
            path_video =play_blast()
            bpy.context.scene.frame_start = f_start
            bpy.context.scene.frame_end = f_end
        
        ruta = JSON_ANIM
        with open(ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)
        datos["current_video"] = path_video
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
        

    elif lista[0] == "neutro_value": 
        if lista[1] == "jaw" :
            armature = bpy.data.objects[ARMATURE_NAME]
            bone =armature.pose.bones[BONE_NAME]
            frame_actual = bpy.context.scene.frame_current
            bone.rotation_euler.x = 0
            bone.keyframe_insert(data_path="rotation_euler", index=0 ,frame=frame_actual)
        elif lista[1] == "corner": 
            armature = bpy.data.objects[ARMATURE_NAME]
            frame_actual = bpy.context.scene.frame_current
            bone =armature.pose.bones["ACT-Lips_Corner.L"]
            valuex = bone.location.z
            bone.location.z = 0
            bone.keyframe_insert(data_path="location", index=2 ,frame=frame_actual)
            bone =armature.pose.bones["ACT-Lips_Corner.R"]
            bone.location.z = 0
            bone.keyframe_insert(data_path="location", index=2 ,frame=frame_actual)
        elif lista[1] == "range_corner" : 
            force = float(lista[2])
            #el valor de la fuerza calsa por 0.05
            scene = bpy.context.scene
            armature = bpy.data.objects[ARMATURE_NAME]
            frame_actual = bpy.context.scene.frame_current
            bone_jaw =armature.pose.bones[BONE_NAME]
            bone_brow_l =armature.pose.bones["ACT-Lips_Corner.L"]
            bone_brow_r =armature.pose.bones["ACT-Lips_Corner.R"]
            rangex = twent_key[1]-twent_key[0] + 1
            for i in range(rangex):
                current_frame = twent_key[0] + i
                scene.frame_set(current_frame)
                if i == 0:
                    offset_jaw = bone_jaw.rotation_euler.x
                    base_pos = bone_brow_l.location.x
                    
                    v_ini_final = offset_jaw*force
                    po_ini_ctrl = bone_brow_l.location.x
                    pf = (offset_jaw*force) - (v_ini_final - po_ini_ctrl)
                    
                    bone_brow_l.location.x = pf
                    bone_brow_l.keyframe_insert(
                        data_path="location",
                        index=0,
                        frame=current_frame
                    )
                    bone_brow_r.location.x = pf*(-1)
                    bone_brow_r.keyframe_insert(
                        data_path="location",
                        index=0,
                        frame=current_frame
                    )
                
                else: 
                    offset_jaw = bone_jaw.rotation_euler.x 
                    pf = (offset_jaw*force) - (v_ini_final - po_ini_ctrl)
                    bone_brow_l.location.x  = pf
                    bone_brow_l.keyframe_insert(data_path="location", index=0 ,frame=current_frame)
                    
                    bone_brow_r.location.x  = pf*(-1)
                    bone_brow_r.keyframe_insert(data_path="location", index=0 ,frame=current_frame)
            scene.frame_set(frame_actual)
    elif lista[0] == "offset_frame": 
        frame_actual = bpy.context.scene.frame_current
        bpy.context.scene.frame_set(frame_actual- 40)

    elif lista[0] == "start_key":
        frame_actual = bpy.context.scene.frame_current
        twent_key[0] = frame_actual 
        show_message_in_ui(str(frame_actual)) 
       
    elif lista[0] == "switch":
        if lista[1] :
            switch_rig_animation(lista[1])       
       
message_queue = queue.Queue()

def process_queue():
    # Procesa los mensajes en la cola y los muestra en la UI de Blender
    while not message_queue.empty():
        message = message_queue.get()
        if message[0]=="_":
            show_message_in_ui(message)
        else:    
            selCtrl(message)
    # Volver a llamar después de un intervalo corto
    return 0.1



def start_server():
    HOST = '127.0.0.1'
    PORT = 7002
    print("Iniciando servidor...")
    try:
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # 🔑 CLAVE PARA PODER REINICIAR
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        server.bind((HOST, PORT))
        server.listen(5)
    except Exception as e:
        message_queue.put(f"_Error al iniciar el servidor: {e}")
        return
    while True:
        try:
            client_socket, addr = server.accept()
            message = client_socket.recv(1024).decode('utf-8')
            if message == "cerrar":
                message_queue.put("_Se recibió el mensaje 'cerrar'. Cerrando servidor...")
                client_socket.close()
                server.close()
                break
                    
            else:
                message_queue.put(f"{message}")
                
            client_socket.close()
        except Exception as e:
            message_queue.put(f"_Error en el servidor: {e}")
            break

def go_server():
    server_thread = threading.Thread(target=start_server)
    server_thread.daemon = True
    server_thread.start()
    bpy.app.timers.register(process_queue)


# -------- Operador --------
class boton_server(bpy.types.Operator):
    bl_idname = "wm.boton_server_id"
    bl_label = "Presióname"

    def execute(self, context):
        go_server() 
        return {'FINISHED'}


# -------- Panel --------
class ventana_ejemplo(bpy.types.Panel):
    bl_label = "Mi ventana"
    bl_idname = "PANEL_EJEMPLO"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Ejemplo"

    def draw(self, context):
        layout = self.layout
        scene = context.scene

        layout.label(text="Hola desde Blender")
        layout.operator("wm.boton_server_id")


# -------- Registro --------
def register():
    bpy.utils.register_class(boton_server)
    bpy.utils.register_class(ventana_ejemplo)


def unregister():
   
    bpy.utils.unregister_class(ventana_ejemplo)
    bpy.utils.unregister_class(boton_server)


if __name__ == "__main__":
    register()
