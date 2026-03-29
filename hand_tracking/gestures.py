import cv2
import mediapipe as mp
import math

class HandDetector:
    def __init__(self, max_hands=1):
        self.max_hands = max_hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=self.max_hands,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.gesture_buffer = []
        self.buffer_size = 5

    def find_hands(self, img, draw=True):
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        if self.results.multi_hand_landmarks and draw:
            for hand_lms in self.results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(img, hand_lms, self.mp_hands.HAND_CONNECTIONS)
        return img

    def _distance(self, lm1, lm2):
        return math.sqrt((lm1.x - lm2.x)**2 + (lm1.y - lm2.y)**2)

    def get_pinch_gesture(self):
        if not self.results.multi_hand_landmarks:
            self._push_buffer(None)
            return None

        lm = self.results.multi_hand_landmarks[0].landmark
        pinch_threshold = 0.1

        # Check pinches
        if self._distance(lm[4], lm[8]) < pinch_threshold:
            gesture = "thumb_index"
        elif self._distance(lm[4], lm[12]) < pinch_threshold:
            gesture = "thumb_middle"
        elif self._distance(lm[4], lm[16]) < pinch_threshold:
            gesture = "thumb_ring"
        elif self._distance(lm[4], lm[20]) < pinch_threshold:
            gesture = "thumb_pinky"
        else:
            gesture = "open"

        self._push_buffer(gesture)
        return self._most_frequent()
    # def get_pinch_gesture(self):
        # if not self.results.multi_hand_landmarks:
        #     self._push_buffer(None)
        #     return None, 0

        # lm = self.results.multi_hand_landmarks[0].landmark

        # pinch_threshold = 0.08

        # if self._distance(lm[4], lm[8]) < pinch_threshold:
        #     gesture = "thumb_index"
        # elif self._distance(lm[4], lm[12]) < pinch_threshold:
        #     gesture = "thumb_middle"
        # elif self._distance(lm[4], lm[16]) < pinch_threshold:
        #     gesture = "thumb_ring"
        # elif self._distance(lm[4], lm[20]) < pinch_threshold:
        #     gesture = "thumb_pinky"
        # else:
        #     gesture = "open"

        # # 🎯 HAND HEIGHT → VOLUME
        # wrist_y = lm[0].y
        # volume = 1 - wrist_y
        # velocity = int(volume * 127)
        # velocity = max(0, min(127, velocity))

        # # smoothing (optional but recommended)
        # self.prev_velocity = getattr(self, "prev_velocity", velocity)
        # velocity = int(0.7 * self.prev_velocity + 0.3 * velocity)
        # self.prev_velocity = velocity

        # self._push_buffer(gesture)
        # return self._most_frequent(), velocity

    def _push_buffer(self, gesture):
        self.gesture_buffer.append(gesture)
        if len(self.gesture_buffer) > self.buffer_size:
            self.gesture_buffer.pop(0)

    def _most_frequent(self):
        vals = [g for g in self.gesture_buffer if g is not None]
        if not vals:
            return None
        return max(set(vals), key=vals.count)