import pywhatkit
import time

def enviar_msg(numero_telefone, mensagem):
    pywhatkit.sendwhatmsg_instantly(numero_telefone, mensagem, wait_time=20)
    time.sleep(3)