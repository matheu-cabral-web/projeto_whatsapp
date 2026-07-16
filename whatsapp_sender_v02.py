#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Envio automático de mensagens via WhatsApp Web usando pywhatkit.
Requer: pip install pywhatkit
"""

import pywhatkit
import random
import time
import logging
from datetime import datetime, timedelta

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
LINK_GRUPO = "SEU_GRUPO_AQUI"

# ─── Lista de contatos ─────────────────────────────────────────────────────────
# Adicione os contatos no formato: {"phone": "+55XXXXXXXXXXX", "name": "Nome"}
# O código do país é obrigatório (ex: +55 Brasil, +51 Peru, +34 Espanha)
CONTACTS = [
    {"phone": "+5521999999999", "name": "Teteu_01"},
    {"phone": "+5521999999999", "name": "Teteu_02"},
    # Adicione mais contatos aqui...
]

# ─── Configurações de tempo ────────────────────────────────────────────────────
MIN_WAIT_MINUTES    = 1   # espera mínima entre mensagens (minutos)
MAX_WAIT_MINUTES    = 5   # espera máxima entre mensagens (minutos)
SECONDS_BEFORE_SEND = 30  # tempo para o WhatsApp Web carregar antes de enviar
SECONDS_TO_CLOSE    = 3   # tempo antes de fechar a aba do navegador

# ─── Funções auxiliares ────────────────────────────────────────────────────────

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

def next_send_time(wait_minutes: int) -> tuple[int, int]:
    """Retorna (hora, minuto) daqui a `wait_minutes` minutos."""
    send_time = datetime.now() + timedelta(minutes=wait_minutes)
    return send_time.hour, send_time.minute


def send_messages(contacts: list[dict]) -> None:
    """Percorre a lista de contatos e envia a mensagem para cada um."""
    total = len(contacts)

    for idx, contact in enumerate(contacts, start=1):
        phone = contact["phone"]
        name  = contact.get("name", phone)
        msg   = build_message(name)
        wait  = random.randint(MIN_WAIT_MINUTES, MAX_WAIT_MINUTES)
        hour, minute = next_send_time(wait)

        log.info(f"[{idx}/{total}] Preparando envio para {name} ({phone})")
        log.info(f"  Agendado : {hour:02d}:{minute:02d}  (aguardando ~{wait} min)")

        try:
            pywhatkit.sendwhatmsg(
                phone,
                msg,
                hour,
                minute,
                SECONDS_BEFORE_SEND,
                True,             # fechar aba automaticamente
                SECONDS_TO_CLOSE,
            )
            log.info(f"  ✅ Mensagem enviada com sucesso para {name}")
        except Exception as e:
            log.error(f"  ❌ Falha ao enviar para {name}: {e}")

        # Pausa extra entre envios para o navegador fechar corretamente
        if idx < total:
            pause = random.randint(5, 10)
            log.info(f"  Aguardando {pause}s antes do próximo envio...\n")
            time.sleep(pause)

    log.info("─── Envio concluído ───")


# ─── Execução ──────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    log.info("Iniciando envio de mensagens via WhatsApp Web")
    log.info(f"Total de contatos: {len(CONTACTS)}")
    log.info(f"Intervalo entre mensagens: {MIN_WAIT_MINUTES}–{MAX_WAIT_MINUTES} min\n")

    send_messages(CONTACTS)
