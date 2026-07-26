from controller import Robot, Camera, Keyboard, Supervisor
import numpy as np
import cv2
import os
from tensorflow.keras.models import load_model
import tensorflow as tf
import threading 
from flask import Flask, Response


old_predict = '.'

output_frame = None
lock = threading.Lock()

app = Flask(__name__)

# --- 2. THE WEB SERVER LOGIC ---
@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

def generate_frames():
    global output_frame, lock
    while True:
        with lock:
            if output_frame is None:
                continue
            # Encode the current frame as a JPEG
            (flag, encodedImage) = cv2.imencode(".jpg", output_frame)
            if not flag:
                continue
        
        # Yield the image in the MJPEG format
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + bytearray(encodedImage) + b'\r\n')

# Start the Flask server in a separate thread so it doesn't block Webots
def start_server():
    app.run(host='0.0.0.0', port=5000, threaded=True, use_reloader=False)

threading.Thread(target=start_server, daemon=True).start()

def make_a_predict(img_p,CLASS_NAMES):
    predictions = model.predict(img_p,verbose=0)
    score = tf.nn.softmax(predictions[0])
    predicted_class = CLASS_NAMES[np.argmax(predictions[0])]
    confidence = 100 * np.max(predictions[0])
    global old_predict
    old_predict = predicted_class
    
    

robot = Supervisor()
timestep = int(robot.getBasicTimeStep())


camera = robot.getDevice("camera")
camera.enable(timestep)

timestep = int(robot.getBasicTimeStep())

limit_switch_1 = robot.getDevice("limit_switch_1")
limit_switch_2 = robot.getDevice("limit_switch_2")


limit_switch_1.enable(timestep)
limit_switch_2.enable(timestep)

keyboard = Keyboard()
keyboard.enable(timestep)

SAVE_DIR = "images"
os.makedirs(SAVE_DIR, exist_ok=True)

img_id = 0
botton_pressed = False
CLASS_NAMES = ['all_clean', 'all_dirty',
               'robot_is_cleaning']
MODEL_PATH = r'D:\solar cleaner v0.4\trained_modeL_v4.h5'
model = tf.keras.models.load_model(MODEL_PATH)
emitter = robot.getDevice("emitter")
emitter2 = robot.getDevice("emitter2")
emitter3 = robot.getDevice("emitter3")
step_count = 0


while robot.step(timestep) != -1:
    value = limit_switch_1.getValue()
    value2 = limit_switch_2.getValue()
    emitter.send(f"{value}".encode('utf-8'))
    emitter2.send(f"{value2}".encode('utf-8'))
    emitter3.send(f"{old_predict}".encode('utf-8'))
    
    if step_count % 5 == 0:
        key = keyboard.getKey()

        if key == 88 and not botton_pressed:
            botton_pressed = True
            break
        else:
            image = camera.getImage()
            width = camera.getWidth()
            height = camera.getHeight()

            img = np.frombuffer(image, np.uint8).reshape((height, width, 4))

            img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            img_p = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            img_p = cv2.resize(img_p, (224, 224))
            img_p = img_p / 1
            img_p = np.expand_dims(img_p, axis=0)
            t =threading.Thread(target=make_a_predict,args=(img_p,CLASS_NAMES))
            t.start()
            
            if image:
            # Webots returns a byte string. We turn it into a 3D Numpy array.
                frame = np.frombuffer(image, np.uint8).reshape((camera.getHeight(), camera.getWidth(), 4))
                frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

        # Update the global frame for the broadcaster
                with lock:
                    output_frame = frame.copy()
           
            botton_pressed = False
    else:
        pass

    step_count += 1
