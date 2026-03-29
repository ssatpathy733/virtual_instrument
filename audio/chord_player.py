import mido
import time

class ChordPlayer:
    CHORDS = {
        # --- BASIC TRIADS ---
        'C_major': [60, 64, 67],
        'C_minor': [60, 63, 67],
        'C_diminished': [60, 63, 66],
        'C_augmented': [60, 64, 68],

        'A_major': [57, 61, 64],
        'A_minor': [57, 60, 64],

        'G_major': [55, 59, 62],
        'G_minor': [55, 58, 62],

        'F_major': [53, 57, 60],
        'F_minor': [53, 56, 60],

        # --- POWER / OPEN ---
        'C_power': [60, 67],
        'G_power': [55, 62],
        'A_power': [57, 64],

        # --- 7TH CHORDS ---
        'C_7': [60, 64, 67, 70],
        'C_major7': [60, 64, 67, 71],
        'C_minor7': [60, 63, 67, 70],

        'A_7': [57, 61, 64, 67],
        'A_minor7': [57, 60, 64, 67],

        'G_7': [55, 59, 62, 65],

        # --- EXTENDED (JAZZY 😮‍💨) ---
        'C_9': [60, 64, 67, 70, 74],
        'C_major9': [60, 64, 67, 71, 74],
        'C_minor9': [60, 63, 67, 70, 74],

        'A_minor9': [57, 60, 64, 67, 71],

        'G_9': [55, 59, 62, 65, 69],

        # --- SUSPENDED ---
        'C_sus2': [60, 62, 67],
        'C_sus4': [60, 65, 67],
        'G_sus4': [55, 60, 62],

        # --- ADD CHORDS ---
        'C_add9': [60, 64, 67, 74],
        'A_add9': [57, 61, 64, 71],

        # --- SPREAD / AMBIENT ---
        'C_open': [48, 60, 67, 72],   # wide voicing
        'A_ambient': [45, 57, 64, 71],
        'G_ambient': [43, 55, 62, 74],

        # --- DISSONANT / CRUNCHY 😈 ---
        'C_cluster': [60, 61, 62, 63],
        'C_tritone': [60, 66],
        'C_dim_cluster': [60, 63, 66, 69],

        'A_cluster': [57, 58, 59, 60],
        'G_cluster': [55, 56, 57, 58],

        'C_weird1': [60, 61, 67, 68],
        'C_weird2': [60, 62, 63, 67],
        'C_weird3': [60, 64, 65, 71],

        # --- SUPER CURSED 🔥 ---
        'C_chaos': [60, 61, 64, 66, 70],
        'A_chaos': [57, 58, 61, 63, 67],
        'G_chaos': [55, 56, 59, 61, 66],

        # --- OCTAVE STACKS ---
        'C_octaves': [48, 60, 72],
        'A_octaves': [45, 57, 69],
        'G_octaves': [43, 55, 67],
    }

    def __init__(self, port_name="IAC Driver Bus 1"):
        try:
            self.outport = mido.open_output(port_name)
        except IOError:
            raise Exception(f"Cannot open MIDI output: {port_name}")
        self.current_notes = []

    def play_chord(self, chord_name):
        self.stop_all()
        notes = self.CHORDS.get(chord_name, [])
        for n in notes:
            msg = mido.Message('note_on', note=n, velocity=100)
            self.outport.send(msg)
        self.current_notes = notes
        

    def stop_all(self):
        for n in self.current_notes:
            msg = mido.Message('note_off', note=n, velocity=0)
            self.outport.send(msg)
        self.current_notes = []

    def __del__(self):
        try:
            self.stop_all()
            self.outport.close()
        except:
            pass