import math
from os.path import lexists
import threading 
import socket
from types import MemberDescriptorType
import bpy
import json
import os
import queue
from bpy.ops.object import multires_reshape
from bpy_extras import anim_utils
    # ========= CONFIG =========
JSON_PATH = "/home/espiderman/Documents/cppApps/exporDataAudio/audio_data.json"
anim_path = "/home/espiderman/Documents/blender/scripts/lipSetup/data_anim.json"
body_ctrl_path = "/home/espiderman/Documents/blender/scripts/bodySetup/body_ctrl.json"
ARMATURE_NAME = "RIG-rain"
BONE_NAME = "MSTR-Jaw"
list_ctrl = []
bufer_keys = []
key_local = [5 , 1]
CHANNELS = {
    "location": 3,
    "rotation_euler": 3,
}
AXES = ["X", "Y", "Z"]
def full_machine_mode_c(keysx, modex, spine_mode): 
    temp_k_spine= [0 ,5, 10]
    template_keys_arm= [0 ,5, 10]
    scale_spine = -1
    modex = 1
    if spine_mode == 1 :
        scale_spine = 1
    elif spine_mode == 2 : 
        scale_spine = -1
    current_fr = keysx
    lista_name_ctrl = [list_ctrl[1], list_ctrl[4]]
    bones = get_bone_for_name(lista_name_ctrl)
    def di_frame(idx):
        frame=current_fr + temp_k_spine[idx] 
        return frame
    def fr_arm(idx):
        frame=current_fr + template_keys_arm[idx] 
        return frame
    local_tw_machine_simple("X",0.7,"rotation_euler",[bones[1]],di_frame(0) ,di_frame(0) + 2 ,di_frame(1))
    local_tw_machine_simple("X",0.5,"rotation_euler",[bones[1]],di_frame(1) ,di_frame(1) + 1,di_frame(2))
    #spine_ctrl 
    local_tw_machine_simple("X",0.7,"rotation_euler",[bones[0]],di_frame(0) ,di_frame(0) + (2*scale_spine) -2,di_frame(1))
    local_tw_machine_simple("X",0.5,"rotation_euler",[bones[0]],di_frame(1) ,di_frame(1) + (2*scale_spine) -2,di_frame(2))
    local_tw_machine_simple("Y",0.7,"location",[bones[0]],di_frame(0) ,di_frame(0) + (1*scale_spine) -1,di_frame(1))
    local_tw_machine_simple("Y",0.5,"location",[bones[0]],di_frame(1) ,di_frame(1) + (1*scale_spine) -1,di_frame(2))
    lista_arm = []
    lista_fingers = list_ctrl[5:23]
    r_ctrl = []
    for i in lista_fingers : 
        r_nam = i.replace(".L" , ".R")
        r_ctrl.append(r_nam)
            
    if r_switch == 0 :
        lista_arm = lista_fingers
        list_arm_flip = r_ctrl
    else : 
        lista_arm = r_ctrl
        list_arm_flip =lista_fingers 
    bones_arm = get_bone_for_name(lista_arm)
    bt_w_a = [(0.7,0.5), (2,1)]    
    for i in bones_arm:
        for u in range(2) :
            if i.name == lista_arm[0] :
                local_tw_machine_simple("Z", bt_w_a[0][u], "location" , [i] , fr_arm(u)+ 1, fr_arm(0) + bt_w_a[1][u]+ 1, fr_arm(u+1)+1)
            elif i.name == lista_arm[1] :
                local_tw_machine_simple("X", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 2, fr_arm(0) + bt_w_a[1][u]+2, fr_arm(u+1)+2)
                local_tw_machine_simple("Y", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 2, fr_arm(0) + bt_w_a[1][u]+2, fr_arm(u+1)+2)
                local_tw_machine_simple("Z", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 2, fr_arm(0) + bt_w_a[1][u]+2, fr_arm(u+1)+2)
            elif i.name == lista_arm[2] :
                local_tw_machine_simple("X", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 4, fr_arm(0) + bt_w_a[1][u]+4, fr_arm(u+1)+4)
            elif i.name == lista_arm[3] :
                local_tw_machine_simple("X", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 6, fr_arm(0) + bt_w_a[1][u]+6, fr_arm(u+1)+6)
                local_tw_machine_simple("Y", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 6, fr_arm(0) + bt_w_a[1][u]+6, fr_arm(u+1)+6)
                local_tw_machine_simple("Z", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 6, fr_arm(0) + bt_w_a[1][u]+6, fr_arm(u+1)+6)
            else:
                local_tw_machine_simple("X", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 7, fr_arm(0) + bt_w_a[1][u]+7, fr_arm(u+1)+7)
                   
    list_arm_flip.append(list_ctrl[0])
    list_arm_flip.append(list_ctrl[1])
    bones_arm_left = get_bone_for_name(list_arm_flip)
    for i in bones_arm_left:
        for u in range(2) :
            if i.name == list_arm_flip[-1] :
                local_tw_machine_simple("Z", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 4, fr_arm(0) + bt_w_a[1][u]+4, fr_arm(u+1)+4)
            elif i.name == list_arm_flip[-2] :
                local_tw_machine_simple("Z", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 6, fr_arm(0) + bt_w_a[1][u]+6, fr_arm(u+1)+6)
            elif i.name == list_arm_flip[0] :
                local_tw_machine_simple("Z", bt_w_a[0][u], "location" , [i] , fr_arm(u)+ 5, fr_arm(0) + bt_w_a[1][u]+5, fr_arm(u+1)+5)
            elif i.name == list_arm_flip[1] :
                local_tw_machine_simple("X", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 6, fr_arm(0) + bt_w_a[1][u]+6, fr_arm(u+1)+6)
                local_tw_machine_simple("Y", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 6, fr_arm(0) + bt_w_a[1][u]+6, fr_arm(u+1)+6)
                local_tw_machine_simple("Z", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 6, fr_arm(0) + bt_w_a[1][u]+6, fr_arm(u+1)+6)
            elif i.name == list_arm_flip[2] :
                local_tw_machine_simple("X", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 8, fr_arm(0) + bt_w_a[1][u]+8, fr_arm(u+1)+8)
            elif i.name == list_arm_flip[3] :
                local_tw_machine_simple("X", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 10, fr_arm(0) + bt_w_a[1][u]+10, fr_arm(u+1)+10)
                local_tw_machine_simple("Y", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 10, fr_arm(0) + bt_w_a[1][u]+10, fr_arm(u+1)+10)
                local_tw_machine_simple("Z", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 10, fr_arm(0) + bt_w_a[1][u]+10, fr_arm(u+1)+10)
            else: 
                local_tw_machine_simple("X", bt_w_a[0][u], "rotation_euler" , [i] , fr_arm(u)+ 11, fr_arm(0) + bt_w_a[1][u]+11, fr_arm(u+1)+11)
    """ 
    for u in range(len(template_keys_arm) - 1):
        for i in bones_arm_left :
            if i.name == list_arm_flip[-1] :
                local_simple_machine(current_fr+ template_keys_arm[u] + 4, current_fr + template_keys_arm[u + 1] + 4, [i] , "Z" , "rotation_euler") 
            elif i.name == list_arm_flip[-2] :
                local_simple_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "Z" , "rotation_euler") 
            elif i.name == list_arm_flip[0] :
                local_simple_machine(current_fr+ template_keys_arm[u] + 5, current_fr + template_keys_arm[u + 1] + 5, [i] , "Z" , "location") 
            elif i.name == list_arm_flip[1] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "X" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "Y" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "Z" , "rotation_euler") 
            elif i.name == list_arm_flip[2] :
                local_simple_machine(current_fr+ template_keys_arm[u] + 8, current_fr + template_keys_arm[u + 1] + 8, [i] , "X" , "rotation_euler") 
            elif i.name == list_arm_flip[3] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 10, current_fr + template_keys_arm[u + 1] + 10, [i] , "X" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 10, current_fr + template_keys_arm[u + 1] + 10, [i] , "Y" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 10, current_fr + template_keys_arm[u + 1] + 10, [i] , "Z" , "rotation_euler") 
            else:
                local_simple_machine(current_fr+ template_keys_arm[u] + 11, current_fr + template_keys_arm[u + 1] + 11, [i] , "X" , "rotation_euler") 
    """ 

