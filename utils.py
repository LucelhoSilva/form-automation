"""
Funções auxiliares para preenchimento do formulário
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import random
import time
import config


def criar_driver():
    """Cria e retorna uma instância do Chrome WebDriver"""
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver


def aguardar_carregamento(driver, wait):
    """Aguarda o formulário carregar completamente"""
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "form")))
    print("✓ Formulário carregado!")
    time.sleep(2)


def scroll_para_elemento(driver, elemento):
    """Faz scroll até o elemento ficar visível"""
    driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", elemento)
    time.sleep(0.5)


def clicar_opcao_radio(wait, driver, opcao, numero_pergunta):
    """
    Clica em uma opção de múltipla escolha (radio button)

    Args:
        wait: WebDriverWait instance
        driver: WebDriver instance
        opcao: Texto EXATO da opção a ser clicada
        numero_pergunta: Número da pergunta (para logging)
    """
    try:
        print(f"Pergunta {numero_pergunta}: {opcao}")

        # Tentar diferentes estratégias de XPath
        xpaths = [
            f"//div[@role='radio' and @data-value='{opcao}']",
            f"//div[@role='radio'][@data-value='{opcao}']",
            f"//div[@data-value='{opcao}' and @role='radio']"
        ]

        elemento = None
        for xpath in xpaths:
            try:
                elemento = wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
                break
            except:
                continue

        if elemento is None:
            print(f"❌ Elemento não encontrado para: {opcao}")
            return False

        # Scroll até o elemento
        scroll_para_elemento(driver, elemento)

        # Verificar se já está selecionado
        aria_checked = elemento.get_attribute("aria-checked")
        if aria_checked == "true":
            print(f"  ⚠️  Opção já estava selecionada")

        # Aguardar ser clicável e clicar
        elemento = wait.until(EC.element_to_be_clickable((By.XPATH, xpaths[0])))

        # Usar ActionChains para clicar de forma mais confiável
        actions = ActionChains(driver)
        actions.move_to_element(elemento).click().perform()

        time.sleep(config.PAUSA_ENTRE_CLIQUES)

        # Verificar se foi selecionado
        aria_checked_depois = elemento.get_attribute("aria-checked")
        if aria_checked_depois == "true":
            print(f"  ✓ Selecionado com sucesso")
            return True
        else:
            print(f"  ⚠️  Falha na seleção, tentando novamente...")
            elemento.click()
            time.sleep(0.5)
            return True

    except Exception as e:
        print(f"❌ Erro ao clicar na pergunta {numero_pergunta}: {e}")
        import traceback
        traceback.print_exc()
        return False


def clicar_multiplas_opcoes(wait, driver, opcoes_disponiveis, numero_pergunta):
    """
    Clica em uma ou mais opções de checkbox aleatoriamente

    Args:
        wait: WebDriverWait instance
        driver: WebDriver instance
        opcoes_disponiveis: Lista de opções disponíveis
        numero_pergunta: Número da pergunta (para logging)
    """
    try:
        # Escolher quantidade aleatória de opções
        quantidade = random.randint(1, len(opcoes_disponiveis))
        opcoes_escolhidas = random.sample(opcoes_disponiveis, quantidade)

        print(f"Pergunta {numero_pergunta}: Selecionando {quantidade} opção(ões)")

        for opcao in opcoes_escolhidas:
            try:
                # Tentar diferentes estratégias de XPath
                xpaths = [
                    f"//div[@role='checkbox' and @data-answer-value='{opcao}']",
                    f"//div[@role='checkbox'][@data-answer-value='{opcao}']",
                    f"//div[@data-answer-value='{opcao}' and @role='checkbox']"
                ]

                elemento = None
                for xpath in xpaths:
                    try:
                        elemento = wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
                        break
                    except:
                        continue

                if elemento is None:
                    print(f"  ❌ Elemento não encontrado: {opcao}")
                    continue

                # Scroll até o elemento
                scroll_para_elemento(driver, elemento)

                # Verificar se já está marcado
                aria_checked = elemento.get_attribute("aria-checked")
                if aria_checked == "true":
                    print(f"  ⚠️  '{opcao}' já estava marcado")

                # Aguardar ser clicável
                elemento = wait.until(EC.element_to_be_clickable((By.XPATH, xpaths[0])))

                # Usar ActionChains para clicar
                actions = ActionChains(driver)
                actions.move_to_element(elemento).click().perform()

                time.sleep(config.PAUSA_ENTRE_CLIQUES)

                # Verificar se foi marcado
                aria_checked_depois = elemento.get_attribute("aria-checked")
                if aria_checked_depois == "true":
                    print(f"  ✓ {opcao}")
                else:
                    print(f"  ⚠️  '{opcao}' não foi marcado, tentando novamente...")
                    elemento.click()
                    time.sleep(0.5)

            except Exception as e:
                print(f"  ❌ Erro ao clicar em '{opcao}': {e}")

        return True

    except Exception as e:
        print(f"❌ Erro na pergunta {numero_pergunta}: {e}")
        import traceback
        traceback.print_exc()
        return False


def enviar_formulario(wait, driver):
    """Envia o formulário clicando no botão Enviar"""
    try:
        botao_enviar = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[@id='mG61Hd']/div[2]/div/div[3]/div[1]/div[1]/div/span/span")
            )
        )

        # Scroll até o botão
        scroll_para_elemento(driver, botao_enviar)

        # Clicar usando ActionChains
        actions = ActionChains(driver)
        actions.move_to_element(botao_enviar).click().perform()

        time.sleep(2)
        print("✓ Formulário enviado!")
        return True

    except Exception as e:
        print(f"❌ Erro ao enviar formulário: {e}")
        import traceback
        traceback.print_exc()
        return False


def preencher_formulario():
    """Função principal que preenche o formulário completo"""
    driver = criar_driver()

    try:
        # Acessar o formulário
        driver.get(config.FORMULARIO_URL)
        wait = WebDriverWait(driver, config.TEMPO_ESPERA)

        # Aguardar carregamento
        aguardar_carregamento(driver, wait)

        # Preencher perguntas 1 a 6 (radio buttons)
        perguntas_radio = [
            (config.OPCOES_PERGUNTA_1, 1),
            (config.OPCOES_PERGUNTA_2, 2),
            (config.OPCOES_PERGUNTA_3, 3),
            (config.OPCOES_PERGUNTA_4, 4),
            (config.OPCOES_PERGUNTA_5, 5),
            (config.OPCOES_PERGUNTA_6, 6)
        ]

        for opcoes, numero in perguntas_radio:
            opcao_escolhida = random.choice(opcoes)
            if not clicar_opcao_radio(wait, driver, opcao_escolhida, numero):
                print(f"⚠️  Continuando mesmo com erro na pergunta {numero}...")

        # Preencher pergunta 7 (checkboxes - múltipla escolha)
        if not clicar_multiplas_opcoes(wait, driver, config.OPCOES_PERGUNTA_7, 7):
            print(f"⚠️  Continuando mesmo com erro na pergunta 7...")

        # Enviar formulário se configurado
        if config.ENVIAR_FORMULARIO:
            if not enviar_formulario(wait, driver):
                print(f"⚠️  Erro ao enviar, mas formulário foi preenchido")

        print("✅ Formulário preenchido com sucesso!")
        return True

    except Exception as e:
        print(f"❌ Erro geral: {e}")
        import traceback
        traceback.print_exc()
        return False

    finally:
        driver.quit()