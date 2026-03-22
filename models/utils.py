import logging

def get_logger():
    logging.basicConfig(level=logging.INFO)
    return logging.getLogger("bank_bot")

def format_check(text):
    """Ստուգում է, որ պատասխանը սկսվի ճիշտ դիմելաձևով"""
    prefix = "Հարգելի՛ հաճախորդ"
    if not text.strip().startswith(prefix):
        return f"{prefix}, {text}"
    return text