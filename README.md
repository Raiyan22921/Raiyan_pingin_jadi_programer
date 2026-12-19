# Math Story — Paket MCP Server + Web UI (.env)

Paket ini berisi **MCP Server** (`mcp_server.py`) dan **Web UI** (`web_server.py` + `static/index.html`) yang keduanya membaca `RELAY_API_KEY`, `RELAY_BASE_URL`, dan `MODEL` dari file `.env`.

## Struktur File
- `.env.example` — Template konfigurasi API Key, Base URL, dan Model.
- `requirements.txt` — Daftar dependency Python.
- `mcp_server.py` — Server MCP (`FastMCP`) dengan tool `tanya_mathbot`, `buat_soal_cerita`, dan `cek_konfigurasi`.
- `web_server.py` — Backend FastAPI yang melayani tampilan web Math Story.
- `static/index.html` — Antarmuka chat modern dengan Markdown & KaTeX (LaTeX).
- `mcp_config.example.json` — Contoh konfigurasi untuk klien MCP (seperti Claude Desktop / Cursor / VS Code).

## Cara Pakai

1. **Install library**
   ```bash
   pip install -r requirements.txt
   ```

2. **Buat file `.env`**
   Salin `.env.example` menjadi `.env`, lalu isi nilainya:
   ```env
   RELAY_API_KEY=sk-xxxxxxxxxxxx
   RELAY_BASE_URL=https://DOMAIN-RELAY-KAMU/v1
   MODEL=gemini-2.5-flash
   ```

3. **Jalankan sebagai MCP Server**
   ```bash
   python mcp_server.py
   ```

4. **Jalankan tampilan Web UI**
   ```bash
   uvicorn web_server:app --reload --port 8000
   ```
   Lalu buka `http://localhost:8000` di browser.
