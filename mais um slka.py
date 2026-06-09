from playwright import sync_api
import time

def rodaryoutube():
    print('rodando youtube')
    with sync_api.sync_playwright() as isso:
        navegador=isso.chromium.launch(headless=False)
        nova=navegador.new_page()
        nova.goto("https://www.youtube.com")
        nova.get_by_placeholder("Pesquisar").fill("curso python guanabara")
        nova.keyboard.press("Enter")

        time.sleep(300)
        nova.close()


def rodaremail():
    print('rodar email')
    with sync_api.sync_playwright() as isso:
        print('iniciando conta...')
        navegador = isso.chromium.launch(headless=False)
        nova = navegador.new_page()
        nova.goto("https://mail.google.com")
        nova.get_by_role("button", name="Criar conta").click()
        nova.get_by_text("Para uso pessoal").click()
        nova.get_by_label("Nome", exact=True).fill("Teste")
        nova.get_by_label("Sobrenome (opcional)").fill("Maisteste")
        nova.get_by_role("button", name="Avançar").click()
        nova.get_by_label("Dia").fill("15")
        nova.get_by_label("Ano").fill("2005")

        nova.get_by_role("combobox", name="Mês").click()
        nova.wait_for_timeout(1000)

        nova.get_by_role("option", name="Junho").click()
        nova.wait_for_timeout(1000)

        nova.get_by_role("combobox", name="Gênero").click()
        nova.wait_for_timeout(1000)

        nova.get_by_role("option", name="Prefiro não dizer").click()
        nova.wait_for_timeout(1000)

        nova.get_by_role("button", name="Avançar").click()
        nova.get_by_text("Criar seu próprio endereço do Gmail").click()
        nova.wait_for_timeout(1000)

        nova.get_by_label("Criar um endereço do Gmail").fill("testemaiss323")
        nova.wait_for_timeout(1000)

        nova.get_by_role("button", name="Avançar").click()
        nova.wait_for_selector("input[type='password']", state="visible", timeout=5000)
        nova.wait_for_timeout(1000)

        nova.locator("input[type='password']").first.fill("TESTE4141")
        nova.wait_for_timeout(500)

        nova.locator("input[type='password']").last.fill("TESTE4141")
        nova.wait_for_timeout(500)

        nova.get_by_role("button", name="Avançar").click()

        time.sleep(300)
        nova.close()

def ola():
    return ('--------------------------------\n'
          '-----sistemas de automaçao------\n'
          '--------------------------------')

class Automatizador:
    def __init__(self,automatizar=''):
        self.automatizar=automatizar
    def add(self):
        print(ola())
        while True:

            self.automatizar=input(' 1 - curso python do youtube\n'
                                   ' 2 - ciardor de conta gmail \n'
                                   'R: ')
            if self.automatizar=='1':
                print('curso python do youtube>>')
                rodaryoutube()

            elif self.automatizar=='2':
                print('cadastro de uma conta em google')
                rodaremail()

            else:
                print('não é possivel..')


g1=Automatizador()
g1.add()





