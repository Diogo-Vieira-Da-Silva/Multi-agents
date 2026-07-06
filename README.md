# Multi-Agent Tech Team

## English

### What it is
Multi-Agent Tech Team is a web application built in Python that orchestrates an AI squad powered by Ollama to run entirely on your local machine. Using the CrewAI framework and a Streamlit interface, it allows users to trigger collaborative workflows where different AI agents communicate, pass tasks to one another, and deliver cohesive results without relying on cloud APIs.

### How it was created
* **Framework Orchestration:** Built using the latest native `LLM` class from `crewai` to manage agent collaboration and task dependency sequentially.
* **Local LLM Integration:** Connected to an isolated local instance of Ollama running the lightweight `gemma2:2b` model to ensure zero-cost execution and complete data privacy.
* **Modern Interface:** Implemented with `streamlit` to replace the standard command-line terminal with an interactive, user-friendly browser window.
* **Decoupled Logic:** The design separates the core agent logic and execution loops from the frontend UI rendering.

### What it does
* Runs a cooperative network of 2 specialized AI agents (Senior Researcher and Tech Content Writer).
* Processes research tasks sequentially, ensuring the Writer waits for the Researcher's insights before starting.
* Accepts dynamic topics from the user via a text input field in the browser.
* Features a real-time loading spinner to indicate background processing during local model inference.
* Displays the final collaborative output beautifully formatted in Markdown.
* Runs 100% locally with zero API keys required (`.env` configuration is not needed).

### How to use
1. Make sure the Ollama application is open and running on your computer.
2. Open a terminal in your project directory.
3. Run the application using the Streamlit command:
   ```bash
   streamlit run app.py

   Use the web interface to:

Enter any technology topic you want to analyze.

Click "Iniciar Trabalho da Equipe" to trigger the agents.

View the final generated report directly on the screen.

Notes
The performance and response speed depend entirely on your local hardware (CPU/GPU and free RAM).

The script is configured for gemma2:2b as it requires only ~1.6 GiB of available system memory.

If you want to use heavier models like llama3, ensure you have at least 4.7 GB of free RAM and update the model string in the code.

----------------------------------------------TRADUÇÃO---------------------------------------
# Multi-Agent Tech Team

## Português

### O que é
Multi-Agent Tech Team é uma aplicação web em Python que orquestra uma equipe de agentes de Inteligência Artificial alimentada pelo Ollama para rodar inteiramente na sua máquina local. Utilizando o framework CrewAI e uma interface em Streamlit, o sistema permite disparar fluxos de trabalho colaborativos onde diferentes agentes de IA conversam, passam tarefas entre si e entregam resultados consolidados sem depender de APIs na nuvem.

### Como foi criado
* **Orquestração de Framework:** Desenvolvido utilizando a classe nativa mais recente `LLM` do `crewai` para gerenciar a colaboração dos agentes e a dependência de tarefas de forma sequencial.
* **Integração de LLM Local:** Conectado a uma instância local do Ollama executando o modelo leve `gemma2:2b` para garantir execução com custo zero e total privacidade dos dados.
* **Interface Moderna:** Implementado com `streamlit` para substituir o terminal de linha de comando padrão por uma janela interativa e amigável direto no navegador.
* **Lógica Desacoplada:** O design separa a lógica central dos agentes e loops de execução da renderização visual da interface gráfica.

### O que faz
* Executa uma rede cooperativa de 2 agentes de IA especializados (Pesquisador Sênior e Escritor de Conteúdo Tech).
* Processa tarefas de forma sequencial, garantindo que o Escritor aguarde os insights do Pesquisador antes de começar.
* Aceita tópicos dinâmicos inseridos pelo usuário através de um campo de texto no navegador.
* Apresenta um indicador de carregamento (`spinner`) em tempo real para sinalizar o processamento em segundo plano enquanto o modelo local pensa.
* Exibe o resultado final colaborativo formatado elegantemente em Markdown na tela.
* Roda 100% localmente sem a necessidade de chaves de API (dispensa configuração de arquivo `.env`).

### Como usar
1. Certifique-se de que o aplicativo do Ollama está aberto e rodando no seu computador.
2. Abra um terminal na pasta do seu projeto.
3. Execute a aplicação utilizando o comando do Streamlit:
   ```bash
   streamlit run app.py
Use a interface web para:

Digitar qualquer tópico de tecnologia que você deseja analisar.

Clicar em "Iniciar Trabalho da Equipe" para ativar os agentes.

Visualizar o relatório final gerado diretamente na tela.

Observações
O desempenho e a velocidade de resposta dependem inteiramente do hardware da sua máquina (CPU/GPU e RAM livre).

O script está configurado para o gemma2:2b por ser um modelo leve que exige apenas cerca de 1.6 GiB de memória RAM disponível.

Caso queira utilizar modelos mais pesados como o llama3, certifique-se de liberar pelo menos 4.7 GB de memória RAM e mude o nome do modelo no código.