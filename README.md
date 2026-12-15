ClearBank — Análise Financeira com Python

Projeto prático de análise, saneamento e consolidação de transações bancárias em CSV utilizando Python nativo (csv, json, datetime), com versões complementares em pandas e visualização em matplotlib.

Estrutura do Projeto

clearbank-analise/
├── desafio-final.ipynb   # Notebook principal com código modular, testes e saídas salvas
├── analise_pandas.py     # Implementação alternativa usando pandas e groupby
├── transacoes.csv        # Base de transações bancárias para execução e testes
├── relatorio.json        # Saída estruturada gerada pelo pipeline
├── grafico.png           # Gráfico de saldo mensal gerado com matplotlib
└── README.md             # Documentação do projeto


Como Executar

Certifique-se de que o arquivo transacoes.csv esteja no mesmo diretório de desafio-final.ipynb.

Abra o arquivo desafio-final.ipynb no Google Colab ou Jupyter Notebook.

Caso execute localmente e deseje rodar as células opcionais, instale as dependências:

pip install pandas matplotlib


Execute todas as células em sequência (Run All).

Saídas Geradas

Terminal / Saída do Notebook: resumo da limpeza (linhas lidas, válidas e inválidas), intervalo entre a data mais antiga e a mais recente, métricas financeiras por mês (quantidade, total de créditos, total de débitos, saldo, média, maior e menor valor) e alerta de transações suspeitas acima de R$ 10.000,00.

relatorio.json: arquivo JSON estruturado contendo a data de geração, totais da validação, resumo mensal e lista de transações suspeitas.

grafico.png: gráfico de barras exibindo a evolução do saldo mensal (Crédito - Débito).
