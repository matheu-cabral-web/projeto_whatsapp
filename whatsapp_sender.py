#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Envio automático de mensagens via WhatsApp Web usando pywhatkit.
Requer: uv add pywhatkit
"""

import pywhatkit
import random
import time
import logging

# ─── Configuração de log ───────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("whatsapp_sender.log", encoding="utf-8"),
    ],
)
log = logging.getLogger(__name__)

# ─── Link do grupo ─────────────────────────────────────────────────────────────
LINK_GRUPO = "https://chat.whatsapp.com/GVqEfHXDqUEGGDYCNlQwDD"

# ─── Lista de contatos ─────────────────────────────────────────────────────────
# Adicione os contatos no formato: {"phone": "+55XXXXXXXXXXX", "name": "Nome"}
# O código do país é obrigatório (ex: +55 Brasil, +51 Peru, +34 Espanha)
CONTACTS = [
    {"phone": "+5521975133862", "name": "Teteu_01"},
    {"phone": "+5521975133862", "name": "Teteu_02"},
    # Adicione mais contatos aqui...
]

# ─── Configurações de tempo ────────────────────────────────────────────────────
SECONDS_BEFORE_SEND = 15   # tempo para o WhatsApp Web carregar antes de enviar
                            # aumente para 20-25 se sua internet for lenta
SECONDS_TO_CLOSE    = 3    # tempo antes de fechar a aba do navegador
MIN_WAIT_SECONDS    = 10   # pausa mínima entre um envio e outro
MAX_WAIT_SECONDS    = 20   # pausa máxima entre um envio e outro

# ─── Funções ──────────────────────────────────────────────────────────────────

def build_message(name: str) -> str:
    """Monta a mensagem personalizada com o nome do contato."""
    return (
        f"¡Hola! {name}\n"
        "Soy el profesor César Alarcón. Estamos creando una comunidad de "
        "profesionales y estudiantes interesados en la traducción audiovisual. "
        "Será un espacio para compartir novedades, recursos, oportunidades de "
        f"formación y experiencias del sector. Si te interesa, puedes unirte "
        f"a través de este enlace {LINK_GRUPO}"
    )


def send_messages(contacts: list[dict]) -> None:
    """Percorre a lista de contatos e envia a mensagem para cada um."""
    total = len(contacts)

    for idx, contact in enumerate(contacts, start=1):
        phone = contact["phone"]
        name  = contact.get("name", phone)
        msg   = build_message(name)

        log.info(f"[{idx}/{total}] Enviando para {name} ({phone})...")

        try:
            pywhatkit.sendwhatmsg_instantly(
                phone,
                msg,
                SECONDS_BEFORE_SEND,
                True,              # fechar aba automaticamente
                SECONDS_TO_CLOSE,
            )
            log.info(f"  ✅ Mensagem enviada com sucesso para {name}")
        except Exception as e:
            log.error(f"  ❌ Falha ao enviar para {name}: {e}")

        # Pausa entre envios para o navegador fechar corretamente
        if idx < total:
            pause = random.randint(MIN_WAIT_SECONDS, MAX_WAIT_SECONDS)
            log.info(f"  Aguardando {pause}s antes do próximo envio...\n")
            time.sleep(pause)

    log.info("─── Envio concluído ───")


# ─── Execução ──────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    log.info("Iniciando envio de mensagens via WhatsApp Web")
    log.info(f"Total de contatos: {len(CONTACTS)}\n")

    send_messages(CONTACTS)
