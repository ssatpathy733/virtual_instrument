import cv2
from audio.chord_player import ChordPlayer
from hand_tracking.detector import HandDetector

# Map pinch gestures to chords
PINCH_CHORDS = {
    # "thumb_index": "C_major",
    # "thumb_middle": "A_minor",
    # "thumb_ring": "G_major",
    # "thumb_pinky": "F_major"
    "thumb_index": "C_diminished",
    "thumb_middle": "A_minor9",
    "thumb_ring": "C_dim_cluster",
    "thumb_pinky": "C_major"
}

player = ChordPlayer()
detector = HandDetector()
cap = cv2.VideoCapture(0)
prev_gesture = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = detector.find_hands(frame)
    gesture = detector.get_pinch_gesture()

    chord = PINCH_CHORDS.get(gesture)
    if chord:
        if prev_gesture != gesture:
            player.stop_all()
            player.play_chord(chord)
            prev_gesture = gesture
    else:
        # No pinch detected → stop all
        player.stop_all()
        prev_gesture = None

    # Display gesture + chord
    if gesture:
        cv2.putText(frame, f"{gesture} → {chord or ''}", (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("Hand Chords", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

player.stop_all()
cap.release()
cv2.destroyAllWindows()