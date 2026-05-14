# =========================================
# SMART FACE ATTENDANCE SYSTEM - FINAL AI VERSION
# =========================================

import cv2
import face_recognition
import numpy as np
import os
from datetime import datetime
import time

# =========================================
# DATASET
# =========================================

path = 'dataset'

images = []
classNames = []

myList = os.listdir(path)

for cl in myList:

    imagePath = f'{path}/{cl}'

    curImg = cv2.imread(imagePath)

    # Skip invalid files/folders
    if curImg is None:
        continue

    images.append(curImg)

    # CASE INSENSITIVE
    classNames.append(
        os.path.splitext(cl)[0].lower()
    )

print(classNames)

# =========================================
# FACE ENCODING
# =========================================

def findEncodings(images):

    encodeList = []

    for img in images:

        img = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2RGB
        )

        encodings = face_recognition.face_encodings(img)

        # Skip if no face found
        if len(encodings) == 0:
            continue

        encodeList.append(encodings[0])

    return encodeList


# =========================================
# ENTRY ATTENDANCE
# =========================================

def markEntryAttendance(name):

    now = datetime.now()

    dateString = now.strftime('%d-%m-%Y')

    timeString = now.strftime('%H:%M:%S')

    fileName = 'entry_attendance.csv'

    with open(fileName, 'a+') as f:

        f.seek(0)

        dataList = f.readlines()

        alreadyMarked = False

        for line in dataList:

            entry = line.strip().split(',')

            if len(entry) >= 3:

                savedName = entry[0]
                savedDate = entry[2]

                if (
                    savedName.lower() == name.lower()
                    and savedDate == dateString
                ):

                    alreadyMarked = True
                    break

        if not alreadyMarked:

            f.writelines(
                f'\n{name},{timeString},{dateString}'
            )

            print(f'ENTRY MARKED : {name}')


# =========================================
# EXIT ATTENDANCE
# =========================================

def markExitAttendance(name):

    now = datetime.now()

    dateString = now.strftime('%d-%m-%Y')

    timeString = now.strftime('%H:%M:%S')

    fileName = 'exit_attendance.csv'

    with open(fileName, 'a+') as f:

        f.seek(0)

        dataList = f.readlines()

        alreadyMarked = False

        for line in dataList:

            entry = line.strip().split(',')

            if len(entry) >= 3:

                savedName = entry[0]
                savedDate = entry[2]

                if (
                    savedName.lower() == name.lower()
                    and savedDate == dateString
                ):

                    alreadyMarked = True
                    break

        if not alreadyMarked:

            f.writelines(
                f'\n{name},{timeString},{dateString}'
            )

            print(f'EXIT MARKED : {name}')


# =========================================
# UNKNOWN PERSON SAVE
# =========================================

lastUnknownSave = 0

def saveUnknownPerson(img):

    global lastUnknownSave

    currentTime = time.time()

    # 10 second cooldown
    if currentTime - lastUnknownSave < 10:
        return

    lastUnknownSave = currentTime

    now = datetime.now()

    dateString = now.strftime('%d-%m-%Y')
    timeString = now.strftime('%H-%M-%S')

    imageName = f'Unknown_{dateString}_{timeString}.jpg'

    folderPath = 'unknown_visitors'

    if not os.path.exists(folderPath):

        os.makedirs(folderPath)

    imagePath = f'{folderPath}/{imageName}'

    # Save image
    cv2.imwrite(imagePath, img)

    # Save log
    with open('unknown_log.csv', 'a+') as f:

        f.writelines(
            f'\n{imageName},{imagePath},{timeString},{dateString}'
        )

    print('UNKNOWN PERSON SAVED')


# =========================================
# ENCODING
# =========================================

encodeListKnown = findEncodings(images)

print('Encoding Complete')

# =========================================
# CAMERA
# =========================================

cap = cv2.VideoCapture(0)

cap.set(3, 1280)
cap.set(4, 720)

# =========================================
# WINDOW
# =========================================

cv2.namedWindow(
    'Smart Face Attendance System',
    cv2.WND_PROP_FULLSCREEN
)

cv2.setWindowProperty(
    'Smart Face Attendance System',
    cv2.WND_PROP_FULLSCREEN,
    cv2.WINDOW_FULLSCREEN
)

# =========================================
# UI VARIABLES
# =========================================

mode = None

# =========================================
# MOUSE CLICK
# =========================================

def mouseClick(event, x, y, flags, param):

    global mode

    if event == cv2.EVENT_LBUTTONDOWN:

        # ENTRY BUTTON
        if 55 <= x <= 175 and 82 <= y <= 112:

            mode = 'ENTRY'

        # EXIT BUTTON
        elif 55 <= x <= 175 and 132 <= y <= 162:

            mode = 'EXIT'


cv2.setMouseCallback(
    'Smart Face Attendance System',
    mouseClick
)

# =========================================
# MAIN LOOP
# =========================================

