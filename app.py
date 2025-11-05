
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# --- Configuração da Página e CSS para Fundo Vermelho Forte ---
st.set_page_config(layout="wide", page_title="Análise Fiscal e Operacional V3 (Vermelho)",
                     initial_sidebar_state="expanded") 

# Definição das cores do tema (TEMA: VERMELHO E BRANCO)
PRIMARY_COLOR = "#A00000"    # Vermelho Escuro (Dark Red) - Para acentuação e Sidebar
SECONDARY_COLOR = "#FF3333"  # Vermelho Vivo Solicitado - Para o fundo principal
TEXT_COLOR = "#FFFFFF"       # Branco (White) - Texto para alto contraste sobre fundos escuros/vermelhos
LEGIBLE_TEXT_COLOR = "#1C2833" # Preto quase puro - Usado para texto sobre fundo claro (legibilidade máxima)
LOGO_URL = "https://share.google/yAtOmYvzNX1bGGiD5" # URL do Logo fornecido pelo usuário

# CSS personalizado para o fundo vermelho forte e alto contraste
st.markdown(
    f"""
    <style>
    /* Fundo principal do aplicativo: Vermelho Forte */
    .stApp {{
        background-color: {SECONDARY_COLOR}; 
    }}
    
    /* Barra Lateral (Sidebar): Fundo Vermelho Escuro, Texto Branco (Alto Contraste) */
    .stSidebar {{
        background-color: {PRIMARY_COLOR} !important; 
    }}
    .stSidebar .stMarkdown, 
    .stSidebar .stText, 
    .stSidebar label, 
    .stSidebar h1, .stSidebar h2, .stSidebar h3, .stSidebar h4, .stSidebar h5, .stSidebar h6 {{
        color: {TEXT_COLOR} !important; /* BRANCO (Texto sobre Vermelho Escuro) */
    }}

    /* Garante que o título principal e a descrição inicial (fora do bloco) sejam BRANCOS (Texto sobre Vermelho Forte) */
    .stApp > header + div h1,
    .stApp > header + div + div .stMarkdown p,
    .stApp > header + div + div .stText p,
    /* Garante que o st.image e st.write também sejam brancos no topo */
    .stApp > header + div .stImage,
    .stApp > header + div .stImage img {{
        margin-top: -15px !important; /* Ajuste fino para encaixar o logo */
        max-width: 125px;
        height: auto;
    }}
    /* Corrigir a cor do texto do cabeçalho que agora está em colunas */
    .stApp > header + div .stColumn h1 {{
        color: {TEXT_COLOR} !important;
    }}


    /* Contêiner de conteúdo principal (o bloco onde ficam os gráficos): Fundo Quase Branco */
    .main .block-container {{
        padding-top: 2rem;
        padding-right: 2rem;
        padding-left: 2rem;
        padding-bottom: 2rem;
        background-color: rgba(255, 255, 255, 0.98); /* Quase branco */
        border-radius: 16px; /* Cantos mais arredondados */
        box-shadow: 0 15px 30px 0 rgba(0, 0, 0, 0.7); /* Sombra ainda mais forte */
        margin-top: 1rem;
    }}
    
    /* Títulos DENTRO do container principal: Vermelho Escuro (PRIMARY_COLOR) para alto contraste no fundo branco */
    .main .block-container h1, 
    .main .block-container h2, 
    .main .block-container h3, 
    .main .block-container h4, 
    .main .block-container h5, 
    .main .block-container h6, 
    .main .block-container .stMetric > div:first-child {{
        color: {PRIMARY_COLOR} !important; 
        font-weight: 700;
    }}
    
    /* Texto principal DENTRO do container principal: Preto quase puro (LEGIBILIDADE) */
    .main .block-container .stMarkdown, 
    .main .block-container .stText, 
    .main .block-container .stAlert, 
    .main .block-container label, 
    .main .block-container .stMetric > div:last-child,
    .main .block-container p {{
        color: {LEGIBLE_TEXT_COLOR} !important; 
    }}
    
    /* Estilo para botões primários */
    .stButton>button {{
        background-color: {PRIMARY_COLOR}; /* Vermelho Escuro */
        color: {TEXT_COLOR}; /* Texto Branco no botão vermelho escuro */
        border-radius: 12px;
        border: 2px solid {TEXT_COLOR}; /* Borda Branca */
        font-weight: bold;
        transition: all 0.2s ease;
    }}
    .stButton>button:hover {{
        background-color: #C00000; /* Vermelho ligeiramente mais claro */
        border-color: {PRIMARY_COLOR};
    }}
    
    /* Ajuste de cor para o valor das métricas (KPIs) */
    [data-testid="stMetricValue"] {{
        color: {PRIMARY_COLOR} !important;
        font-size: 2.5rem;
    }}
    /* Ajuste de cor para o delta das métricas (KPIs) */
    [data-testid="stMetricDelta"] {{
        color: #008000 !important; /* Mantém o verde para delta positivo (bom) */
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# --- INCLUSÃO DO LOGO E TÍTULO EM COLUNAS ---
col_logo, col_title = st.columns([1, 6]) # 1 unidade para o logo, 6 para o título e texto

with col_logo:
    # O Streamlit ajustará a imagem para a largura de 125px (tamanho original)
    st.image(LOGO_URL, width=125) 
    # Nota: Se este link exigir autenticação (e.g., login no Google), a imagem pode não carregar.

with col_title:
    st.title("📊 Painel de Análise Fiscal e Operacional - Largo de Osasco")

# Texto descritivo que fica abaixo do título e logo
st.write("Dados extraídos de um relatório fiscal. Use o filtro abaixo para analisar o desempenho individual ou geral.")

# Os dados (resto do seu código original)
data = {
    'Linha': [329, 329, 329, 329, 329, 330, 329, 330, 329, 329, 329, 329, 329],
    'Carro': [329, 330, 329, 329, 330, 329, 330, 329, 329, 329, 329, 329, 330],
    'Partida': ['4:05', '5:15', '6:25', '7:50', '8:55', '10:25', '12:00', '13:30', '14:40', '15:50', '17:05', '18:20', '19:35'],
    'Entrada': ['4:05', '5:15', '6:15', '7:30', '8:55', '9:10', '10:45', '12:15', '13:25', '14:35', '15:45', '17:00', '18:15'],
    'Saida': ['4:49', '5:56', '7:22', '8:15', '9:04', '10:04', '11:33', '13:06', '14:10', '15:22', '16:32', '17:52', '19:01'],
    'Tempo': [44, 46, 67, 45, 54, 48, 51, 45, 47, 47, 52, 46, 52], # Tempo (minutos)
    'Catraca': ['4:05', '5:15', '6:25', '7:50', '8:55', '10:25', '12:00', '13:30', '14:40', '15:50', '17:05', '18:20', '19:35'],
    'Retorno': ['7:50', '8:55', '10:25', '12:00', '13:30', '14:40', '15:50', '17:05', '18:20', '19:35', '20:50', '22:25', '23:40'],
    'Motorista': ['Odenilton', 'Odenilton', 'Jessy', 'Jessy', 'Odenilton', 'Odenilton', 'Odenilton', 'Odenilton', 'L Daniel', 'Dantas', 'S Daniel', 'Dantas', 'S Daniel'],
    'Cobrador': ['Odenilton', 'Odenilton', 'Jessy', 'Jessy', 'Odenilton', 'Odenilton', 'Odenilton', 'Odenilton', 'L Daniel', 'Dantas', 'S Daniel', 'Dantas', 'S Daniel'],
    'Pass.': [24, 22, 44, 16, 17, 13, 15, 8, 15, 17, 17, 17, 19],
    'Observações': [None, None, None, None, None, None, None, None, 'REND', None, None, None, None]
}

df = pd.DataFrame(data)

# --- Processamento de Dados Aprimorado ---
df['REND'] = df['Observações'].astype(str).str.contains('REND', na=False)

def calculate_duration(row):
    try:
        catraca = pd.to_datetime(row['Catraca'], format='%H:%M')
        retorno = pd.to_datetime(row['Retorno'], format='%H:%M')
        
        duration = (retorno - catraca).total_seconds() / 60
        
        # Correção para Duração da Noite/Madrugada (se Retorno for mais cedo que Catraca, adiciona 24h)
        if duration < 0:
            duration += 24 * 60
        
        return duration
    except ValueError:
        return np.nan # Retorna NaN para valores de tempo inválidos

df['Duração (minutos)'] = df.apply(calculate_duration, axis=1)
df.dropna(subset=['Duração (minutos)'], inplace=True) 
# Garante que 'Duração (horas)' seja criada APENAS depois que a limpeza foi feita.
df['Duração (horas)'] = df['Duração (minutos)'] / 60 

# Se o DataFrame estiver vazio após a limpeza, exibe uma mensagem
if df.empty:
    st.error("ERRO: O DataFrame principal ficou vazio após a limpeza de dados de tempo. Verifique a coluna 'Catraca' e 'Retorno'.")
    st.stop() # Interrompe a execução para evitar erros posteriores

# --- Filtro Interativo ---
all_drivers = ['Todos os Motoristas'] + sorted(df['Motorista'].dropna().unique())
col_select, _ = st.columns([1, 3])
with col_select:
    # O texto do label usa LEGIBLE_TEXT_COLOR pois está DENTRO do container branco
    selected_driver = st.selectbox("Selecione o Motorista para Análise:", all_drivers)

filtered_df = df if selected_driver == 'Todos os Motoristas' else df[df['Motorista'] == selected_driver]

# --- Função para gerar o gráfico de Medidor (Gauge) (Melhorado) ---
def create_gauge(value, reference, title, unit, color_val, color_ref):
    # Garante que o máximo seja sempre maior que o valor e a referência para escala
    max_val = max(value * 1.3, reference * 1.3, 100)
    max_val = max(max_val, value + 10) # Garante espaço visual
    
    # Define a cor do range para o alvo/referência (Branco no tema)
    target_range_color = TEXT_COLOR 
    
    fig = go.Figure(go.Indicator(
        mode = "number+gauge",
        value = value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': title, 'font': {'size': 16, 'color': LEGIBLE_TEXT_COLOR}}, # Usa cor escura para texto no gráfico
        number={'suffix': unit, 'font': {'size': 36, 'color': color_val}},
        gauge = {
            'shape': "angular",
            'axis': {'range': [None, max_val], 'tickwidth': 1, 'tickcolor': "darkgray"},
            'bar': {'color': color_val},
            'steps' : [
                {'range': [0, reference * 0.9], 'color': 'rgba(200, 200, 200, 0.5)'},
                {'range': [reference * 0.9, reference * 1.1], 'color': target_range_color}, 
                {'range': [reference * 1.1, max_val], 'color': 'rgba(200, 200, 200, 0.5)'},
            ],
            'threshold': {
                'line': {'color': color_ref, 'width': 4}, 
                'thickness': 0.75, 
                'value': reference
            }
        }))
    
    # Ajusta o layout para caber no espaço do KPI
    fig.update_layout(height=180, margin=dict(t=50, b=0, l=0, r=0), 
                      plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    return fig

# --- KPIs e Métricas de Desempenho (MAIS DINÂMICO) ---
st.subheader(f"Métricas Chave de Desempenho - {'Total Geral' if selected_driver == 'Todos os Motoristas' else selected_driver}")

# Calculando métricas
if not filtered_df.empty:
    avg_pass_per_trip = filtered_df['Pass.'].mean()
    total_pass = filtered_df['Pass.'].sum()
    avg_duration_min = filtered_df['Duração (minutos)'].mean()
    total_trips = len(filtered_df)
else:
    avg_pass_per_trip, total_pass, avg_duration_min, total_trips = 0, 0, 0, 0

# Baselines (Média do dataset COMPLETO para comparação e cálculo de delta)
baseline_avg_pass = df['Pass.'].mean()
baseline_avg_duration = df['Duração (minutos)'].mean()

kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

# KPI 1: Total Viagens (st.metric)
with kpi_col1:
    st.metric(
        label="Total de Viagens",
        value=total_trips,
        delta=f"{total_trips / len(df) * 100:.1f}% do total" if selected_driver != 'Todos os Motoristas' and len(df) > 0 else None,
        delta_color="off" # Desliga a cor padrão para evitar confusão de "melhora"
    )
    # Adicionar um micro gráfico de barra para volume (VIBRANTE)
    if total_trips > 0:
        data_kpi1 = pd.DataFrame({'Viagens': [total_trips, len(df)]}, index=['Filtrado', 'Total'])
        fig_kpi1 = px.bar(data_kpi1.T, orientation='h', 
                          color_discrete_sequence=[PRIMARY_COLOR, '#D3D3D3'])
        fig_kpi1.update_layout(height=30, margin=dict(t=0, b=0, l=0, r=0), 
                               xaxis={'visible': False}, yaxis={'visible': False}, 
                               showlegend=False, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_kpi1, use_container_width=True)


# KPI 2: Total Passageiros (st.metric)
with kpi_col2:
    st.metric(
        label="Total de Passageiros",
        value=int(total_pass),
        delta=f"{total_pass / df['Pass.'].sum() * 100:.1f}% do total" if selected_driver != 'Todos os Motoristas' and df['Pass.'].sum() > 0 else None,
        delta_color="off"
    )
    # NOVO: Barra de progresso para visualização da proporção de passageiros
    if selected_driver != 'Todos os Motoristas' and df['Pass.'].sum() > 0:
        total_pass_all = df['Pass.'].sum()
        percent_of_total = total_pass / total_pass_all
        # Garante que a barra de progresso funcione corretamente (0 a 1)
        st.progress(percent_of_total)

# KPI 3: Média de Passageiros/Viagem (Medidor)
with kpi_col3:
    delta_pass = avg_pass_per_trip - baseline_avg_pass
    st.metric(
        label="Média de Passageiros/Viagem",
        value=f"{avg_pass_per_trip:.2f}",
        delta=f"{delta_pass:.2f} (vs Média Geral)",
        delta_color="normal" if delta_pass > 0 else "inverse" # Verde para melhor, Vermelho para pior
    )
    
    color_pass = '#00CED1' # Deep Sky Blue (Cor neutra para o valor)
    fig_kpi3 = create_gauge(
        value=avg_pass_per_trip, 
        reference=baseline_avg_pass, 
        title="Meta: Média Geral", 
        unit="pass.", 
        color_val=color_pass,
        color_ref=PRIMARY_COLOR # Vermelho Escuro como referência
    )
    st.plotly_chart(fig_kpi3, use_container_width=True)


# KPI 4: Média de Duração (min) (Medidor)
with kpi_col4:
    delta_duration = avg_duration_min - baseline_avg_duration
    st.metric(
        label="Média de Duração (min)",
        value=f"{avg_duration_min:.1f}",
        delta=f"{delta_duration:.1f} (vs Média Geral)",
        delta_color="inverse" if delta_duration > 0 else "normal" # Vermelho para maior duração (pior), Verde para menor (melhor)
    )
    
    color_duration = '#8A2BE2' # Blue Violet (Cor neutra para o valor)
    fig_kpi4 = create_gauge(
        value=avg_duration_min, 
        reference=baseline_avg_duration, 
        title="Meta: Média Geral", 
        unit="min", 
        color_val=color_duration,
        color_ref=PRIMARY_COLOR # Vermelho Escuro como referência
    )
    st.plotly_chart(fig_kpi4, use_container_width=True)

st.markdown("---")

# --- Gráficos Comparativos e de Detalhe ---
st.subheader("Visualizações Detalhadas")

col_left, col_right = st.columns(2)

# --- Gráfico 1: Número de Viagens por Motorista (Pizza/Donut) ---
with col_left:
    st.markdown("##### Distribuição de Viagens por Motorista")
    trip_counts = df.groupby('Motorista').size().reset_index(name='Viagens') # Usa o DF completo para contexto

    if not trip_counts.empty:
        # Destaca o motorista selecionado se houver filtro
        if selected_driver != 'Todos os Motoristas':
            # Usa o Primary Color para o motorista selecionado e cinza para os outros
            colors = [PRIMARY_COLOR if driver == selected_driver else '#B0B0B0' for driver in trip_counts['Motorista']]
        else:
            # Cores vibrantes do Plotly (Dark) - Altamente saturadas e boas para contraste
            colors = px.colors.qualitative.Dark24
            
        fig1 = px.pie(trip_counts, values='Viagens', names='Motorista',
                      title='Distribuição Total de Viagens',
                      color='Motorista',
                      color_discrete_sequence=colors,
                      hole=0.4) # Formato Donut
        
        fig1.update_traces(textposition='inside', textinfo='percent+label', 
                           marker=dict(line=dict(color=LEGIBLE_TEXT_COLOR, width=1.5)))
        # Ajusta layout para fundo branco/transparente
        fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)') 
        st.plotly_chart(fig1, use_container_width=True)
    else:
        st.info("Nenhuma viagem encontrada.")

# --- Gráfico 2: Duração Média de Viagens (Torres) ---
with col_right:
    st.markdown("##### Média de Duração de Viagens (em minutos)")
    avg_duration = df.groupby('Motorista')['Duração (minutos)'].mean().reset_index() # Usa o DF completo

    if not avg_duration.empty:
        # Usa cores sequenciais para o valor e destaca a média geral
        fig2 = px.bar(avg_duration, x='Motorista', y='Duração (minutos)',
                      title='Média de Duração Comparativa (Referência: Linha Escura)',
                      color='Duração (minutos)', 
                      # NOVO: Gradiente sequencial mais intenso (Hot) que combina com vermelho
                      color_continuous_scale=px.colors.sequential.Hot) 
        
        # Adiciona a linha de referência da média geral (PRIMARY_COLOR)
        fig2.add_shape(type="line", x0=-0.5, y0=baseline_avg_duration, x1=len(avg_duration)-0.5, y1=baseline_avg_duration,
                       line=dict(color=PRIMARY_COLOR, width=3, dash="dot"),
                       name="Média Geral")
        
        fig2.update_layout(xaxis_title='Motorista', yaxis_title='Média de Duração (min)',
                           plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                           showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Nenhuma média de duração encontrada.")

# --- Tabela de Dados Originais Colorida  ---
st.markdown("---") 
st.header("📋 Tabela de Dados Filtrados")
st.write(f"Exibindo {len(filtered_df)} de {len(df)} registros.")

# Colunas numéricas e de exibição
# Removendo 'Duração (horas)' do styling, mantendo apenas 'Duração (minutos)'
numeric_cols = ['Tempo', 'Duração (minutos)', 'Pass.'] 
display_cols = ['Linha', 'Carro', 'Partida', 'Saida', 'Tempo', 'Duração (minutos)', 'Duração (horas)', 'Pass.', 'Motorista', 'Observações']


# --- CÁLCULO SEGURO DE VMIN/VMAX E APLICAÇÃO DE ESTILO ---
# 1. Definir o range global de cores com segurança
valid_numeric_cols = [col for col in numeric_cols if col in df.columns]

if not df.empty and valid_numeric_cols:
    min_val = df[valid_numeric_cols].min().min()
    max_val = df[valid_numeric_cols].max().max()
else:
    min_val = 0
    max_val = 1

if not filtered_df.empty:
    # 2. Aplicar o background gradient apenas nas colunas numéricas que existem no DataFrame filtrado
    cols_to_style = [col for col in numeric_cols if col in filtered_df.columns]
    
    # ATUALIZADO: Checagem de segurança para garantir que apenas colunas existentes sejam selecionadas para exibição
    valid_display_cols = [col for col in display_cols if col in filtered_df.columns]
    
    # Usando o mapa 'Reds' para combinar com o tema
    styled_df = filtered_df[valid_display_cols].style.background_gradient(
        subset=cols_to_style, 
        cmap='Reds', 
        vmin=min_val, 
        vmax=max_val
    )
    st.dataframe(styled_df, use_container_width=True, height=400)
else:
    st.info("O filtro não retornou dados para exibição na tabela.")

# --- Aba de Dashboards Adicionais (Mantendo as cores vibrantes) ---
st.markdown("---")
st.header("➕ Outras Análises - Relatórios Diversos")

tab_frota, tab_cumprimento, tab_passageiros_fluxo = st.tabs(["Resumo da Frota", "Fator de Cumprimento", "Fluxo de Passageiros (Linha 378TRO)"])

# Configuração de Layout para Plotly Adicional
def update_plotly_layout(fig):
    # Garante que o texto dentro do gráfico seja escuro, mesmo com fundo branco/transparente
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                      font=dict(color=LEGIBLE_TEXT_COLOR))
    return fig

with tab_frota:
    st.subheader('Resumo da Frota - Domingos e Feriados')
    data_domingos = {
        'Unidade': ['Intermunicipal G1', 'Municipal Osasco G4', 'Seletivo G4', 'Total Osasco G1+G4', 'Intermunicipal G5', 'Total Santana G5'],
        'Frota Média': [42.0, 45.0, 2.0, 89.0, 23.5, 44.5],
        'Total Viagens': [598, 715, 20, 1333, 259, 528]
    }
    df_domingos = pd.DataFrame(data_domingos)
    
    st.markdown("##### Frota Média ")
    fig_frota_media = px.bar(df_domingos, x='Unidade', y='Frota Média',
                             title='Frota Média por Unidade (Domingos e Feriados)',
                             color='Frota Média',
                             # SEQUENCIAL VIBRANTE: Plasma
                             color_continuous_scale=px.colors.sequential.Plasma)
    st.plotly_chart(update_plotly_layout(fig_frota_media), use_container_width=True)
    
    st.markdown("##### Total de Viagens ")
    fig_total_viagens_frota = px.bar(df_domingos, x='Unidade', y='Total Viagens',
                                     title='Total de Viagens por Unidade (Domingos e Feriados)',
                                     color='Total Viagens',
                                     # SEQUENCIAL VIBRANTE: Viridis
                                     color_continuous_scale=px.colors.sequential.Viridis)
    st.plotly_chart(update_plotly_layout(fig_total_viagens_frota), use_container_width=True)

with tab_cumprimento:
    st.subheader('Fator de Cumprimento de Viagens - Janeiro a Agosto/2025')
    data_cumprimento = {
        'Dia': [1, 2, 3, 4, 5],
        'NÚCLEO 1': [99.66, 100.00, 99.50, 99.56, 99.89],
        'NÚCLEO 4': [99.41, 99.59, 99.60, 99.78, 99.83],
        'NÚCLEO 5': [94.48, 98.30, 99.12, 99.59, 99.73],
        'SOMA DOS NÚCLEOS': [98.24, 99.35, 99.42, 99.65, 99.82]
    }
    df_cumprimento = pd.DataFrame(data_cumprimento).set_index('Dia')
    
    # CORES VIBRANTES: Dark24
    fig_cumprimento = px.line(df_cumprimento, x=df_cumprimento.index, y=['NÚCLEO 1', 'NÚCLEO 4', 'NÚCLEO 5', 'SOMA DOS NÚCLEOS'],
                              title='Fator de Cumprimento de Viagens por Dia (Alta Contraste)',
                              color_discrete_sequence=px.colors.qualitative.Dark24)
    fig_cumprimento.update_traces(mode='lines+markers', marker={'size': 10})
    st.plotly_chart(update_plotly_layout(fig_cumprimento), use_container_width=True)
    
    st.markdown("##### Tabela de Dados")
    # Trocando a cor de fundo do gradiente para um mais vibrante (PuBu)
    st.dataframe(df_cumprimento.style.background_gradient(cmap='PuBu'), use_container_width=True)

with tab_passageiros_fluxo:
    st.subheader('Fluxo de Passageiros por Hora - Linha 378TRO ')
    data_passageiros = {
        'Hora': ['04:40', '05:00', '05:30', '05:45', '06:00'],
        'Passageiros': [34, 30, 31, 45, 26]
    }
    df_passageiros_fluxo = pd.DataFrame(data_passageiros)
    df_passageiros_fluxo['Hora_dt'] = pd.to_datetime(df_passageiros_fluxo['Hora'], format='%H:%M').dt.time
    df_passageiros_fluxo = df_passageiros_fluxo.sort_values(by='Hora_dt').reset_index(drop=True)

    window_size = 2
    df_passageiros_fluxo['Média Móvel'] = df_passageiros_fluxo['Passageiros'].rolling(window=window_size, min_periods=1).mean()

    # Combinando gráficos de barra (Passageiros Reais) e linha (Média Móvel)
    fig_bar = px.bar(df_passageiros_fluxo, x='Hora', y='Passageiros',
                      color='Passageiros',
                      # Cores de barra em gradiente de vermelho (Hot)
                      color_continuous_scale=px.colors.sequential.Hot) 
    
    fig_line = go.Scatter(x=df_passageiros_fluxo['Hora'], y=df_passageiros_fluxo['Média Móvel'],
                          mode='lines+markers',
                          name='Média Móvel',
                          line=dict(color=PRIMARY_COLOR, width=4), # Linha Vermelho Escuro (PRIMARY_COLOR)
                          marker=dict(size=10, color=PRIMARY_COLOR))
    
    fig_final = go.Figure(data=fig_bar.data + (fig_line,))
    
    fig_final.update_layout(
        bargap=0.2,
        title_text='Fluxo de Passageiros por Hora na Linha 378TRO',
        yaxis_title='Número de Passageiros',
        legend_title_text='Legenda',
        plot_bgcolor='rgba(0,0,0,0)', 
        paper_bgcolor='rgba(0,0,0,0)' 
    )

    st.plotly_chart(update_plotly_layout(fig_final), use_container_width=True)
    st.info(f"A Média Móvel (Vermelho Escuro) utiliza uma janela de {window_size} horas para suavizar o fluxo e mostrar a tendência.")
    
    st.markdown("##### Tabela de Dados")
    st.dataframe(df_passageiros_fluxo[['Hora', 'Passageiros', 'Média Móvel']].style.background_gradient(cmap='Reds'), use_container_width=True)