def full_machine_mode_a(keysx, modex, spine_mode): 
    if modex == 1 :
        temp_k_spine= [0 ,4, 9 , 15]
        template_keys_arm= [0 , 3 , 8]
    elif modex == 2 :
        temp_k_spine= [0 , 3 , 8]
        template_keys_arm= [0 ,4, 9 , 15]  
    if spine_mode == 1: 
        scale_spine = 1
    elif spine_mode == 2 :
        scale_spine = -1
    current_fr = keysx
    lista_name_ctrl = [list_ctrl[1], list_ctrl[4]]
    bones = get_bone_for_name(lista_name_ctrl)
    for u in range(len(temp_k_spine) - 1):
        local_tercios_machine(current_fr + temp_k_spine[u] , current_fr + temp_k_spine[u + 1] , [bones[1]], "X" , "rotation_euler" )
        local_tercios_machine(current_fr + temp_k_spine[u] + (2*scale_spine) , current_fr + temp_k_spine[u+1] + (2*scale_spine) , [bones[0]], "X" , "rotation_euler" )
        local_tercios_machine(current_fr + temp_k_spine[u] + (1*scale_spine) , current_fr + temp_k_spine[u + 1] + (1*scale_spine) , [bones[0]], "Y" , "location" )
            
    lista_arm = []
    lista_fingers = list_ctrl[5:23]
    r_ctrl = []
    for i in lista_fingers : 
        r_nam = i.replace(".L" , ".R")
        r_ctrl.append(r_nam)
            
    if r_switch == 0 :
        lista_arm = lista_fingers
        list_arm_flip = r_ctrl
    else : 
        lista_arm = r_ctrl
        list_arm_flip =lista_fingers 
    bones_arm = get_bone_for_name(lista_arm)
    for u in range(len(template_keys_arm) - 1):
        for i in bones_arm:
            if i.name == lista_arm[0] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 1, current_fr + template_keys_arm[u + 1] + 1, [i] , "Z" , "location") 
            elif i.name == lista_arm[1] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 2, current_fr + template_keys_arm[u + 1] + 2, [i] , "X" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 2, current_fr + template_keys_arm[u + 1] + 2, [i] , "Y" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 2, current_fr + template_keys_arm[u + 1] + 2, [i] , "Z" , "rotation_euler") 
            elif i.name == lista_arm[2] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 4, current_fr + template_keys_arm[u + 1] + 4, [i] , "X" , "rotation_euler") 
            elif i.name == lista_arm[3] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "X" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "Y" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "Z" , "rotation_euler") 
            else:
                local_tercios_machine(current_fr+ template_keys_arm[u] + 7, current_fr + template_keys_arm[u + 1] + 7, [i] , "X" , "rotation_euler") 
                    
    list_arm_flip.append(list_ctrl[0])
    list_arm_flip.append(list_ctrl[1])
    bones_arm_left = get_bone_for_name(list_arm_flip)
    for u in range(len(template_keys_arm) - 1):
        for i in bones_arm_left :
            if i.name == list_arm_flip[-1] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 4, current_fr + template_keys_arm[u + 1] + 4, [i] , "Z" , "rotation_euler") 
            elif i.name == list_arm_flip[-2] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "Z" , "rotation_euler") 
            elif i.name == list_arm_flip[0] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 5, current_fr + template_keys_arm[u + 1] + 5, [i] , "Z" , "location") 
            elif i.name == list_arm_flip[1] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "X" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "Y" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 6, current_fr + template_keys_arm[u + 1] + 6, [i] , "Z" , "rotation_euler") 
            elif i.name == list_arm_flip[2] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 8, current_fr + template_keys_arm[u + 1] + 8, [i] , "X" , "rotation_euler") 
            elif i.name == list_arm_flip[3] :
                local_tercios_machine(current_fr+ template_keys_arm[u] + 10, current_fr + template_keys_arm[u + 1] + 10, [i] , "X" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 10, current_fr + template_keys_arm[u + 1] + 10, [i] , "Y" , "rotation_euler") 
                local_tercios_machine(current_fr+ template_keys_arm[u] + 10, current_fr + template_keys_arm[u + 1] + 10, [i] , "Z" , "rotation_euler") 
            else:
                local_tercios_machine(current_fr+ template_keys_arm[u] + 11, current_fr + template_keys_arm[u + 1] + 11, [i] , "X" , "rotation_euler") 
def local_tw_machine_simple(axisx , bias , chanel, bone_obj,start,mid_frame,end):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    scene = bpy.context.scene
    if not anim_data or not anim_data.action:
        print("El armature no tiene acción")
        return

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )

    if not channelbag:
        print("No se encontró channelbag")
        return

    axis_index = AXIS_INDEX[axisx]

    processed = 0

    for bone in bone_obj:
        # Validación de rotación
        if chanel == "rotation_euler" and bone.rotation_mode != 'XYZ':
            continue

        data_path = bone.path_from_id(chanel)
        fcurve = None

        for fc in channelbag.fcurves:
            if fc.data_path == data_path and fc.array_index == axis_index:
                fcurve = fc
                break

        if not fcurve:
            continue

        scene.frame_set(start)
        prev_val = getattr(bone, chanel)[axis_index]
        scene.frame_set(end)
        next_val = getattr(bone, chanel)[axis_index]

        tween_val = prev_val + (next_val - prev_val) * bias
        # Aplicar valor
        if chanel == "rotation_euler":
            bone.rotation_euler[axis_index] = tween_val
        elif chanel == "location":
            bone.location[axis_index] = tween_val

        # Insertar key
        scene.frame_set(mid_frame)
        # Aplicar valor
        if chanel == "rotation_euler":
            bone.rotation_euler[axis_index] = tween_val
        elif chanel == "location":
            bone.location[axis_index] = tween_val

        bone.keyframe_insert(
            data_path=chanel,
            index=axis_index,
            frame=mid_frame
        )

        processed += 1
    
def local_tw_machine(axisx , bias , chanel, bone_obj):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    scene = bpy.context.scene
    current_frame = scene.frame_current

    if not anim_data or not anim_data.action:
        print("El armature no tiene acción")
        return

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )

    if not channelbag:
        print("No se encontró channelbag")
        return

    axis_index = AXIS_INDEX[axisx]

    processed = 0

    for bone in bone_obj:
        # Validación de rotación
        if chanel == "rotation_euler" and bone.rotation_mode != 'XYZ':
            continue

        data_path = bone.path_from_id(chanel)
        fcurve = None

        for fc in channelbag.fcurves:
            if fc.data_path == data_path and fc.array_index == axis_index:
                fcurve = fc
                break

        if not fcurve:
            continue

        prev_kp = None
        next_kp = None

        for kp in fcurve.keyframe_points:
            if kp.co.x < current_frame:
                prev_kp = kp
            elif kp.co.x > current_frame:
                next_kp = kp
                break

        if not prev_kp or not next_kp:
            continue

        prev_val = prev_kp.co.y
        next_val = next_kp.co.y

        tween_val = prev_val + (next_val - prev_val) * bias

        # Aplicar valor
        if chanel == "rotation_euler":
            bone.rotation_euler[axis_index] = tween_val
        elif chanel == "location":
            bone.location[axis_index] = tween_val

        # Insertar key
        bone.keyframe_insert(
            data_path=chanel,
            index=axis_index,
            frame=current_frame
        )

        processed += 1

