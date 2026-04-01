"""
Automação principal:
  1. Gera o gráfico
  2. Faz upload para imgbb (URL pública permanente, sem ngrok)
  3. Envia o gráfico pelo WhatsApp via Twilio
"""
import os
from dotenv import load_dotenv

from generate_chart import generate_chart
from upload_image import upload_to_imgbb
from send_whatsapp import send_chart_whatsapp

load_dotenv()

TWILIO_ACCOUNT_SID = os.environ["TWILIO_ACCOUNT_SID"]
TWILIO_AUTH_TOKEN  = os.environ["TWILIO_AUTH_TOKEN"]
TWILIO_WA_FROM     = os.environ["TWILIO_WHATSAPP_FROM"]
WHATSAPP_TO        = os.environ["WHATSAPP_TO"]
IMGBB_API_KEY      = os.environ["IMGBB_API_KEY"]

# ── 1. Gerar gráfico ──────────────────────────
print("\n═══ [1/3] Gerando gráfico... ═══")
chart_path = generate_chart()

# ── 2. Upload para imgbb ──────────────────────
print("\n═══ [2/3] Fazendo upload da imagem... ═══")
image_url = upload_to_imgbb(chart_path, IMGBB_API_KEY)

# ── 3. Enviar pelo WhatsApp ───────────────────
print("\n═══ [3/3] Enviando mensagem WhatsApp... ═══")
sid = send_chart_whatsapp(
    account_sid  = TWILIO_ACCOUNT_SID,
    auth_token   = TWILIO_AUTH_TOKEN,
    from_number  = TWILIO_WA_FROM,
    to_number    = WHATSAPP_TO,
    image_url    = image_url,
)

print(f"\n✅ Concluído! SID: {sid}")
