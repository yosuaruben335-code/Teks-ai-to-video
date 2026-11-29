# Teks-ai-to-video
Program python untuk membuat video ai dari teks
import urllib.request
import urllib.parse
import textwrap
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
from gtts import gTTS
from moviepy.editor import ImageClip, AudioFileClip

# 1. Teks prompt dan tema gambar
teks_prompt = "Tahukah kamu? Luar angkasa sangat sunyi karena tidak ada udara untuk merambatkan suara."
tema_gambar = "deep space galaxy stars cosmic aesthetic"

# 2. Mengunduh gambar latar otomatis dari Pollinations AI
print("Sedang membuat dan mengunduh gambar latar AI...")
prompt_encoded = urllib.parse.quote(tema_gambar)
url_gambar = "https://pollinations.ai" + prompt_encoded + "?width=720&height=1280&nologo=true"

try:
    req = urllib.request.Request(url_gambar, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp, open("latar_ai.jpg", "wb") as f:
        f.write(resp.read())
    gambar = Image.open("latar_ai.jpg").convert("RGB").resize((720, 1280))
    gambar = ImageEnhance.Brightness(gambar).enhance(0.55)
    print("Gambar AI berhasil diunduh!")
except Exception as e:
    print("Server gambar sibuk, menggunakan latar gelap estetik...")
    gambar = Image.new("RGB", (720, 1280), color=(15, 23, 42))

# 3. Membuat suara narator bahasa Indonesia
print("Sedang membuat suara narator...")
suara = gTTS(text=teks_prompt, lang="id", slow=False)
suara.save("narasi.mp3")
audio = AudioFileClip("narasi.mp3")

# 4. Menaruh teks di tengah layar
draw = ImageDraw.Draw(gambar)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 44)
except Exception:
    font = ImageFont.load_default()

baris_teks = textwrap.wrap(teks_prompt, width=25)
posisi_y = (1280 - (len(baris_teks) * 62)) // 2

for baris in baris_teks:
    lebar_teks = draw.textlength(baris, font=font)
    posisi_x = int((720 - lebar_teks) // 2)
    draw.text((posisi_x + 3, posisi_y + 3), baris, font=font, fill=(0, 0, 0))
    draw.text((posisi_x, posisi_y), baris, font=font, fill=(255, 255, 255))
    posisi_y += 62

# 5. Menggabungkan gambar, teks, dan suara menjadi video MP4
print("Sedang merender video...")
clip_gambar = ImageClip(np.array(gambar)).set_duration(audio.duration)
video_akhir = clip_gambar.set_audio(audio)
video_akhir.write_videofile("hasil_video_ai_v3.mp4", fps=24)

print("Selesai! Video berhasil dibuat.")
