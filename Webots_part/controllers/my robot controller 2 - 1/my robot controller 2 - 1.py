from controller import Supervisor 
import pandas as pd
import numpy as np
import random
 
robot = Supervisor() 
timestep = int(robot.getBasicTimeStep()) 
 
# Sensors 
sensors = [ 
    robot.getDevice("ds_1"), 
    robot.getDevice("ds_2"), 
    robot.getDevice("ds_3"), 
    robot.getDevice("ds_4"), 
    robot.getDevice("ds_5") 
] 
 
for s in sensors: 
    s.enable(timestep) 
 
# Shape nodes 
shape_defs = ["plane_1", "plane_2", "plane_3", "plane_4", "plane_5"] 
shape_fields = [] 
 
for name in shape_defs: 
    node = robot.getFromDef(name) 
    appearance = node.getField("appearance").getSFNode() 
    material = appearance.getField("material").getSFNode() 
    transparency = material.getField("transparency") 
    shape_fields.append(transparency) 
 
while robot.step(timestep) != -1: 
    values = [s.getValue() for s in sensors] 
 
    for i , shape_def in zip(range(5),shape_defs): 
        if values[i] != 1000: 
            shape_fields[i].setSFFloat(1.0)   # make the plane invisible 
            df = pd.read_csv(r"D:\solar cleaner v0.4\data.csv")
            target_id = int(shape_def[-1])
            df.loc[df['ID'] == target_id, ['V', 'A']] = [round(random.uniform(8.1, 9.2), 2),round(random.uniform(9.2, 9.4), 2)]
            df.loc[df['ID'] == target_id, 'W'] = df.loc[df['ID'] == target_id, 'V'] * df.loc[df['ID'] == target_id, 'A']
            
            # Save changes back to the same path
            df.to_csv(r"D:\solar cleaner v0.4\data.csv", index=False)
        else: 
            pass   # keep it visible 
    