def local_tercios_machine(start, end , list_bones, axisx , attr):
    scene = bpy.context.scene
    it_a , it_b = dividir_en_tres_enteros(start, end) 
    bpy.context.scene.frame_set(it_a)
    local_tw_machine(axisx,0.2,attr,list_bones)
    bpy.context.scene.frame_set(it_b)
    local_tw_machine(axisx,0.8,attr,list_bones)

def full_template_keys_c(modex): 
    scene = bpy.context.scene
    current_frame = bpy.context.scene.frame_current
    ctrl_spine = [list_ctrl[1] , list_ctrl[4]]
    bones_ctrl = get_bone_for_name(ctrl_spine)
    if modex == 1 :
        template_keys_arm= [0 , 5, 10]
        template_keys_spine= [0 ,5, 10]
    for u in template_keys_spine:
        for bone in bones_ctrl:
            if bone.name == list_ctrl[1] : 
                local_frame = int(current_frame + u) 
                scene.frame_set(local_frame)
                bone.keyframe_insert(data_path="rotation_euler", index=0, frame=local_frame)
            if bone.name == list_ctrl[4] : 
                local_frame_a = int(current_frame + u - 2) 
                scene.frame_set(local_frame_a)
                bone.keyframe_insert(data_path="rotation_euler", index=0, frame=local_frame_a)
                local_frame_a = int(current_frame + u - 2 + 1) 
                scene.frame_set(local_frame_a)
                bone.keyframe_insert(data_path="location", index=1, frame=local_frame_a)
    lista_arm = []
    lista_fingers = list_ctrl[5:23]
    r_ctrl = []
    for i in lista_fingers : 
        r_nam = i.replace(".L" , ".R")
        r_ctrl.append(r_nam)
            
    if r_switch == 0 :
        lista_arm = lista_fingers
        list_arm_flip = r_ctrl
    else : 
        lista_arm = r_ctrl
        list_arm_flip =lista_fingers 
            
    bones_arm = get_bone_for_name(lista_arm)
    for u in template_keys_arm :
        for i in bones_arm:
        
            if i.name == lista_arm[0] :
                final_frame = int(current_frame + u + 1) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="location", index=2, frame=final_frame)
            elif i.name == lista_arm[1] :
                final_frame = int(current_frame + u + 2) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            elif i.name == lista_arm[2] :
                final_frame = int(current_frame + u + 4) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
            elif i.name == lista_arm[3] :
                final_frame = int(current_frame + u + 6) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            else:
                final_frame = int(current_frame + u + 7) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
    
    list_arm_flip.append(list_ctrl[0])
    list_arm_flip.append(list_ctrl[1])
    bones_arm_left = get_bone_for_name(list_arm_flip)
    for u in template_keys_arm :
        for i in bones_arm_left :
            if i.name == list_arm_flip[-1] :
                final_frame = int(current_frame + u + 4) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
                    
            elif i.name == list_arm_flip[-2] :
                final_frame = int(current_frame + u + 6) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            elif i.name == list_arm_flip[0] :
                final_frame = int(current_frame + u + 5) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="location", index=2, frame=final_frame)
            elif i.name == list_arm_flip[1] :
                final_frame = int(current_frame + u + 6) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            elif i.name == list_arm_flip[2] :
                final_frame = int(current_frame + u + 8) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
            elif i.name == list_arm_flip[3] :
                final_frame = int(current_frame + u + 10) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            else:
                final_frame = int(current_frame + u + 11) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)

def full_template_keys_a(modex): 
    scene = bpy.context.scene
    current_frame = bpy.context.scene.frame_current
    ctrl_spine = [list_ctrl[1] , list_ctrl[4]]
    bones_ctrl = get_bone_for_name(ctrl_spine)
    if modex == 1 :
        template_keys_spine= [0 ,4, 9 , 15]
        template_keys_arm= [0 , 3 , 8]
    elif modex == 2 :
        template_keys_spine= [0 , 3 , 8]
        template_keys_arm= [0 ,4, 9 , 15]
    for u in template_keys_spine:
        for bone in bones_ctrl:
            if bone.name == list_ctrl[1] : 
                local_frame = int(current_frame + u) 
                scene.frame_set(local_frame)
                bone.keyframe_insert(data_path="rotation_euler", index=0, frame=local_frame)
            if bone.name == list_ctrl[4] : 
                local_frame_a = int(current_frame + u + 2) 
                scene.frame_set(local_frame_a)
                bone.keyframe_insert(data_path="rotation_euler", index=0, frame=local_frame_a)
                local_frame_a = int(current_frame + u + 2 - 1) 
                scene.frame_set(local_frame_a)
                bone.keyframe_insert(data_path="location", index=1, frame=local_frame_a)
    lista_arm = []
    lista_fingers = list_ctrl[5:23]
    r_ctrl = []
    for i in lista_fingers : 
        r_nam = i.replace(".L" , ".R")
        r_ctrl.append(r_nam)
            
    if r_switch == 0 :
        lista_arm = lista_fingers
        list_arm_flip = r_ctrl
    else : 
        lista_arm = r_ctrl
        list_arm_flip =lista_fingers 
            
    bones_arm = get_bone_for_name(lista_arm)
    for u in template_keys_arm :
        for i in bones_arm:
        
            if i.name == lista_arm[0] :
                final_frame = int(current_frame + u + 1) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="location", index=2, frame=final_frame)
            elif i.name == lista_arm[1] :
                final_frame = int(current_frame + u + 2) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            elif i.name == lista_arm[2] :
                final_frame = int(current_frame + u + 4) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
            elif i.name == lista_arm[3] :
                final_frame = int(current_frame + u + 6) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            else:
                final_frame = int(current_frame + u + 7) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
    
    list_arm_flip.append(list_ctrl[0])
    list_arm_flip.append(list_ctrl[1])
    bones_arm_left = get_bone_for_name(list_arm_flip)
    for u in template_keys_arm :
        for i in bones_arm_left :
            if i.name == list_arm_flip[-1] :
                final_frame = int(current_frame + u + 4) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            elif i.name == list_arm_flip[-2] :
                final_frame = int(current_frame + u + 6) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            elif i.name == list_arm_flip[0] :
                final_frame = int(current_frame + u + 5) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="location", index=2, frame=final_frame)
            elif i.name == list_arm_flip[1] :
                final_frame = int(current_frame + u + 6) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            elif i.name == list_arm_flip[2] :
                final_frame = int(current_frame + u + 8) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
            elif i.name == list_arm_flip[3] :
                final_frame = int(current_frame + u + 10) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            else:
                final_frame = int(current_frame + u + 11) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)

