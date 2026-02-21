from moviepy import VideoFileClip, AudioFileClip
import os

# Test MoviePy 2.x Loop
v_path = r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\the-gilded-mile\output\Infinia_Part1_raw.mp4"
a_path = r"c:\Users\SAM\Documents\Antigravity\Hacking\Hacking-OS-Ultra\workspace\the-gilded-mile\output\Infinia_Part1_narration.mp3"

v = VideoFileClip(v_path)
a = AudioFileClip(a_path)

print(f"Video duration: {v.duration}")
print(f"Audio duration: {a.duration}")

# Simple loop for MoviePy 2.x
from moviepy.video.fx import Loop
v_looped = Loop(v, duration=a.duration)
final = v_looped.with_audio(a)
final.write_videofile("test.mp4")
