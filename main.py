#-----------------------------------
#Importando as bibliotecas
from pathlib import Path
from openpyxl import load_workbook
import time
import string
from funcao import enviar_msg
#-----------------------------------


#----------------------------------------------
#Nome e telefone fictício da empresa fictícia
TELEFONE_EMPRESA = '(11) 2606-9278'
NOME_EMPRESA = 'J.H. COMPANHIA'
#----------------------------------------------


#------------------------------------------------------------
#Caminho para o texto pronto que será enviado pelo whatsapp
CAMINHO_TEXTO = Path(__file__).parent / "texto.txt"
#------------------------------------------------------------


#---------------------------------------------------------------------------------------
#Abrindo o arquivo com o texto que está na mesma pasta e definindo ele como um template
try:    
    with open (CAMINHO_TEXTO, 'r', encoding='utf-8') as arquivo:
        texto = arquivo.read()
        template = string.Template(texto)
except Exception as e:
    print(f"Erro na leitura do arquivo de texto. Erro '{e}'")
#---------------------------------------------------------------------------------------


#----------------------------------------------------------
#Apresentação no terminal
time.sleep(2)
print(f"""
    {'-' * 50} 

    Olá, Seja bem-vindo(a) á automação 'Flash Envio⚡'

    {'-' * 50} 
""")
#----------------------------------------------------------


#--------------------------------------
#Para melhorar a visibilidade dos processos do código
print("Lendo Dados da Planilha....")
print()
time.sleep(2)
#--------------------------------------


#-------------------------------------------------------
#Vai tentar realizar o processo de carregar a planilha
try:
    #Carregando a planilha que já está nessa pasta
    planilha = load_workbook('Planilha_dados.xlsx')
    dados_planilha = planilha.active

#Caso de algum erro, será mostrado no terminal
except Exception as e:
    print(f"Erro ao ler á planilha. Erro '{e}'")
#-------------------------------------------------------


#-----------------------------------------------------------------------------------------------
#Mostrar o total de clientes que tem na planilha
total_clientes = len([linha for linha in dados_planilha.iter_rows(min_row=2) if linha[0].value])
print(f"Total de clientes na planilha: {total_clientes}")
time.sleep(2)
print()
#-----------------------------------------------------------------------------------------------


#------------------------------------------------------------------------------------------------------------------------
#Iterando sobre as linhas da planilhas para pegar os dados necessários e depois colocar cada um em sua lista específica
for indice, linha in enumerate(dados_planilha.iter_rows(min_col=1, max_col=4, min_row=2, values_only=True)):

    print(f"Enviando mensagem para o cliente {indice + 1}/{total_clientes} da planilha....")

    dados_cliente = {
        "nome": linha[0],
        "telefone_clientes": linha[1],
        "data": linha[2],
        "valor": linha[3],
        "telefone_empresa": TELEFONE_EMPRESA,
        "empresa": NOME_EMPRESA 
    }

    texto_final = template.safe_substitute(dados_cliente)

    try:
        #chamando a função do arquivo 'funcoes.py'
        enviar_msg(dados_cliente["telefone_clientes"], texto_final)

    except Exception as e:
        print(f"Erro ao enviar mensagem. Erro '{e}'")

#------------------------------------------------------------------------------------------------------------------------


#--------------------------------------------------------------------------
print()
#Fechando o arquivo onde está o texto
arquivo.close()
print("Mensagens enviadas com sucesso! Automação concluída com sucesso!")
#--------------------------------------------------------------------------