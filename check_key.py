import json
from google.oauth2 import service_account

SERVICE_ACCOUNT_FILE = "credentials.json"  # Substitui pelo teu nome

try:
    with open(SERVICE_ACCOUNT_FILE) as f:
        info = json.load(f)

    # Tenta carregar as credenciais
    creds = service_account.Credentials.from_service_account_info(info)
    print("✅ O formato do JSON está correto!")
    print(f"📧 Email da Conta de Serviço: {creds.service_account_email}")

except Exception as e:
    print(f"❌ Erro ao ler a chave: {e}")
