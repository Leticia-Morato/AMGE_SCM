# AMGE - Módulo de Check-in por QR Code (versão inicial)
# Autora: Letícia da Silva Morato

participantes = {
    "AMGE-001": "Ana Silveira",
    "AMGE-002": "Bruno Costa",
    "AMGE-003": "Carlos Medeiros",
}
presentes = set()


def realizar_checkin(codigo_qr):
    """Registra a presença do participante a partir do código lido no QR Code."""
    if codigo_qr not in participantes:
        return "Código inválido: participante não encontrado."
    if codigo_qr in presentes:
        return f"{participantes[codigo_qr]} já realizou o check-in."
    presentes.add(codigo_qr)
    return f"Check-in confirmado: {participantes[codigo_qr]}."


if __name__ == "__main__":
    print(realizar_checkin("AMGE-001"))
    print(realizar_checkin("AMGE-001"))
    print(realizar_checkin("AMGE-999"))
