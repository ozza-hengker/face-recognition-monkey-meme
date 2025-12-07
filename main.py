import cv2
import mediapipe as mp
import math
import numpy as np

IMAGE_PATH_FINGER = "monyet_mikir.jpg"
IMAGE_PATH_SURPRISE = "monyet_kaget.jpg"
IMAGE_PATH_IDEA = "monyet_dapatide.jpg"

TRIGGER_DISTANCE = 40
MOUTH_WIDE_OPEN_THRESHOLD = 20

REACTION_WIN_W = 400
REACTION_WIN_H = 600

mp_hands = mp.solutions.hands
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

def resize_to_fit_width(img, target_w):
    scale = target_w / img.shape[1]
    target_h = int(img.shape[0] * scale)
    return cv2.resize(img, (target_w, target_h))

img1_raw = cv2.imread(IMAGE_PATH_FINGER)
img2_raw = cv2.imread(IMAGE_PATH_SURPRISE)
img3_raw = cv2.imread(IMAGE_PATH_IDEA)

if img1_raw is None or img2_raw is None or img3_raw is None:
    print("ERROR: File gambar tidak ditemukan!")
    exit()

CONTENT_WIDTH = REACTION_WIN_W - 40
img_finger_overlay = resize_to_fit_width(img1_raw, CONTENT_WIDTH)
img_surprise_overlay = resize_to_fit_width(img2_raw, CONTENT_WIDTH)
img_idea_overlay = resize_to_fit_width(img3_raw, CONTENT_WIDTH)

camera = cv2.VideoCapture(0)

with mp_face_mesh.FaceMesh(
        max_num_faces=1,
        refine_landmarks=True,
        min_detection_confidence=0.5, min_tracking_confidence=0.5) as face_mesh, \
     mp_hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.5, min_tracking_confidence=0.5) as hands:

    while True:
        ret, frame = camera.read()
        if not ret: break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        reaction_canvas = np.zeros((REACTION_WIN_H, REACTION_WIN_W, 3), dtype=np.uint8)

        face_results = face_mesh.process(rgb_frame)
        hand_results = hands.process(rgb_frame)

        mouth_center_pos = None
        index_finger_pos = None
        hand_landmarks_data = None
        nose_tip_y = None

        trigger_finger_active = False
        trigger_surprised_active = False 
        trigger_idea_active = False

        if face_results.multi_face_landmarks:
            for face_landmarks in face_results.multi_face_landmarks:
                x_list = [lm.x for lm in face_landmarks.landmark]
                y_list = [lm.y for lm in face_landmarks.landmark]
                x_min, x_max = int(min(x_list) * w), int(max(x_list) * w)
                y_min, y_max = int(min(y_list) * h), int(max(y_list) * h)
                cv2.rectangle(frame, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2)

                upper_lip = face_landmarks.landmark[13]
                lower_lip = face_landmarks.landmark[14]
                cx_mouth = int((upper_lip.x + lower_lip.x) / 2 * w)
                cy_mouth = int((upper_lip.y + lower_lip.y) / 2 * h)
                mouth_center_pos = (cx_mouth, cy_mouth)

                cy_upper = int(upper_lip.y * h)
                cy_lower = int(lower_lip.y * h)
                lip_distance = abs(cy_lower - cy_upper)
                if lip_distance > MOUTH_WIDE_OPEN_THRESHOLD:
                    trigger_surprised_active = True
                
                nose_tip = face_landmarks.landmark[1]
                nose_tip_y = int(nose_tip.y * h)

        if hand_results.multi_hand_landmarks:
            for hand_landmarks in hand_results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                hand_landmarks_data = hand_landmarks
                
                index_tip = hand_landmarks.landmark[8]
                cx_index = int(index_tip.x * w)
                cy_index = int(index_tip.y * h)
                index_finger_pos = (cx_index, cy_index)
                cv2.circle(frame, index_finger_pos, 10, (255, 0, 255), -1)

        if mouth_center_pos and index_finger_pos:
            distance = math.dist(index_finger_pos, mouth_center_pos)
            if distance < TRIGGER_DISTANCE:
                trigger_finger_active = True

        if hand_landmarks_data and nose_tip_y:
            wrist_y = hand_landmarks_data.landmark[0].y * h
            index_tip_y = hand_landmarks_data.landmark[8].y * h
            middle_tip_y = hand_landmarks_data.landmark[12].y * h
            
            if index_tip_y < middle_tip_y and index_tip_y < wrist_y and index_tip_y < nose_tip_y:
                trigger_idea_active = True

        current_y_offset = 20
        
        def paste_to_canvas(canvas, img, y_start):
            h_img, w_img, _ = img.shape
            if y_start + h_img > REACTION_WIN_H: return canvas, y_start
            x_start = (REACTION_WIN_W - w_img) // 2
            canvas[y_start:y_start+h_img, x_start:x_start+w_img] = img
            return canvas, y_start + h_img + 20

        if trigger_idea_active:
            reaction_canvas, current_y_offset = paste_to_canvas(reaction_canvas, img_idea_overlay, current_y_offset)
            
        if trigger_finger_active:
            reaction_canvas, current_y_offset = paste_to_canvas(reaction_canvas, img_finger_overlay, current_y_offset)
            
        if trigger_surprised_active:
            reaction_canvas, current_y_offset = paste_to_canvas(reaction_canvas, img_surprise_overlay, current_y_offset)

        cv2.imshow('Main Camera (Face)', frame)
        cv2.imshow('Reaction Window (Monkey)', reaction_canvas)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

camera.release()
cv2.destroyAllWindows()