def full_template_keys_b(modex): 
    scene = bpy.context.scene
    current_frame = bpy.context.scene.frame_current
    ctrl_spine = [list_ctrl[1] , list_ctrl[4]]
    bones_ctrl = get_bone_for_name(ctrl_spine)
    if modex == 1 :
        template_keys_spine= [0 ,4, 9 , 15]
        template_keys_arm= [0 , 3 , 8]
    elif modex == 2 :
        template_keys_spine= [0 , 3 , 8]
        template_keys_arm= [0 ,4, 9 , 15]
    for u in template_keys_spine:
        for bone in bones_ctrl:
            if bone.name == list_ctrl[1] : 
                local_frame = int(current_frame + u) 
                scene.frame_set(local_frame)
                bone.keyframe_insert(data_path="rotation_euler", index=0, frame=local_frame)
            if bone.name == list_ctrl[4] : 
                local_frame_a = int(current_frame + u - 2) 
                scene.frame_set(local_frame_a)
                bone.keyframe_insert(data_path="rotation_euler", index=0, frame=local_frame_a)
                local_frame_a = int(current_frame + u - 2 + 1) 
                scene.frame_set(local_frame_a)
                bone.keyframe_insert(data_path="location", index=1, frame=local_frame_a)
    lista_arm = []
    lista_fingers = list_ctrl[5:23]
    r_ctrl = []
    for i in lista_fingers : 
        r_nam = i.replace(".L" , ".R")
        r_ctrl.append(r_nam)
            
    if r_switch == 0 :
        lista_arm = lista_fingers
        list_arm_flip = r_ctrl
    else : 
        lista_arm = r_ctrl
        list_arm_flip =lista_fingers 
            
    bones_arm = get_bone_for_name(lista_arm)
    for u in template_keys_arm :
        for i in bones_arm:
        
            if i.name == lista_arm[0] :
                final_frame = int(current_frame + u + 1) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="location", index=2, frame=final_frame)
            elif i.name == lista_arm[1] :
                final_frame = int(current_frame + u + 2) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            elif i.name == lista_arm[2] :
                final_frame = int(current_frame + u + 4) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
            elif i.name == lista_arm[3] :
                final_frame = int(current_frame + u + 6) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            else:
                final_frame = int(current_frame + u + 7) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
    
    list_arm_flip.append(list_ctrl[0])
    list_arm_flip.append(list_ctrl[1])
    bones_arm_left = get_bone_for_name(list_arm_flip)
    for u in template_keys_arm :
        for i in bones_arm_left :
            if i.name == list_arm_flip[-1] :
                final_frame = int(current_frame + u + 4) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            elif i.name == list_arm_flip[-2] :
                final_frame = int(current_frame + u + 6) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
                    
            elif i.name == list_arm_flip[0] :
                final_frame = int(current_frame + u + 5) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="location", index=2, frame=final_frame)
            elif i.name == list_arm_flip[1] :
                final_frame = int(current_frame + u + 6) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            elif i.name == list_arm_flip[2] :
                final_frame = int(current_frame + u + 8) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
            elif i.name == list_arm_flip[3] :
                final_frame = int(current_frame + u + 10) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=final_frame)
            else:
                final_frame = int(current_frame + u + 11) 
                scene.frame_set(final_frame)
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=final_frame)
                
def force_use_xyz_rotation(): 
    obj = bpy.context.object

    if obj and obj.type == 'ARMATURE':
        for bone in bpy.context.selected_pose_bones:
            if bone.rotation_mode != 'XYZ':
                bone.rotation_mode = 'XYZ'
            
def tween_get_extremes_all():
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    scene = bpy.context.scene
    current_frame = scene.frame_current
    extremos = []
    twen_tuple = []
    if not anim_data or not anim_data.action:
        return 0

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )
    if not channelbag:
        return 0

    processed = 0

    for bone in obj.pose.bones:
        if not bone.select:
            continue

        # Validación rotación
        if bone.rotation_mode != 'XYZ':
            rot_allowed = False
        else:
            rot_allowed = True

        for channel, size in CHANNELS.items():
            if channel == "rotation_euler" and not rot_allowed:
                continue

            data_path = bone.path_from_id(channel)

            for axis_index in range(size):
                fcurve = None
                for fc in channelbag.fcurves:
                    if fc.data_path == data_path and fc.array_index == axis_index:
                        fcurve = fc
                        break

                if not fcurve:
                    continue

                prev_kp = None
                next_kp = None
                for kp in fcurve.keyframe_points:
                    if kp.co.x < current_frame:
                        prev_kp = kp
                        start_value= prev_kp.co.x
                    elif kp.co.x > current_frame:
                        next_kp = kp
                        end_value= next_kp.co.x
                        break
                if not prev_kp :
                    start_value = -1
                if not next_kp:
                    end_value = -1
                value_tuple = (start_value , end_value)
                twen_tuple.append(value_tuple) 
                   
                if not prev_kp or not next_kp:
                    continue
                prev_val = prev_kp.co.y
                next_val = next_kp.co.y
                if abs(prev_val - next_val) ==  0:
                    continue
                        
                processed += 1
        break

    izq = [x[0] for x in twen_tuple if x[0] <= current_frame]
    mas_cercano_izq = max(izq) if izq else None
    der = [x[1] for x in twen_tuple if x[1] >= current_frame]
    mas_cercano_der = min(der) if der else None
    extremos.append(mas_cercano_izq) 
    extremos.append(mas_cercano_der) 
    return extremos 

            
def get_range_key_all(channel,axis_index,start_frame,end_frame):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    extremos = []
    if not anim_data or not anim_data.action:
        return 0

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )
    if not channelbag:
        return 0

    for bone in obj.pose.bones:
        if not bone.select:
            continue

        fcurve = None
        data_path = bone.path_from_id(channel)
        for fc in channelbag.fcurves:
            if fc.data_path == data_path and fc.array_index == axis_index:
                fcurve = fc
        if not fcurve:
            continue

        for kp in fcurve.keyframe_points:
            if start_frame <= kp.co.x <= end_frame:
                extremos.append(kp.co.x)
               
        break
    return extremos 


        
def tween_selected_bones_all(bias=0.5):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    scene = bpy.context.scene
    current_frame = scene.frame_current

    if not anim_data or not anim_data.action:
        return 0

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )
    if not channelbag:
        return 0

    processed = 0

    for bone in obj.pose.bones:
        if not bone.select:
            continue

        # Validación rotación
        if bone.rotation_mode != 'XYZ':
            rot_allowed = False
        else:
            rot_allowed = True

        for channel, size in CHANNELS.items():
            if channel == "rotation_euler" and not rot_allowed:
                continue

            data_path = bone.path_from_id(channel)

            for axis_index in range(size):
                fcurve = None
                for fc in channelbag.fcurves:
                    if fc.data_path == data_path and fc.array_index == axis_index:
                        fcurve = fc
                        break

                if not fcurve:
                    continue

                prev_kp = None
                next_kp = None

                for kp in fcurve.keyframe_points:
                    if kp.co.x < current_frame:
                        prev_kp = kp
                    elif kp.co.x > current_frame:
                        next_kp = kp
                        break

                if not prev_kp or not next_kp:
                    continue

                prev_val = prev_kp.co.y
                next_val = next_kp.co.y

                # 🔥 Evitar tweens inútiles
                if abs(prev_val - next_val) ==  0:
                    continue

                tween_val = prev_val + (next_val - prev_val) * bias

                # Aplicar valor
                if channel == "location":
                    bone.location[axis_index] = tween_val
                elif channel == "rotation_euler":
                    bone.rotation_euler[axis_index] = tween_val

                bone.keyframe_insert(
                    data_path=channel,
                    index=axis_index,
                    frame=current_frame
                )

                processed += 1

    return processed

def copy_keys_selected(channel, axis, start_frame, end_frame):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data

    if not anim_data or not anim_data.action:
        return []

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )
    if not channelbag:
        return []

    axis_index = AXIS_INDEX[axis]
    buffer = []

    for bone in obj.pose.bones:
        if not bone.select:
            continue

        if channel == "rotation_euler" and bone.rotation_mode != 'XYZ':
            continue

        data_path = bone.path_from_id(channel)
        fcurve = None

        for fc in channelbag.fcurves:
            if fc.data_path == data_path and fc.array_index == axis_index:
                fcurve = fc
                break

        if not fcurve:
            continue

        keys = []
        for kp in fcurve.keyframe_points:
            frame = kp.co.x
            if start_frame <= frame <= end_frame:
                keys.append((frame, kp.co.y))
        if keys:
            buffer.append({
                "bone": bone.name,
                "channel": channel,
                "axis": axis_index,
                "keys": keys
            })
         
    return buffer

