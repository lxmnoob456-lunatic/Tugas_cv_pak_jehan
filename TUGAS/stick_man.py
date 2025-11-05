import cv2
import numpy as np

w, h = 400, 500
bg_color = (0, 0, 0)
line_color = (255, 255, 255)
thickness = 6
img = np.full((h, w, 3), bg_color, dtype=np.uint8)
cx, cy = w // 2, int(h * 0.35)
head_radius = 60
torso_len = 200
arm_len = 120
leg_len = 160
cv2.circle(img, (cx, cy), head_radius, line_color, thickness)
neck_y = cy + head_radius + 10
cv2.line(img, (cx, neck_y), (cx, neck_y + torso_len), line_color, thickness)
shoulder_y = neck_y + int(torso_len * 0.2)
cv2.line(img, (cx, shoulder_y), (cx - arm_len, shoulder_y + 20), line_color, thickness)
cv2.line(img, (cx, shoulder_y), (cx + arm_len, shoulder_y + 20), line_color, thickness)
hip_y = neck_y + torso_len
cv2.line(img, (cx, hip_y), (cx - int(leg_len * 0.6), hip_y + leg_len), line_color, thickness)
cv2.line(img, (cx, hip_y), (cx + int(leg_len * 0.6), hip_y + leg_len), line_color, thickness)
cv2.line(img, (0,0), (500, 600), line_color)
eye_offset_x = 22
eye_radius = 6
cv2.circle(img, (cx - eye_offset_x, cy - 10), eye_radius, line_color, -1)
cv2.circle(img, (cx + eye_offset_x, cy - 10), eye_radius, line_color, -1)
cv2.ellipse(img, (cx, cy + 15), (28, 18), 0, 200, 340, line_color, 4)
cv2.imshow("Stickman", img)
cv2.waitKey(0) 