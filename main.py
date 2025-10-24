import time
import config
from utils import preencher_formulario


def exibir_banner():
    """Exibe banner inicial com informações da execução"""
    print("\n" + "="*60)
    print("🤖 BOT DE PREENCHIMENTO DE FORMULÁRIOS")
    print("="*60)
    print(f"📋 URL: {config.FORMULARIO_URL}")
    print(f"🔄 Execuções: {config.NUMERO_DE_EXECUCOES}")
    print(f"⏱️  Pausa entre execuções: {config.PAUSA_ENTRE_EXECUCOES}s")
    print(f"📤 Enviar formulário: {'Sim' if config.ENVIAR_FORMULARIO else 'Não'}")
    print("="*60 + "\n")


def exibir_resumo(sucesso, falhas, total):
    """Exibe resumo final da execução"""
    print("\n" + "="*60)
    print("🏁 RESUMO FINAL")
    print("="*60)
    print(f"✅ Sucessos: {sucesso}/{total}")
    print(f"❌ Falhas: {falhas}/{total}")

    if falhas == 0:
        print("🎉 Todas as execuções foram concluídas com sucesso!")
    elif sucesso > 0:
        taxa_sucesso = (sucesso / total) * 100
        print(f"📊 Taxa de sucesso: {taxa_sucesso:.1f}%")

    print("="*60 + "\n")


def main():
    """Função principal"""
    exibir_banner()

    sucesso = 0
    falhas = 0

    for i in range(config.NUMERO_DE_EXECUCOES):
        print(f"\n{'─'*60}")
        print(f"📝 EXECUÇÃO {i+1} de {config.NUMERO_DE_EXECUCOES}")
        print(f"{'─'*60}")

        if preencher_formulario():
            sucesso += 1
        else:
            falhas += 1

        # Pausa entre execuções (exceto na última)
        if i < config.NUMERO_DE_EXECUCOES - 1:
            print(f"\n⏳ Aguardando {config.PAUSA_ENTRE_EXECUCOES}s antes da próxima execução...")
            time.sleep(config.PAUSA_ENTRE_EXECUCOES)

    exibir_resumo(sucesso, falhas, config.NUMERO_DE_EXECUCOES)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Execução interrompida pelo usuário!")
    except Exception as e:
        print(f"\n\n❌ Erro fatal: {e}")