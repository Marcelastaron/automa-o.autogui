# Automação de Cadastro de Produtos com Python

Este projeto realiza automação de cadastro de produtos em um sistema web utilizando Python e a biblioteca PyAutoGUI.

A automação acessa um site, realiza login automaticamente e cadastra produtos a partir de uma planilha CSV, preenchendo os campos do sistema de forma automática.

Esse tipo de automação é útil para tarefas repetitivas de cadastro de dados, economizando tempo e reduzindo erros humanos.


⚙️ Pré-requisitos

Python 3.x

Google Chrome instalado

Sistema operacional Windows


📦 Instalação das Dependências

pip install pyautogui pandas openpyxl


🗂️ Formato do arquivo produtos.csv

O arquivo CSV deve conter as seguintes colunas:

Código, marca, tipo, categoria, preço, custo e observação


🚀 Como Usar

1. Descobrir as coordenadas do mouse 
Se precisar ajustar as posições dos cliques para o seu monitor, execute o script auxiliar:
bashpython posicao_mouse.py
Após 5 segundos, ele exibirá a posição atual do cursor. Use isso para mapear onde estão os campos do sistema.

3. Executar a automação principal

O script irá:

Abrir o Google Chrome via menu Iniciar do Windows
Acessar o sistema e fazer login automaticamente
Ler os produtos do arquivo produtos.csv
Cadastrar cada produto no sistema, campo a campo
Repetir o processo até terminar todos os registros da planilha


⚠️ Atenção

Não mova o mouse enquanto o script estiver rodando
Certifique-se de que a resolução de tela é a mesma usada ao configurar as coordenadas
O script usa pyautogui.PAUSE = 1, adicionando 1 segundo de pausa entre cada ação para maior estabilidade
Caso o sistema esteja lento, aumente o valor de time.sleep() no script


🛠️ Scripts

automacao_cadastro.py
Script principal. Abre o navegador, faz login no sistema e percorre todas as linhas do CSV cadastrando os produtos.
posicao_mouse.py
Script auxiliar. Aguarda 5 segundos e imprime as coordenadas (x, y) do cursor. Útil para identificar onde ficam os campos na tela ao adaptar o script para outro monitor ou resolução.

📌 Tecnologias Utilizadas

PyAutoGUI — automação de mouse e teclado
Pandas — leitura e manipulação do CSV
openpyxl — suporte a arquivos Excel 


📄 Licença

Este projeto é de uso livre para fins educacionais e de estudo.
