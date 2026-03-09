#pip install pyautogui


import pyautogui
import time
import pandas


#Passo 1 - entrar no sistema da empresaCAHA000273
pyautogui.PAUSE = 1 #Pause 1 segundo por cada 
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.press("win") #abrir janela windows 
pyautogui.write("Google")
pyautogui.press("enter")

#Passo 2 - logar no sistema da empresa
pyautogui.write(link)   
pyautogui.press("enter")
time.sleep(2)

pyautogui.click(x=1028, y=474)
pyautogui.write("pythonimpressionador@gmail.com")

pyautogui.press("tab") 
pyautogui.write("senha12345678")
pyautogui.click(x=1001, y=676)

#Passo 3 - abrir a base de dados 
#pip install pandas openpyxl
tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:
    # Passo 4: Cadastrar 1 Produto
    pyautogui.click(x=879, y=317)
    codigo = tabela.loc[linha,"codigo"]
    pyautogui.write(codigo)
    pyautogui.press("tab")

    #Marca
    marca = str(tabela.loc[linha,"marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    #Tipo
    tipo = str(tabela.loc[linha,"tipo"])      

    pyautogui.write(tipo)
    pyautogui.press("tab")

    #Categoria
    categoria = str(tabela.loc[linha,"categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    #Preço
    preco = str(tabela.loc[linha,"preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    #Custo
    custo = str(tabela.loc[linha,"custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    #Obs
    obs = str(tabela.loc[linha,"obs"])     

    if obs != "nan":    
        pyautogui.write(obs)    

    pyautogui.press("tab")

    pyautogui.press("enter")

    #volta início da tela
    pyautogui.scroll(5000)

#Passo 5 - Repetir o passo 4 até terminar a tabela
