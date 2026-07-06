import streamlit as st
from crewai import Agent, Task, Crew, Process, LLM

# Configuração da página web (Streamlit)
st.set_page_config(page_title="Equipe de Multi-Agentes", page_icon="🤖", layout="wide")
st.title("🤖 Minha Equipe de Multi-Agentes (Ollama)")
st.write("O progresso aparecerá aqui embaixo assim que os agentes terminarem.")

# 1. CONFIGURAR O OLLAMA NATIVO
llm_local = LLM(
    model="ollama/gemma2:2b",
    base_url="http://localhost:11434"
)

# 2. DEFINIÇÃO DOS AGENTES
pesquisador = Agent(
    role="Pesquisador Sênior de Tecnologia",
    goal="Descobrir e analisar as últimas tendências em {topico}",
    backstory="Você é um pesquisador obstinado que adora desmistificar novas tecnologias.",
    verbose=True,
    allow_delegation=False,
    llm=llm_local
)

escritor = Agent(
    role="Criador de Conteúdo Tech",
    goal="Transformar análises complexas em artigos de blog engajantes",
    backstory="Você é um escritor dinâmico, famoso por criar artigos claros e informativos.",
    verbose=True,
    allow_delegation=False,
    llm=llm_local
)

# 3. DEFINIÇÃO DAS TAREFAS
tarefa_pesquisa = Task(
    description="Realize uma pesquisa aprofundada sobre {topico}. Identifique os 3 principais pontos de impacto.",
    expected_output="Um relatório em tópicos detalhando as 3 principais tendências.",
    agent=pesquisador
)

tarefa_escrita = Task(
    description="Usando o relatório da pesquisa, escreva um post de blog curto.",
    expected_output="Um post de blog em formato Markdown pronto para publicação.",
    agent=escritor
)

# 4. ORQUESTRAÇÃO DA EQUIPE
equipe = Crew(
    agents=[pesquisador, escritor],
    tasks=[tarefa_pesquisa, tarefa_escrita],
    process=Process.sequential
)

# Interface do Usuário para disparar a execução
topico_input = st.text_input("Digite o tópico para a IA pesquisar:", "Inteligência Artificial")

if st.button("Iniciar Trabalho da Equipe"):
    with st.spinner("Os agentes estão trabalhando... Isso pode levar alguns minutos dependendo do seu PC."):
        # Executa o CrewAI
        resultado = equipe.kickoff(inputs={"topico": topico_input})
        
        # Exibe o resultado final lindamente na tela do navegador
        st.success("Trabalho concluído com sucesso!")
        st.subheader("📝 Resultado Final:")
        st.markdown(resultado)