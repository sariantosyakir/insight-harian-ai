import json
import os
import pathlib
import subprocess
import urllib.request

supabase_url = os.environ["SUPABASE_URL"].rstrip("/")
supabase_key = os.environ["SUPABASE_SERVICE_ROLE_KEY"]

# Uji koneksi ke Supabase tanpa menampilkan secret
request = urllib.request.Request(
    f"{supabase_url}/rest/v1/settings?select=key&limit=1",
    headers={
        "apikey": supabase_key,
        "Authorization": f"Bearer {supabase_key}",
    },
)

with urllib.request.urlopen(request, timeout=30) as response:
    if response.status != 200:
        raise RuntimeError(f"Supabase HTTP {response.status}")
    print("Supabase connection: OK")

# Render video pilot 3 detik untuk menguji FFmpeg
output_dir = pathlib.Path("output")
output_dir.mkdir(exist_ok=True)
output_file = output_dir / "insight-harian-pipeline-test.mp4"

subprocess.run(
    [
        "ffmpeg",
        "-y",
        "-f", "lavfi",
        "-i", "color=c=0x102A43:s=1080x1920:d=3",
        "-vf",
        "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:"
        "text='Insight Harian - Pipeline OK':fontcolor=white:fontsize=52:"
        "x=(w-text_w)/2:y=(h-text_h)/2",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        str(output_file),
    ],
    check=True,
)

print(f"Video pilot berhasil dibuat: {output_file}")