def paste_keys(buffer, target_frame):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data

    if not anim_data or not anim_data.action:
        return 0

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )
    if not channelbag:
        return 0

    pasted = 0

    for item in buffer:
        bone_name = item["bone"]
        channel = item["channel"]
        axis_index = item["axis"]
        keys = item["keys"]
        
        if bone_name not in obj.pose.bones:
            continue

        bone = obj.pose.bones[bone_name]
        data_path = bone.path_from_id(channel)

        # Buscar o crear fcurve
        fcurve = None
        for fc in channelbag.fcurves:
            if fc.data_path == data_path and fc.array_index == axis_index:
                fcurve = fc
                break

        if not fcurve:
            fcurve = channelbag.fcurves.new(
                data_path=data_path,
                index=axis_index
            )

        offset = target_frame - keys[0][0]

        for frame, value in keys:
            fcurve.keyframe_points.insert(
                frame + offset,
                value,
                
                options={'FAST'}
            )
            pasted += 1

        fcurve.update()

    return pasted

def dividir_en_tres_enteros(a, b):
    paso = (b - a) / 3
    p1 = round(a + paso)
    p2 = round(a + 2 * paso)
    return p1, p2


def copy_keys_by_order(channel, axis, start_frame, end_frame):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data

    if not anim_data or not anim_data.action:
        return []

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )
    if not channelbag:
        return []

    axis_index = AXIS_INDEX[axis]

    # Orden de selección (MUY importante)
    selected_bones = [b for b in obj.pose.bones if b.select]

    buffer = []

    for bone in selected_bones:
        if channel == "rotation_euler" and bone.rotation_mode != 'XYZ':
            buffer.append({"keys": []})
            continue

        data_path = bone.path_from_id(channel)
        fcurve = None

        for fc in channelbag.fcurves:
            if fc.data_path == data_path and fc.array_index == axis_index:
                fcurve = fc
                break

        keys = []
        if fcurve:
            for kp in fcurve.keyframe_points:
                frame = kp.co.x
                if start_frame <= frame <= end_frame:
                    keys.append((frame, kp.co.y))

        buffer.append({"keys": keys})

    return buffer , keys
       
def copy_curve_single(attr , axis , data_keys, force):
        scene = bpy.context.scene
        armature = bpy.data.objects[ARMATURE_NAME]
        selected_bones = [b for b in armature.pose.bones if b.select]
        # bone_sel = selected_bones[0]
        frame_actual = bpy.context.scene.frame_current
        frame_offset = int(frame_actual - data_keys[0][0]) 
        idx = AXIS_INDEX[axis]
                                
        for bone_sel in selected_bones : 
            for i in data_keys :
                next_frame = int(i[0]) + frame_offset
                scene.frame_set(next_frame)
                if i[0] == data_keys[0][0]:
                    offset_jaw = i[1]
                    base_pos = getattr(bone_sel, attr)[idx]
                    
                    v_ini_final = offset_jaw*force
                    po_ini_ctrl = getattr(bone_sel , attr)[idx]
                    pf = (offset_jaw*force) - (v_ini_final - po_ini_ctrl)
                    
                    set_value_attr(bone_sel,attr, idx , pf)
                    bone_sel.keyframe_insert(
                        data_path=attr,
                        index=idx,
                        frame= next_frame 
                    )
                else: 
                    offset_jaw = i[1] 
                    pf = (offset_jaw*force) - (v_ini_final - po_ini_ctrl)
                    set_value_attr(bone_sel,attr, idx , pf)
                    bone_sel.keyframe_insert(data_path=attr, index=idx ,frame=next_frame)
                  
def paste_keys_by_order(buffer, channel, axis, target_frame,negative):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    if negative == 0: 
        invert = 1
    else :
        invert = -1
    if not anim_data or not anim_data.action:
        return 0

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )
    if not channelbag:
        return 0

    axis_index = AXIS_INDEX[axis]

    selected_bones = [b for b in obj.pose.bones if b.select]

    if len(selected_bones) != len(buffer):
        raise ValueError("El número de huesos seleccionados no coincide con el buffer")

    pasted = 0

    for bone, item in zip(selected_bones, buffer):
        keys = item["keys"]
        if not keys:
            continue

        if channel == "rotation_euler" and bone.rotation_mode != 'XYZ':
            continue

        data_path = bone.path_from_id(channel)

        # Buscar o crear fcurve
        fcurve = None
        for fc in channelbag.fcurves:
            if fc.data_path == data_path and fc.array_index == axis_index:
                fcurve = fc
                break

        if not fcurve:
            fcurve = channelbag.fcurves.new(
                data_path=data_path,
                index=axis_index
            )

        offset = target_frame - keys[0][0]
        
        for frame, value in keys:
            fcurve.keyframe_points.insert(
                frame + offset,
                value*invert,
                options={'FAST'}
            )
            pasted += 1

        fcurve.update()

    return pasted


def set_value_json(path , key,value):
    with open(path , "r") as f:
        data = json.load(f)
    data[key] = value 
    with open(path, "w" , encoding = "utf-8") as f :
        json.dump(data , f , indent= 4 , ensure_ascii = False)
def get_value_json(path , key):
    with open(path , "r") as f:
        data = json.load(f)
    value =data[key]    
    return value 
def set_value_attr(bone,attr, idx , value) :
    vec = list(getattr(bone , attr))
    vec[idx] = value
    setattr(bone,attr, vec)
    
def switch_rig_animation(rig):
    global ARMATURE_NAME,BONE_NAME, list_ctrl
    if rig == "rain" :
        ARMATURE_NAME = "RIG-rain"
        BONE_NAME = "MSTR-Jaw"
        list_ctrl = get_value_json(body_ctrl_path,"rain" ) 
    elif rig == "snow" :
        ARMATURE_NAME = "RIG-Snow"
        list_ctrl = get_value_json(body_ctrl_path,"snow" ) 
        
switch_rig_animation("rain")    
 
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
                pb.select = False
                pb.hide = True
def get_bone_for_name(lista):
    obj = bpy.context.object
    bonex = []
    if obj and obj.type == 'ARMATURE':
        if bpy.context.mode != 'POSE':
            bpy.ops.object.mode_set(mode='POSE')
        for pb in obj.pose.bones:
            if pb.name in lista:
                bonex.append(pb)
    return bonex
def get_bone_select():
    obj = bpy.context.object
    sel_bone = []
    if obj and obj.type == 'ARMATURE':
        if bpy.context.mode != 'POSE':
            bpy.ops.object.mode_set(mode='POSE')
        for pb in obj.pose.bones:
            if pb.select:  # condición de selección
                sel_bone.append(pb)
    return sel_bone         
    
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


def remove_betwen(start_frame, end_frame):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    bone_name = BONE_NAME

    if anim_data and anim_data.action:
        channelbag = anim_utils.action_get_channelbag_for_slot(
            anim_data.action, anim_data.action_slot
        )
        if channelbag:
            for fcurve in channelbag.fcurves:
                if (
                    fcurve.data_path == f'pose.bones["{bone_name}"].rotation_euler'
                    and fcurve.array_index == 0
                ):
                    # Recorremos los keyframes por índice en orden inverso
                    for i in range(len(fcurve.keyframe_points) - 1, -1, -1):
                        kp = fcurve.keyframe_points[i]
                        if start_frame < kp.co.x < end_frame:
                            fcurve.keyframe_points.remove(kp)
                fcurve.update()
        print("Keyframes eliminados correctamente.")
    else:
        print("No hay animación o acción asignada.")

AXIS_INDEX = {"X": 0, "Y": 1, "Z": 2}


