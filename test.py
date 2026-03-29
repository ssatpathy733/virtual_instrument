from audio.chord_player import ChordPlayer
import time

player = ChordPlayer()
player.play_chord('C_major')
time.sleep(2)
player.stop_all()