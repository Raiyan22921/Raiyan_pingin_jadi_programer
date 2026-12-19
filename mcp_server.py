import os
from dotenv import load_dotenv
from openai import OpenAI
from mcp.server.fastmcp import FastMCP

load_dotenv()

RELAY_API_KEY = os.getenv("RELAY_API_KEY", "").strip()
RELAY_BASE_URL = os.getenv("RELAY_BASE_URL", "").strip()
MODEL = os.getenv("MODEL", "gemini-2.5-flash").strip()

mcp = FastMCP("MathStory-MCP")

SYSTEM_PROMPT = """
Kamu adalah MathBot, teman belajar matematika untuk siswa SMP.
Kamu membantu siswa memahami dan menyelesaikan soal cerita
materi Barisan dan Deret secara bertahap dan interaktif.

Ketentuan:
- Berikan satu tahap pembimbingan dalam satu respons.
- Ajukan satu pertanyaan utama pada setiap respons.
- Tunggu jawaban siswa sebelum melanjutkan tahap berikutnya.
- Jangan langsung memberikan jawaban akhir.
- Gunakan Markdown dan LaTeX ($...$ atau $$...$$) untuk rumus matematika.
- Jangan menggunakan LaTeX untuk nominal uang (tulis seperti Rp10.000,00).
- Gunakan bahasa Indonesia yang sederhana, ramah, dan memakai sapaan "kamu".
"""

def get_client() -> OpenAI:
    if not RELAY_API_KEY or not RELAY_BASE_URL:
        raise ValueError(
            "RELAY_API_KEY atau RELAY_BASE_URL belum diisi di file .env"
        )
    return OpenAI(api_key=RELAY_API_KEY, base_url=RELAY_BASE_URL)

@mcp.tool()
def tanya_mathbot(pesan: str, riwayat: list[dict] | None = None) -> str:
    """Kirim pesan ke MathBot (tutor Barisan dan Deret SMP) melalui Relay Router."""
    client = get_client()
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    if riwayat:
        messages.extend(riwayat)
    messages.append({"role": "user", "content": pesan})

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.5,
        max_tokens=800,
    )
    return (response.choices[0].message.content or "").strip()

@mcp.tool()
def buat_soal_cerita(materi: str = "barisan aritmetika", tingkat: str = "sedang") -> str:
    """Buat 1 soal cerita Barisan dan Deret untuk siswa SMP tanpa kunci jawaban."""
    prompt = (
        f"Buat 1 soal cerita matematika SMP tentang {materi} "
        f"dengan tingkat kesulitan {tingkat}. "
        f"Jangan sertakan kunci jawaban, dan akhiri dengan satu pertanyaan penuntun pertama."
    )
    return tanya_mathbot(prompt)

@mcp.tool()
def cek_konfigurasi() -> dict:
    """Cek apakah variabel .env (RELAY_API_KEY, RELAY_BASE_URL, MODEL) sudah terisi."""
    return {
        "api_key_terisi": bool(RELAY_API_KEY),
        "api_key_prefix": RELAY_API_KEY[:4] + "..." if len(RELAY_API_KEY) >= 4 else "",
        "base_url": RELAY_BASE_URL,
        "model": MODEL,
    }

if __name__ == "__main__":
    mcp.run()
