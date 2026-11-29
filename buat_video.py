from gtts import gTTS
from moviepy.editor import ColorClip, AudioFileClip

teks_prompt = "Halo! Ini adalah video pertama saya yang dibuat otomatis menggunakan kode Python dan bantuan AI."

print("Sedang membuat suara...")
suara = gTTS(text=teks_prompt, lang='id', slow=False)
suara.save("narasi.mp3")

print("Sedang menyusun video...")
audio = AudioFileClip("narasi.mp3")
latar_video = ColorClip(size=(720, 1280), color=(13, 17, 23), duration=audio.duration)
video_akhir = latar_video.set_audio(audio)

video_akhir.write_videofile("hasil_video_ai.mp4", fps=24)
print("Selesai! File hasil_video_ai.mp4 berhasil dibuat.")