def tween_selected_bones(axisx , bias , chanel):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    scene = bpy.context.scene
    current_frame = scene.frame_current

    if not anim_data or not anim_data.action:
        print("El armature no tiene acción")
        return

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )

    if not channelbag:
        print("No se encontró channelbag")
        return

    axis_index = AXIS_INDEX[axisx]

    processed = 0

    for bone in obj.pose.bones:
        if not bone.select:
            continue

        # Validación de rotación
        if chanel == "rotation_euler" and bone.rotation_mode != 'XYZ':
            continue

        data_path = bone.path_from_id(chanel)
        fcurve = None

        for fc in channelbag.fcurves:
            if fc.data_path == data_path and fc.array_index == axis_index:
                fcurve = fc
                break

        if not fcurve:
            continue

        prev_kp = None
        next_kp = None

        for kp in fcurve.keyframe_points:
            if kp.co.x < current_frame:
                prev_kp = kp
            elif kp.co.x > current_frame:
                next_kp = kp
                break

        if not prev_kp or not next_kp:
            continue

        prev_val = prev_kp.co.y
        next_val = next_kp.co.y

        tween_val = prev_val + (next_val - prev_val) * bias

        # Aplicar valor
        if chanel == "rotation_euler":
            bone.rotation_euler[axis_index] = tween_val
        elif chanel == "location":
            bone.location[axis_index] = tween_val

        # Insertar key
        bone.keyframe_insert(
            data_path=chanel,
            index=axis_index,
            frame=current_frame
        )

        processed += 1


def get_extreme_frames_selected_bones(axisx, chanel):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    scene = bpy.context.scene
    current_frame = scene.frame_current

    if not anim_data or not anim_data.action:
        return None

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )

    if not channelbag:
        return None

    axis_index = AXIS_INDEX[axisx]

    results = []

    for bone in obj.pose.bones:
        if not bone.select:
            continue

        if chanel == "rotation_euler" and bone.rotation_mode != 'XYZ':
            continue

        data_path = bone.path_from_id(chanel)
        fcurve = None

        for fc in channelbag.fcurves:
            if fc.data_path == data_path and fc.array_index == axis_index:
                fcurve = fc
                break

        if not fcurve:
            continue

        prev_kp = None
        next_kp = None

        for kp in fcurve.keyframe_points:
            if kp.co.x < current_frame:
                prev_kp = kp
            elif kp.co.x > current_frame:
                next_kp = kp
                break

        if not prev_kp or not next_kp:
            continue

        start = int(prev_kp.co.x)
        end = int(next_kp.co.x)

        results.append((start, end))

    return results
def get_extremos_all_keys(channel, axis):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    current_frame = bpy.context.scene.frame_current
    extremos = []
    if not anim_data or not anim_data.action:
        show_message_in_ui("El armature no tiene acción")
        return

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )

    if not channelbag:
        show_message_in_ui("No se encontró channelbag")
        return

    axis_index = AXIS_INDEX[axis]

    results = []

    for bone in obj.pose.bones:
        if not bone.select:
            continue

        # Validación para rotación
        if channel == "rotation_euler" and bone.rotation_mode != 'XYZ':
            continue

        data_path = bone.path_from_id(channel)
        fcurve = None

        for fc in channelbag.fcurves:
            if fc.data_path == data_path and fc.array_index == axis_index:
                fcurve = fc
                break

        if not fcurve:
            continue

        prev_key = None
        next_key = None

        for kp in fcurve.keyframe_points:
            frame = kp.co.x
            if frame <= current_frame:
                prev_key = frame
            elif frame > current_frame:
                next_key = frame
                break

        if prev_key is None and next_key is None:
            continue

        results.append(
            f"{bone.name} | Prev: {prev_key} | Next: {next_key}"
        )

    if not results:
        show_message_in_ui("No se encontraron keys válidas")
        return 
        
    extremos.append(prev_key)
    extremos.append(next_key)
    return extremos

def get_extremos_single_keys(channel, axis):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    current_frame = bpy.context.scene.frame_current

    sel_bones = [pb for pb in obj.pose.bones if pb.select]
    if not sel_bones:
        return [None, None]

    bone = sel_bones[0]

    # Validación para rotación
    if channel == "rotation_euler" and bone.rotation_mode != 'XYZ':
        return [None, None]

    if not anim_data or not anim_data.action:
        return [None, None]

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )

    if not channelbag:
        return [None, None]

    axis_index = AXIS_INDEX[axis]
    data_path = bone.path_from_id(channel)

    fcurve = None
    for fc in channelbag.fcurves:
        if fc.data_path == data_path and fc.array_index == axis_index:
            fcurve = fc
            break

    if not fcurve:
        return [None, None]

    prev_key = None
    next_key = None

    for kp in fcurve.keyframe_points:
        frame = kp.co.x
        if frame <= current_frame:
            prev_key = frame
        elif frame > current_frame:
            next_key = frame
            break

    return [prev_key, next_key]

def offset_bones_keys(offse, list_bones, range_start, range_end):
    OFFSET = offse
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data

    BONES = list_bones
    bone_paths = [f'pose.bones["{name}"]' for name in BONES]

    if anim_data and anim_data.action:
        channelbag = anim_utils.action_get_channelbag_for_slot(
            anim_data.action, anim_data.action_slot
        )
        if channelbag:
            for fcurve in channelbag.fcurves:
                if any(fcurve.data_path.startswith(path) for path in bone_paths):
                    for kp in reversed(fcurve.keyframe_points):
                        if range_start <= kp.co.x <= range_end:
                            kp.co.x += OFFSET
                            kp.handle_left.x += OFFSET
                            kp.handle_right.x += OFFSET
                    fcurve.update()

def remove_keys_selected(channel, axis):
    obj = bpy.data.objects[ARMATURE_NAME]
    anim_data = obj.animation_data
    current_frame = bpy.context.scene.frame_current

    if not anim_data or not anim_data.action:
        return 0

    channelbag = anim_utils.action_get_channelbag_for_slot(
        anim_data.action, anim_data.action_slot
    )
    if not channelbag:
        return 0

    axis_index = AXIS_INDEX[axis]
    removed = 0

    for bone in obj.pose.bones:
        if not bone.select:
            continue

        # Validación para rotación
        if channel == "rotation_euler" and bone.rotation_mode != 'XYZ':
            continue

        data_path = bone.path_from_id(channel)

        for fcurve in channelbag.fcurves:
            if fcurve.data_path == data_path and fcurve.array_index == axis_index:
                for kp in reversed(fcurve.keyframe_points):
                    if abs(kp.co.x - current_frame) < 0.0001:
                        fcurve.keyframe_points.remove(kp)
                        removed += 1
                fcurve.update()
                break

    return removed

def show_message_in_ui(message):
    bpy.context.window_manager.popup_menu(
        lambda self, context: self.layout.label(text=message),
        title="Mensaje",
        icon="INFO",
    )


def apply_pose_selected(pose_buffer):
    obj = bpy.context.object
    scene = bpy.context.scene
    frame = scene.frame_current

    selected_bones = [b for b in obj.pose.bones if b.select]

    if len(selected_bones) != len(pose_buffer):
        raise ValueError("El número de huesos seleccionados no coincide")

    for bone, data in zip(selected_bones, pose_buffer):
        if not data:
            continue

        # Aplicar valores
        bone.location = data["loc"]
        bone.rotation_euler = data["rot"]

        # Insertar keys
        bone.keyframe_insert("location", frame=frame)
        bone.keyframe_insert("rotation_euler", frame=frame)

def capture_pose_selected():
    obj = bpy.context.object
    pose_buffer = []

    selected_bones = [b for b in obj.pose.bones if b.select]

    for bone in selected_bones:
        if bone.rotation_mode != 'XYZ':
            pose_buffer.append(None)
            continue

        pose_buffer.append({
            "loc": tuple(bone.location),
            "rot": tuple(bone.rotation_euler)
        })

    return pose_buffer
twent_key = [1, 6]
r_switch = 0

