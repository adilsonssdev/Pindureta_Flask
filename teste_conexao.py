from sheets import adicionar_registro

try:
    print("Tentando inserir dados na planilha...")

    # Testando a função com dados fictícios
    adicionar_registro(
        nome="Usuário Teste", descricao="Teste de integração via script", valor="100.00"
    )

    print("✅ Sucesso! O registro foi adicionado.")
    print("Verifique sua planilha no Google Sheets.")

except Exception as e:
    print(f"❌ Erro ao inserir dados: {e}")