while True:

    success, img = cap.read()

    if not success:
        break

    # =========================================
    # UI PANEL
    # =========================================

    cv2.rectangle(
        img,
        (25, 25),
        (210, 190),
        (15, 15, 15),
        -1
    )

    overlay = img.copy()

    cv2.rectangle(
        overlay,
        (20, 20),
        (205, 185),
        (45, 45, 45),
        -1
    )

    img = cv2.addWeighted(
        overlay,
        0.38,
        img,
        0.62,
        0
    )

    # HEADER
    cv2.putText(
        img,
        'OPTIONS',
        (55, 50),
        cv2.FONT_HERSHEY_DUPLEX,
        0.65,
        (255, 255, 255),
        2
    )

    # ENTRY BUTTON
    entryColor = (55, 140, 90)

    if mode == 'ENTRY':
        entryColor = (0, 255, 120)

    cv2.rectangle(
        img,
        (55, 82),
        (175, 112),
        entryColor,
        -1
    )

    cv2.putText(
        img,
        'ENTRY',
        (88, 103),
        cv2.FONT_HERSHEY_COMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    # EXIT BUTTON
    exitColor = (70, 90, 220)

    if mode == 'EXIT':
        exitColor = (0, 120, 255)

    cv2.rectangle(
        img,
        (55, 132),
        (175, 162),
        exitColor,
        -1
    )

    cv2.putText(
        img,
        'EXIT',
        (95, 153),
        cv2.FONT_HERSHEY_COMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    # ACTIVE MODE
    if mode is not None:

        cv2.putText(
            img,
            f'ACTIVE : {mode}',
            (930, 40),
            cv2.FONT_HERSHEY_DUPLEX,
            0.7,
            (255, 255, 255),
            2
        )

    # DATE TIME
    currentTimeText = datetime.now().strftime(
        '%d-%m-%Y  %H:%M:%S'
    )

    cv2.putText(
        img,
        currentTimeText,
        (850, 80),
        cv2.FONT_HERSHEY_COMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    # =========================================
    # FACE DETECTION
    # =========================================

    imgS = cv2.resize(
        img,
        (0, 0),
        None,
        0.25,
        0.25
    )

    imgS = cv2.cvtColor(
        imgS,
        cv2.COLOR_BGR2RGB
    )

    facesCurFrame = face_recognition.face_locations(imgS)

    encodesCurFrame = face_recognition.face_encodings(
        imgS,
        facesCurFrame
    )

    for encodeFace, faceLoc in zip(
        encodesCurFrame,
        facesCurFrame
    ):

        # Relaxed matching
        matches = face_recognition.compare_faces(
            encodeListKnown,
            encodeFace,
            tolerance=0.65
        )

        faceDis = face_recognition.face_distance(
            encodeListKnown,
            encodeFace
        )

        matchIndex = np.argmin(faceDis)

        bestDistance = faceDis[matchIndex]

        print(bestDistance)

        y1, x2, y2, x1 = faceLoc

        y1, x2, y2, x1 = (
            y1 * 4,
            x2 * 4,
            y2 * 4,
            x1 * 4
        )

        # =========================================
        # KNOWN PERSON
        # =========================================

        if (
            matches[matchIndex]
            or bestDistance < 0.68
        ):

            name = classNames[matchIndex].title()

            cv2.rectangle(
                img,
                (x1, y1),
                (x2, y2),
                (0, 255, 255),
                2
            )

            cv2.rectangle(
                img,
                (x1, y2 - 35),
                (x2, y2),
                (0, 255, 255),
                -1
            )

            cv2.putText(
                img,
                name,
                (x1 + 8, y2 - 8),
                cv2.FONT_HERSHEY_COMPLEX,
                0.65,
                (0, 0, 0),
                2
            )

            # ENTRY
            if mode == 'ENTRY':

                markEntryAttendance(name)

            # EXIT
            elif mode == 'EXIT':

                markExitAttendance(name)

        # =========================================
        # UNKNOWN PERSON
        # =========================================

        else:

            cv2.rectangle(
                img,
                (x1, y1),
                (x2, y2),
                (0, 0, 255),
                2
            )

            cv2.rectangle(
                img,
                (x1, y2 - 35),
                (x2, y2),
                (0, 0, 255),
                -1
            )

            cv2.putText(
                img,
                'UNKNOWN',
                (x1 + 5, y2 - 8),
                cv2.FONT_HERSHEY_COMPLEX,
                0.6,
                (255, 255, 255),
                2
            )

            saveUnknownPerson(img)

    # FOOTER
    cv2.putText(
        img,
        'PRESS Q TO EXIT',
        (20, 700),
        cv2.FONT_HERSHEY_COMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    # SHOW WINDOW
    cv2.imshow(
        'Smart Face Attendance System',
        img
    )

    # EXIT
    if cv2.waitKey(1) & 0xFF == ord('q'):

        break

cap.release()

cv2.destroyAllWindows()