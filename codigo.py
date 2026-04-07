import pyautogui
import time
import pandas as pd

pyautogui.PAUSE = 1

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# passo a passo do seu programa
# Passo 1: entrar no navegador 
pyautogui.press("win")      
pyautogui.write("opera")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
# Fazer uma pausa maior pro site carregar
time.sleep(5)

# Passo 2: Fazer login
pyautogui.click(x=713, y=394)
pyautogui.write("EmailTeste@aaaa.com")
pyautogui.press("tab")
pyautogui.write("123456")
pyautogui.press("tab")
pyautogui.press("enter")

# Passo 3: Abrir a base de dados
tabela = pd.read_csv("produtos.csv")

# Passo 4: Cadastrar 1 produto
for linha in tabela.index:
    pyautogui.click(x=708, y=276)
    
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")
    
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")

    pyautogui.press("enter")
    pyautogui.scroll(9999)

# Passo 5: Repetir o passo 4 até acabar a lista de produtos