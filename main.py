import cv2
import mediapipe as mp

cap = cv2.VideoCapture(0)
mpHands = mp.solutions.hands
hands = mpHands.Hands(static_image_mode=False,
                      max_num_hands=2,
                      min_detection_confidence=0.5,
                      min_tracking_confidence=0.5)
mpDraw = mp.solutions.drawing_utils

def dist(x1,y1,x2,y2):
    return ((x2-x1)**2 + (y2-y1)**2)**0.5

def dist_lm(a,b):
    return ((a.x-b.x)**2 + (a.y-b.y)**2)**0.5

while True:
    success, img = cap.read()
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)
    trig = 0
    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            scale = dist_lm(handLms.landmark[8], handLms.landmark[7])*30
            if ( dist_lm(handLms.landmark[8],handLms.landmark[4]) < 0.1*scale):
                trig = 1
            else:
                trig = 0

            for id, lm in enumerate(handLms.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x *w), int(lm.y*h)
                cv2.circle(img, (cx,cy), 3, (255,0,255), cv2.FILLED)
                if id == 8 and trig == 1:
                    cv2.circle(img, (cx, cy), int(25*scale), (255, 255, 0), cv2.FILLED)
                if id == 4 and trig == 1:
                    cv2.circle(img, (cx, cy), int(25*scale), (255, 0, 255), cv2.FILLED)

            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

    img = cv2.flip(img,1)
    cv2.imshow("Image", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Program Ended!!!")
        break

cap.release()
cv2.destroyAllWindows()
