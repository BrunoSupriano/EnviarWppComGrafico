"""
Envia a imagem do gráfico via WhatsApp usando a API do Twilio.
"""
from twilio.rest import Client


def send_chart_whatsapp(
    account_sid: str,
    auth_token: str,
    from_number: str,
    to_number: str,
    image_url: str,
    message_body: str = "📊 *Relatório de Vendas Mensais 2025*\nSegue o gráfico de desempenho:"
) -> str:
    """
    Envia mensagem WhatsApp com imagem. Retorna o SID da mensagem.

    Parâmetros:
        account_sid  — Twilio Account SID
        auth_token   — Twilio Auth Token
        from_number  — Ex: 'whatsapp:+14155238886'
        to_number    — Ex: 'whatsapp:+5511999999999'
        image_url    — URL pública da imagem PNG
        message_body — Texto que acompanha a imagem
    """
    client = Client(account_sid, auth_token)

    message = client.messages.create(
        from_=from_number,
        to=to_number,
        body=message_body,
        media_url=[image_url]
    )

    print(f"[whatsapp] Mensagem enviada! SID: {message.sid}")
    print(f"[whatsapp] Status: {message.status}")
    return message.sid
