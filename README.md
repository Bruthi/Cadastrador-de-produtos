# Cadastrador de Produtos

Projeto desenvolvido durante meus estudos em Python para automatizar o cadastro de produtos em uma página web.

A aplicação utiliza **PyAutoGUI** para controlar mouse e teclado automaticamente e **Pandas** para ler uma base de dados em formato CSV, preenchendo os campos do formulário de forma automática.

## Tecnologias utilizadas

- Python 3
- Pandas
- PyAutoGUI

## Funcionalidades

- Leitura dos produtos em um arquivo CSV
- Login automático no sistema
- Preenchimento automático do formulário
- Cadastro de todos os produtos da planilha
- Inserção automática de observações quando existentes

## Observações

Como o projeto utiliza automação por coordenadas da tela, pode ser necessário ajustar os valores dos comandos `pyautogui.click()` caso a resolução do monitor seja diferente da utilizada durante o desenvolvimento.