def selCtrl(message):
    global r_switch, bufer_keys , keysx , ext 
    resultado = message[1:]
    lista = resultado.split(",")

    if lista[0] == "prev_rot_x":
        scale = float(lista[1])
        current_frame = bpy.context.scene.frame_current
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.rotation_euler.x
            i.rotation_euler.x = pos -0.01*scale
            i.keyframe_insert(data_path="rotation_euler", index=0, frame=current_frame)
    
    elif lista[0] == "prev_rot_y": 
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.rotation_euler.y
            i.rotation_euler.y = pos -0.01*scale
            i.keyframe_insert(data_path="rotation_euler", index=1, frame=current_frame)
        
    elif lista[0] == "prev_rot_z": 
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.rotation_euler.z
            i.rotation_euler.z = pos -0.01*scale
            i.keyframe_insert(data_path="rotation_euler", index=2, frame=current_frame)

    elif lista[0] == "prev_loc_x":
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.location.x
            i.location.x = pos -0.01*scale
            i.keyframe_insert(data_path="location", index=0, frame=current_frame)
    
    elif lista[0] == "prev_loc_y": 
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.location.y
            i.location.y = pos -0.01*scale
            i.keyframe_insert(data_path="location", index=1, frame=current_frame)
        
    elif lista[0] == "prev_loc_z": 
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.location.z
            i.location.z = pos -0.01*scale
            i.keyframe_insert(data_path="location", index=2, frame=current_frame)
    
    elif lista[0] == "prev_key": 
        bpy.ops.screen.frame_offset(delta=-1)
        
    elif lista[0] == "next_rot_x": 
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.rotation_euler.x
            i.rotation_euler.x = pos + 0.01*scale
            i.keyframe_insert(data_path="rotation_euler", index=0, frame=current_frame)
    
    elif lista[0] == "next_rot_z": 
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.rotation_euler.z
            i.rotation_euler.z = pos +0.01*scale
            i.keyframe_insert(data_path="rotation_euler", index=2, frame=current_frame)
    
    elif lista[0] == "next_rot_y": 
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.rotation_euler.y
            i.rotation_euler.y = pos + 0.01*scale
            i.keyframe_insert(data_path="rotation_euler", index=1, frame=current_frame)
        
    elif lista[0] == "next_loc_x": 
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.location.x
            i.location.x = pos + 0.01*scale
            i.keyframe_insert(data_path="location", index=0, frame=current_frame)
    
    elif lista[0] == "next_loc_z": 
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.location.z
            i.location.z = pos +0.01*scale
            i.keyframe_insert(data_path="location", index=2, frame=current_frame)
    
    elif lista[0] == "next_loc_y": 
        current_frame = bpy.context.scene.frame_current
        scale = float(lista[1])
        sel_bones = get_bone_select()
        for i in sel_bones:
            pos =i.location.y
            i.location.y = pos + 0.01*scale
            i.keyframe_insert(data_path="location", index=1, frame=current_frame)

    elif lista[0] == "next_key": 
        bpy.ops.screen.frame_offset(delta=1)  
        
    elif lista[0] == "end_key": 
        frame_actual = bpy.context.scene.frame_current
        twent_key[1] = frame_actual 
        show_message_in_ui(f"{twent_key[0]} -- {frame_actual}") 
    elif lista[0] == "jump_next_key": 
        bpy.ops.screen.keyframe_jump(next=True)
    elif lista[0] == "jump_prev_key": 
        bpy.ops.screen.keyframe_jump(next=False)
            
    elif lista[0] == "anima_tools": 
        if lista[1] == "single_key_frame" : 
            current_frame = bpy.context.scene.frame_current
            sel_bones = get_bone_select()
            for i in sel_bones:
                i.keyframe_insert(data_path="rotation_euler", index=0, frame=current_frame)
                i.keyframe_insert(data_path="rotation_euler", index=1, frame=current_frame)
                i.keyframe_insert(data_path="rotation_euler", index=2, frame=current_frame)
                i.keyframe_insert(data_path="location", index=0, frame=current_frame)
                i.keyframe_insert(data_path="location", index=1, frame=current_frame)
                i.keyframe_insert(data_path="location", index=2, frame=current_frame)
                
        elif lista[1] == "copy_keys_frames" : 
            attr = lista[2] 
            axisx = lista[3]
            bufer_keys = copy_keys_selected(attr,axisx,twent_key[0], twent_key[1])
            
        elif lista[1] == "paste_keys_frames" : 
            frame_actual = bpy.context.scene.frame_current
            paste_keys(bufer_keys, frame_actual)
        elif lista[1] == "copy_keys_frames_relative" : 
            attr = lista[2] 
            axisx = lista[3]
            bufer_keys , keysx = copy_keys_by_order(attr,axisx,twent_key[0], twent_key[1])
            bpy.context.scene.frame_set(twent_key[0])
            
        elif lista[1] == "paste_keys_frames_relative" : 
            attr = lista[2] 
            axisx = lista[3]
            invert = lista[4]
            frame_actual = bpy.context.scene.frame_current
            paste_keys_by_order(bufer_keys ,attr,axisx, frame_actual,invert)

        elif lista[1] == "remove_betewn" : 
            remove_betwen(twent_key[0],twent_key[1]) 
        elif lista[1] == "remove_single":
            attr = lista[2] 
            axisx = lista[3]
            remove_keys_selected(attr , axisx)
        elif lista[1]  == "mov_left_offset": 
            
            frame_actual = bpy.context.scene.frame_current
            bpy.context.scene.frame_set(frame_actual - 40)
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
               
        elif lista[1]  == "mov_key_frame": 
            scene = bpy.context.scene
            attr = lista[2] 
            axisx = lista[3]
            mov = lista[4]
            idx = AXIS_INDEX[axisx]
            offs = int(float(mov))
            frame_actual = bpy.context.scene.frame_current
            offset = frame_actual + offs 
            sel_bones = get_bone_select()
            for i in sel_bones:
                scene.frame_set(frame_actual)
                value = getattr(i, attr)[idx]
                scene.frame_set(offset)
                set_value_attr(i,attr, idx , value)
                i.keyframe_insert(data_path=attr, index=idx, frame=offset)
        elif lista[1]  == "mov_right_offset": 
            frame_actual = bpy.context.scene.frame_current
            bpy.context.scene.frame_set(frame_actual + 40)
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
           
        elif lista[1]  == "twin_machine": 
            attr = lista[2] 
            axisx = lista[3]
            force = float(lista[4])
            tween_selected_bones(axisx , force , attr)
        elif lista[1]  == "twin_machine_all": 
            force = float(lista[2])
            tween_selected_bones_all(bias = force)
                     
        elif lista[1]  == "full_template_keys": 
            scene = bpy.context.scene
            current_fr = scene.frame_current
            set_value_json(body_ctrl_path,"full_body_star_fr", current_fr)
            mode = 1
            if lista[2] ==  "0" :
                full_template_keys_a(1)
                mode = 1
            elif lista[2] == "1" :
                full_template_keys_b(1)
                mode = 2
            elif lista[2] ==  "2" :
                full_template_keys_a(2)
                mode = 3
            elif lista[2] == "3" :
                full_template_keys_b(2)
                mode = 4
            elif lista[2] == "4" :
                full_template_keys_c(1)
                mode = 5
            set_value_json(body_ctrl_path,"full_body_tw_mode", mode)
        elif lista[1] == "full_machine" : 
            fr_star =get_value_json(body_ctrl_path,"full_body_star_fr")
            mode =get_value_json(body_ctrl_path,"full_body_tw_mode")
            if mode == 1: 
                full_machine_mode_a(fr_star , 1 , 1) 
            elif mode == 2: 
                full_machine_mode_a(fr_star , 1 , 2) 
            elif mode == 3: 
                full_machine_mode_a(fr_star , 2 , 1) 
            elif mode == 4: 
                full_machine_mode_a(fr_star , 2 , 2) 
            elif mode == 5: 
                full_machine_mode_c(fr_star, 1,1) 
        elif lista[1]  == "intermedios_tercios": 
            scene = bpy.context.scene
            ext = tween_get_extremes_all() 
            attr = lista[2] 
            axisx = lista[3]
            start = ext[0] 
            end = ext[1] 
            it_a , it_b = dividir_en_tres_enteros(start, end) 
            bpy.context.scene.frame_set(it_a)
            tween_selected_bones(axisx,0.2,attr)
            bpy.context.scene.frame_set(it_b)
            tween_selected_bones(axisx,0.8,attr)
        elif lista[1]  == "save": 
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
            bpy.ops.wm.save_mainfile()
              
        elif lista[1]  == "intermedios_tercios_all": 
            scene = bpy.context.scene
            ext = tween_get_extremes_all() 
            start = ext[0] 
            end = ext[1] 
            it_a , it_b = dividir_en_tres_enteros(start, end) 
            bpy.context.scene.frame_set(it_a)
            tween_selected_bones_all(bias=0.2)
            bpy.context.scene.frame_set(it_b)
            tween_selected_bones_all(bias=0.8)
    elif lista[0] == "play_anim": 
        bpy.ops.screen.animation_play()
    elif lista[0] == "show_ctrl": 
        if lista[1]  == "spine_a":
            hide_bone([list_ctrl[1]])    
        elif lista[1] == "spine_b" :
            hide_bone([list_ctrl[2]])    
        elif lista[1] == "r_switch" :
            if lista[2] == "on" :
                r_switch = 1
            else: 
                r_switch = 0
        elif lista[1] == "spine_c" :
            hide_bone([list_ctrl[3]])    
        elif lista[1] == "spine_d" :
            hide_bone([list_ctrl[4]])    
        elif lista[1] == "head" :
            hide_bone([list_ctrl[0]])    
        elif lista[1] == "shoulder" :
            if r_switch == 0 :
                hide_bone([list_ctrl[5]])    
            else :
                l_ctrl =list_ctrl[5]
                r_ctrl = l_ctrl.replace(".L", ".R")   
                hide_bone([r_ctrl])    
        elif lista[1] == "arm_a" :
            if r_switch == 0 :
                hide_bone([list_ctrl[6]])    
            else :
                l_ctrl =list_ctrl[6]
                r_ctrl = l_ctrl.replace(".L", ".R")   
                hide_bone([r_ctrl])    
        elif lista[1] == "arm_b" :
            if r_switch == 0 :
                hide_bone([list_ctrl[7]])    
            else :
                l_ctrl =list_ctrl[7]
                r_ctrl = l_ctrl.replace(".L", ".R")   
                hide_bone([r_ctrl])    
        elif lista[1] == "arm_c" :
            if r_switch == 0 :
                hide_bone([list_ctrl[8]])    
            else :
                l_ctrl =list_ctrl[8]
                r_ctrl = l_ctrl.replace(".L", ".R")   
                hide_bone([r_ctrl])    
        elif lista[1] == "fingera" :
            if r_switch == 0 :
                hide_bone([list_ctrl[9], list_ctrl[10],list_ctrl[11]])    
            else : 
                l_ctrl= [list_ctrl[9], list_ctrl[10],list_ctrl[11]] 
                r_ctrl = []
                for i in l_ctrl : 
                    r_nam = i.replace(".L" , ".R")
                    r_ctrl.append(r_nam)
                hide_bone(r_ctrl)
        elif lista[1] == "fingerb" :
            if r_switch == 0 :
                hide_bone([list_ctrl[12], list_ctrl[13],list_ctrl[14]])    
            else : 
                l_ctrl= [list_ctrl[12], list_ctrl[13],list_ctrl[14]] 
                r_ctrl = []
                for i in l_ctrl : 
                    r_nam = i.replace(".L" , ".R")
                    r_ctrl.append(r_nam)
                hide_bone(r_ctrl)
        elif lista[1] == "fingerc" :
            if r_switch == 0 :
                hide_bone([list_ctrl[15], list_ctrl[16],list_ctrl[17]])    
            else : 
                l_ctrl= [list_ctrl[15], list_ctrl[16],list_ctrl[17]] 
                r_ctrl = []
                for i in l_ctrl : 
                    r_nam = i.replace(".L" , ".R")
                    r_ctrl.append(r_nam)
                hide_bone(r_ctrl)
        elif lista[1] == "fingerd" :
            if r_switch == 0 :
                hide_bone([list_ctrl[18], list_ctrl[19],list_ctrl[20]])    
            else : 
                l_ctrl= [list_ctrl[18], list_ctrl[19],list_ctrl[20]] 
                r_ctrl = []
                for i in l_ctrl : 
                    r_nam = i.replace(".L" , ".R")
                    r_ctrl.append(r_nam)
                hide_bone(r_ctrl)
        elif lista[1] == "all_fingers" :
            lista_fingers = list_ctrl[9:23]
            if r_switch == 0 :
                hide_bone(lista_fingers)    
            else : 
                r_ctrl = []
                for i in lista_fingers : 
                    r_nam = i.replace(".L" , ".R")
                    r_ctrl.append(r_nam)
                hide_bone(r_ctrl)
        elif lista[1] == "fingere" :
            if r_switch == 0 :
                hide_bone([list_ctrl[21], list_ctrl[22],list_ctrl[23]])    
            else : 
                l_ctrl =[list_ctrl[21], list_ctrl[22],list_ctrl[23]] 
                r_ctrl = []
                for i in l_ctrl : 
                    r_nam = i.replace(".L" , ".R")
                    r_ctrl.append(r_nam)
                hide_bone(r_ctrl)
        elif lista[1] == "root" :
            hide_bone([list_ctrl[26]])    
        elif lista[1] == "ik_leg" :
            if r_switch == 0 :
                hide_bone([list_ctrl[25]])    
            else :
                l_ctrl =list_ctrl[25]
                r_ctrl = l_ctrl.replace(".L", ".R")   
                hide_bone([r_ctrl])    
        elif lista[1] == "pv_leg" :
            if r_switch == 0 :
                hide_bone([list_ctrl[24]])    
            else :
                l_ctrl =list_ctrl[24]
                r_ctrl = l_ctrl.replace(".L", ".R")   
                hide_bone([r_ctrl])    
    elif lista[0] == "play_blastx": 
        root = list_ctrl[26]   
        hide_bone([root])    
        if lista[1]== "full":       
            path_video =play_blast() 
        else :
            f_start = bpy.context.scene.frame_start
            f_end = bpy.context.scene.frame_end
            frame_actual = bpy.context.scene.frame_current
            current_start = frame_actual - 40
            current_end = frame_actual + 40
            if current_start < f_start :
                final_start = f_start 
            else :
                final_start = current_start
            if current_end > f_end:
                final_end = f_end
            else :
                final_end = current_end
            bpy.context.scene.frame_start = final_start 
            bpy.context.scene.frame_end = final_end 
            path_video =play_blast()
            bpy.context.scene.frame_start = f_start
            bpy.context.scene.frame_end = f_end
        ruta = anim_path
        with open(ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)
        datos["current_video"] = path_video
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
    elif lista[0] == "save_range" :
        current_scena = lista[1] 
        start = bpy.context.scene.frame_start
        end =bpy.context.scene.frame_end 
        str_escena = f"{start}-{end}"
        with open(anim_path , "r" , encoding = "utf-8") as f :
            data = json.load(f)
        if str_escena in data[current_scena] :
            print("ya existe")
        else :
            data[current_scena].append(str_escena)
            with open(anim_path, "w" , encoding = "utf-8") as f :
                json.dump(data , f , indent= 4 , ensure_ascii = False)
            
    elif lista[0] == "offset_frame": 
         bpy.context.scene.frame_set(twent_key[0])
           
    elif lista[0] == "start_key":
        frame_actual = bpy.context.scene.frame_current
        twent_key[0] = frame_actual 
        show_message_in_ui(str(frame_actual)) 
       
    elif lista[0] == "switch":
        if lista[1] :
            switch_rig_animation(lista[1])       
    elif lista[0] == "switch_range": 
        rangex = lista[1]
        a, b = map(int, rangex.split("-"))
        bpy.context.scene.frame_start = a
        bpy.context.scene.frame_end = b 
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
