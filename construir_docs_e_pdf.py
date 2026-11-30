import os
import base64
import subprocess

def to_base64(filepath):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return ""
    ext = os.path.splitext(filepath)[1].lower()
    mime = "image/png" if ext == ".png" else "image/jpeg"
    with open(filepath, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime};base64,{b64}"

base_dir = os.path.abspath(os.path.dirname(__file__))

logo_b64 = to_base64(os.path.join(base_dir, "docs", "logo_ifba_eunapolis.jpg"))
img01_b64 = to_base64(os.path.join(base_dir, "docs", "screenshots", "01_catalogo_cartas_fut.png"))
img02_b64 = to_base64(os.path.join(base_dir, "docs", "screenshots", "02_campo_tatico_1221.png"))
img03_b64 = to_base64(os.path.join(base_dir, "docs", "screenshots", "03_campo_vagas_vazias_5jogadores.png"))
img04_b64 = to_base64(os.path.join(base_dir, "docs", "screenshots", "04_campo_modo_rodizio_goleiro.png"))
img05_b64 = to_base64(os.path.join(base_dir, "docs", "screenshots", "05_setup_presenca_sorteio.png"))
img06_b64 = to_base64(os.path.join(base_dir, "docs", "screenshots", "06_cronograma_partidas_rodizio.png"))

html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Especificação de Projeto de Software — Chico B.E.T — IFBA Campus Eunápolis</title>
  <style>
    @page {{
      size: A4;
      margin: 25mm 20mm 20mm 25mm;
      @bottom-right {{
        content: counter(page);
        font-family: Arial, sans-serif;
        font-size: 9pt;
        color: #333;
      }}
    }}
    
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      font-family: Arial, 'Helvetica Neue', Helvetica, sans-serif;
      font-size: 10.5pt;
      line-height: 1.5;
      color: #000000;
      background: #ffffff;
    }}

    .page {{
      page-break-after: always;
      position: relative;
      min-height: 94vh;
    }}

    /* CAPA OFICIAL NO MODELO INSTITUCIONAL DO IFBA */
    .capa-container {{
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 94vh;
      text-align: center;
      padding: 10px 0;
    }}

    .capa-header {{
      display: flex;
      flex-direction: column;
      align-items: center;
    }}

    .capa-logo {{
      width: 110px;
      height: auto;
      margin-bottom: 14px;
    }}

    .capa-inst-text {{
      font-size: 10pt;
      font-weight: bold;
      line-height: 1.35;
      text-transform: uppercase;
      color: #000000;
    }}

    .capa-titulo-box {{
      margin: 40px 0;
    }}

    .capa-titulo {{
      font-size: 14pt;
      font-weight: bold;
      text-transform: uppercase;
      line-height: 1.4;
      margin-bottom: 8px;
    }}

    .capa-subtitulo {{
      font-size: 11.5pt;
      font-weight: bold;
      text-transform: uppercase;
      color: #222;
    }}

    .capa-autores-box {{
      margin: 25px 0;
      font-size: 10.5pt;
      font-weight: bold;
      line-height: 1.6;
      text-transform: uppercase;
    }}

    .capa-rodape {{
      font-size: 10pt;
      font-weight: bold;
      text-transform: uppercase;
      line-height: 1.3;
    }}

    /* FOLHA DE ROSTO */
    .rosto-container {{
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 94vh;
      padding: 10px 0;
    }}

    .rosto-header {{
      text-align: center;
      font-size: 10.5pt;
      font-weight: bold;
      text-transform: uppercase;
      line-height: 1.4;
    }}

    .rosto-titulo-box {{
      text-align: center;
      margin-top: 50px;
    }}

    .rosto-natureza-box {{
      margin-top: 60px;
      margin-left: 45%;
      font-size: 9.5pt;
      line-height: 1.4;
      text-align: justify;
    }}

    .rosto-ident-equipe {{
      margin-top: 40px;
      font-size: 9.5pt;
      line-height: 1.5;
    }}

    .rosto-rodape {{
      text-align: center;
      font-size: 10pt;
      font-weight: bold;
      text-transform: uppercase;
      line-height: 1.3;
    }}

    /* DADOS DE IDENTIFICAÇÃO */
    .dados-identificacao {{
      margin-top: 15px;
      font-size: 10pt;
      line-height: 1.6;
    }}

    .dados-identificacao h3 {{
      font-size: 11pt;
      font-weight: bold;
      text-transform: uppercase;
      margin-top: 14px;
      margin-bottom: 4px;
    }}

    /* SUMÁRIO FUNCIONAL COM LINKS CLICÁVEIS */
    .sumario-container {{
      margin-top: 25px;
    }}

    .toc-item {{
      display: flex;
      align-items: baseline;
      margin-bottom: 7px;
      font-size: 10pt;
    }}

    .toc-item.level-1 {{
      font-weight: bold;
      text-transform: uppercase;
      margin-top: 8px;
    }}

    .toc-item.level-2 {{
      padding-left: 18px;
      font-weight: normal;
    }}

    .toc-item a {{
      color: #000000;
      text-decoration: none;
      transition: color 0.15s;
    }}

    .toc-item a:hover {{
      color: #0056b3;
      text-decoration: underline;
    }}

    .toc-dots {{
      flex: 1;
      border-bottom: 1px dotted #555;
      margin: 0 6px;
      height: 1px;
    }}

    .toc-page {{
      font-weight: bold;
      min-width: 20px;
      text-align: right;
    }}

    /* CORPO DO TEXTO */
    h1, h2, h3, h4 {{
      color: #000000;
      page-break-after: avoid;
    }}

    h2.section-title {{
      font-size: 12pt;
      font-weight: bold;
      text-transform: uppercase;
      margin-top: 24px;
      margin-bottom: 12px;
      border-bottom: 1px solid #000;
      padding-bottom: 3px;
    }}

    h3.subsection-title {{
      font-size: 11pt;
      font-weight: bold;
      margin-top: 16px;
      margin-bottom: 8px;
    }}

    h4.subsubsection-title {{
      font-size: 10pt;
      font-weight: bold;
      margin-top: 12px;
      margin-bottom: 6px;
    }}

    p {{
      text-align: justify;
      text-indent: 1.25cm;
      margin-bottom: 8px;
    }}

    p.sem-recuo {{
      text-indent: 0;
    }}

    ul, ol {{
      margin-left: 1.5cm;
      margin-bottom: 10px;
      text-align: justify;
    }}

    li {{
      margin-bottom: 3px;
    }}

    /* TABELAS ABNT */
    .tabela-container {{
      margin: 14px 0;
      page-break-inside: avoid;
    }}

    .tabela-titulo {{
      font-size: 9.5pt;
      font-weight: bold;
      margin-bottom: 4px;
      text-align: left;
    }}

    table {{
      width: 100%;
      border-collapse: collapse;
      margin-bottom: 4px;
      font-size: 8.5pt;
    }}

    th, td {{
      border: 1px solid #333;
      padding: 5px 8px;
      text-align: left;
    }}

    th {{
      background-color: #f2f2f2;
      font-weight: bold;
      color: #000;
    }}

    tr:nth-child(even) td {{
      background-color: #fafafa;
    }}

    .fonte-legenda {{
      font-size: 8.5pt;
      color: #333;
      text-align: left;
      margin-top: 2px;
      font-style: italic;
    }}

    /* FIGURAS PADRÃO IFBA DO EXEMPLO */
    .figura-container {{
      margin: 16px auto;
      text-align: center;
      page-break-inside: avoid;
      max-width: 95%;
    }}

    .figura-card {{
      border: 1px solid #999;
      padding: 4px;
      background: #fff;
      display: inline-block;
      border-radius: 4px;
    }}

    .figura-card img {{
      max-width: 100%;
      max-height: 380px;
      height: auto;
      display: block;
      margin: 0 auto;
    }}

    .figura-titulo {{
      font-size: 9pt;
      font-weight: bold;
      margin-top: 6px;
      color: #000;
    }}

    .figura-fonte {{
      font-size: 8.5pt;
      color: #444;
      font-style: italic;
      margin-top: 2px;
    }}

    /* CAIXAS DE NOTAS */
    .nota-box {{
      border-left: 3px solid #0066cc;
      background: #f4f8fc;
      padding: 8px 12px;
      margin: 10px 0;
      font-size: 9pt;
      text-indent: 0;
    }}

    pre, code {{
      font-family: 'Consolas', 'Courier New', monospace;
      font-size: 8.5pt;
    }}

    pre {{
      background: #1e1e1e;
      color: #dcdcdc;
      padding: 8px 12px;
      border-radius: 4px;
      overflow-x: auto;
      margin: 8px 0;
      page-break-inside: avoid;
      text-indent: 0;
    }}

    code {{
      background: #eee;
      color: #111;
      padding: 1px 4px;
      border-radius: 2px;
    }}

    pre code {{
      background: transparent;
      color: inherit;
      padding: 0;
    }}
  </style>
</head>
<body>

  <!-- ================= CAPA OFICIAL IFBA ================= -->
  <div class="page capa-container">
    <div class="capa-header">
      <img src="{logo_b64}" alt="Instituto Federal da Bahia - Campus Eunápolis" class="capa-logo">
      <div class="capa-inst-text">
        MINISTÉRIO DA EDUCAÇÃO<br>
        SECRETARIA DE EDUCAÇÃO PROFISSIONAL E TECNOLÓGICA<br>
        INSTITUTO FEDERAL DE EDUCAÇÃO, CIÊNCIA E TECNOLOGIA DA BAHIA<br>
        CAMPUS EUNÁPOLIS<br>
        COORDENAÇÃO DO CURSO DE ANÁLISE E DESENVOLVIMENTO DE SISTEMAS<br>
        CURSO SUPERIOR DE TECNOLOGIA EM ANÁLISE E DESENVOLVIMENTO DE SISTEMAS
      </div>
    </div>

    <div class="capa-titulo-box">
      <div class="capa-titulo">ESPECIFICAÇÃO DE PROJETO DE SOFTWARE</div>
      <div class="capa-subtitulo">SISTEMA CHICO B.E.T: BALANCEAMENTO ESTRATÉGICO DE TIMES</div>
    </div>

    <div class="capa-autores-box">
      PAULO CÉSAR BARRETO AMARAL<br>
      VICTOR HUGO SANTANA SOUSA<br>
      KAUAN BENTO CERQUEIRA<br>
      FRANCISCO SIMÃO ESCRITA ANTÓNIO<br>
      YAN CRISTIANO OLIVEIRA LACERDA
    </div>

    <div class="capa-rodape">
      EUNÁPOLIS, BA<br>
      2026
    </div>
  </div>

  <!-- ================= FOLHA DE ROSTO ================= -->
  <div class="page rosto-container">
    <div class="rosto-header">
      CURSO SUPERIOR DE TECNOLOGIA EM ANÁLISE E DESENVOLVIMENTO DE SISTEMAS<br>
      DISCIPLINA: PROGRAMAÇÃO WEB (4º SEMESTRE)
    </div>

    <div class="rosto-titulo-box">
      <div class="capa-titulo">ESPECIFICAÇÃO DE REQUISITOS E PROJETO DE SOFTWARE (CHICO B.E.T)</div>
      <div class="capa-subtitulo">Plataforma Web Full-Stack para Balanceamento Tático 1-2-2-1 e Rodízio Esportivo</div>
    </div>

    <div class="rosto-natureza-box">
      Documento de Especificação de Projeto de Software, apresentado à disciplina de <strong>Programação Web</strong> do Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas do Instituto Federal da Bahia – Campus Eunápolis, como requisito avaliativo oficial para a conclusão da Etapa 3 do projeto integrador, sob a orientação da professora <strong>Ana Cristina Oliveira Linhares</strong>.
    </div>

    <div class="rosto-ident-equipe">
      <strong>Equipe de Discentes Autores:</strong><br>
      • Paulo César Barreto Amaral (Matrícula: 202411240025)<br>
      • Victor Hugo Santana Sousa (Matrícula: 202511240019)<br>
      • Kauan Bento Cerqueira (Matrícula: 202511240004)<br>
      • Francisco Simão Escrita António (Matrícula: 202511240033)<br>
      • Yan Cristiano Oliveira Lacerda (Matrícula: 202511240020)<br><br>
      <strong>Docente Orientadora:</strong><br>
      • Profª Ana Cristina Oliveira Linhares
    </div>

    <div class="rosto-rodape">
      EUNÁPOLIS, BA<br>
      2026
    </div>
  </div>

  <!-- ================= DADOS DE IDENTIFICAÇÃO ================= -->
  <div class="page" id="sec-identificacao" style="padding-top: 10px;">
    <h2 class="section-title">DADOS DE IDENTIFICAÇÃO</h2>
    
    <div class="dados-identificacao">
      <h3>1. Identificação da Instituição e Disciplina</h3>
      <p class="sem-recuo"><strong>1.1. Instituição:</strong> Instituto Federal de Educação, Ciência e Tecnologia da Bahia (IFBA) — Campus Eunápolis</p>
      <p class="sem-recuo"><strong>1.2. Endereço:</strong> Av. David Jonas Fadini, s/n - Rosa Neto, Eunápolis - BA, CEP 45823-431</p>
      <p class="sem-recuo"><strong>1.3. Curso:</strong> Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS)</p>
      <p class="sem-recuo"><strong>1.4. Disciplina:</strong> Programação Web (4º Semestre Letivo)</p>
      <p class="sem-recuo"><strong>1.5. Docente Responsável:</strong> Profª Ana Cristina Oliveira Linhares</p>

      <h3>2. Identificação do Projeto de Software</h3>
      <p class="sem-recuo"><strong>2.1. Nome Oficial:</strong> Chico B.E.T</p>
      <p class="sem-recuo"><strong>2.2. Significado do Acrônimo:</strong> <strong>B</strong>alanceamento <strong>E</strong>stratégico de <strong>T</strong>imes (no jargão esportivo amador: <em>Baba Equilibrado e Tático</em>)</p>
      <p class="sem-recuo"><strong>2.3. Natureza Tecnológica:</strong> Aplicação Web Full-Stack em Três Camadas (SPA + REST PHP 8.2 + MySQL Relacional)</p>
      <p class="sem-recuo"><strong>2.4. Repositório de Código:</strong> Projeto versionado e auditado com Git/GitHub</p>

      <h3>3. Equipe de Desenvolvimento (Discentes Autores)</h3>
      <p class="sem-recuo"><strong>3.1. Paulo César Barreto Amaral:</strong> Arquiteto da Lógica de Negócio e Algoritmos (JavaScript). Responsável pela formulação dos algoritmos de sorteio, fila de espera e regras de goleiros.</p>
      <p class="sem-recuo"><strong>3.2. Victor Hugo Santana Sousa:</strong> Mestre da Estrutura HTML e colaboração fortíssima na Lógica JavaScript junto com o Paulo. Atuação na arquitetura Full-Stack e endpoints REST.</p>
      <p class="sem-recuo"><strong>3.3. Kauan Bento Cerqueira:</strong> Mago da Estilização, Design & UI/UX (CSS Modular), atuando junto com o Francisco para deixar a interface com padrão EA Sports FC / FUTBIN e prancheta 1-2-2-1.</p>
      <p class="sem-recuo"><strong>3.4. Francisco Simão Escrita António:</strong> Responsável pela Estilização (CSS) junto com o Bento, motor de revezamento individual e Documentação Técnica do projeto.</p>
      <p class="sem-recuo"><strong>3.5. Yan Cristiano Oliveira Lacerda:</strong> Trabalhou na Estrutura (HTML) junto com o Victor, controle de DOM, validações e Documentação Técnica.</p>

      <h3>4. Base de Dados de Testes e Simulação de Elenco</h3>
      <p class="sem-recuo"><strong>4.1. Origem da Massa de Dados:</strong> Extraída a partir da lista oficial de estudantes do SUAP (IFBA Eunápolis), compreendendo os colegas matriculados no 4º semestre de ADS para viabilizar simulações de presença e testes de carga do algoritmo.</p>
      <p class="sem-recuo"><strong>4.2. Total de Atletas Cadastrados:</strong> 35 integrantes (34 discentes + Profª Cris Linhares como Cartão Especial de Diretoria Técnica).</p>
    </div>
  </div>

  <!-- ================= SUMÁRIO FUNCIONAL COM LINKS ================= -->
  <div class="page" id="sec-sumario" style="padding-top: 10px;">
    <h2 class="section-title">SUMÁRIO</h2>
    
    <div class="sumario-container">
      <div class="toc-item level-1"><a href="#sec-identificacao">DADOS DE IDENTIFICAÇÃO</a><span class="toc-dots"></span><span class="toc-page">3</span></div>
      <div class="toc-item level-1"><a href="#sec-sumario">SUMÁRIO</a><span class="toc-dots"></span><span class="toc-page">4</span></div>
      <div class="toc-item level-1"><a href="#sec-1">1 INTRODUÇÃO</a><span class="toc-dots"></span><span class="toc-page">5</span></div>
      <div class="toc-item level-2"><a href="#sec-1-1">1.1 Contexto e Justificativa (A Crise do Baba no IFBA)</a><span class="toc-dots"></span><span class="toc-page">5</span></div>
      <div class="toc-item level-2"><a href="#sec-1-2">1.2 Definição Formal do Acrônimo B.E.T</a><span class="toc-dots"></span><span class="toc-page">5</span></div>
      <div class="toc-item level-2"><a href="#sec-1-3">1.3 Objetivos do Projeto (Geral e Específicos)</a><span class="toc-dots"></span><span class="toc-page">6</span></div>
      <div class="toc-item level-2"><a href="#sec-1-4">1.4 Atores do Sistema e Casos de Uso</a><span class="toc-dots"></span><span class="toc-page">6</span></div>

      <div class="toc-item level-1"><a href="#sec-2">2 ARQUITETURA E ENGENHARIA DO SISTEMA</a><span class="toc-dots"></span><span class="toc-page">7</span></div>
      <div class="toc-item level-2"><a href="#sec-2-1">2.1 Padrão Arquitetural em Três Camadas (3-Tier)</a><span class="toc-dots"></span><span class="toc-page">7</span></div>
      <div class="toc-item level-2"><a href="#sec-2-2">2.2 Stack Tecnológico Oficial</a><span class="toc-dots"></span><span class="toc-page">7</span></div>

      <div class="toc-item level-1"><a href="#sec-3">3 REQUISITOS DO SISTEMA</a><span class="toc-dots"></span><span class="toc-page">8</span></div>
      <div class="toc-item level-2"><a href="#sec-3-1">3.1 Requisitos Funcionais (RF01 a RF12)</a><span class="toc-dots"></span><span class="toc-page">8</span></div>
      <div class="toc-item level-2"><a href="#sec-3-2">3.2 Requisitos Não Funcionais (RNF01 a RNF07)</a><span class="toc-dots"></span><span class="toc-page">9</span></div>

      <div class="toc-item level-1"><a href="#sec-4">4 MODELAGEM DO BANCO DE DADOS RELACIONAL (MYSQL)</a><span class="toc-dots"></span><span class="toc-page">10</span></div>
      <div class="toc-item level-2"><a href="#sec-4-1">4.1 Modelo Conceitual e Lógico (MER/DER)</a><span class="toc-dots"></span><span class="toc-page">10</span></div>
      <div class="toc-item level-2"><a href="#sec-4-2">4.2 Dicionário de Dados das 6 Tabelas Relacionais</a><span class="toc-dots"></span><span class="toc-page">10</span></div>
      <div class="toc-item level-2"><a href="#sec-4-3">4.3 Script DDL (Data Definition Language)</a><span class="toc-dots"></span><span class="toc-page">12</span></div>

      <div class="toc-item level-1"><a href="#sec-5">5 LÓGICA DE NEGÓCIO E ALGORITMOS DO SORTEIO</a><span class="toc-dots"></span><span class="toc-page">13</span></div>
      <div class="toc-item level-2"><a href="#sec-5-1">5.1 Algoritmo Snake-Draft com Busca Local 2-Opt Swaps</a><span class="toc-dots"></span><span class="toc-page">13</span></div>
      <div class="toc-item level-2"><a href="#sec-5-2">5.2 Formação Tática Oficial da Quadra (1-2-2-1) e Vagas Abertas</a><span class="toc-dots"></span><span class="toc-page">14</span></div>
      <div class="toc-item level-2"><a href="#sec-5-3">5.3 Tratamento Flexível de Goleiros (Três Modos Operacionais)</a><span class="toc-dots"></span><span class="toc-page">14</span></div>
      <div class="toc-item level-2"><a href="#sec-5-4">5.4 Motor de Revezamento Individual de Atletas (Convidado ⇆ Fixo)</a><span class="toc-dots"></span><span class="toc-page">15</span></div>

      <div class="toc-item level-1"><a href="#sec-6">6 ELENCO E MASSA DE DADOS DE TESTES (SUAP)</a><span class="toc-dots"></span><span class="toc-page">16</span></div>

      <div class="toc-item level-1"><a href="#sec-7">7 INTERFACE GRÁFICA E TELAS REAIS DO SISTEMA</a><span class="toc-dots"></span><span class="toc-page">18</span></div>
      <div class="toc-item level-2"><a href="#sec-7-1">7.1 Catálogo de Cartas FUT com Ordenação e Estrelas de Drible</a><span class="toc-dots"></span><span class="toc-page">18</span></div>
      <div class="toc-item level-2"><a href="#sec-7-2">7.2 Painel de Presença e Configuração do Sorteio</a><span class="toc-dots"></span><span class="toc-page">19</span></div>
      <div class="toc-item level-2"><a href="#sec-7-3">7.3 Prancheta Tática Oficial 1-2-2-1 com Goleiro Dourado</a><span class="toc-dots"></span><span class="toc-page">20</span></div>
      <div class="toc-item level-2"><a href="#sec-7-4">7.4 Comportamento Tático com Elenco Reduzido (Vagas Abertas)</a><span class="toc-dots"></span><span class="toc-page">21</span></div>
      <div class="toc-item level-2"><a href="#sec-7-5">7.5 Modo Sem Goleiro Fixo (Rodízio Interno no Gol)</a><span class="toc-dots"></span><span class="toc-page">22</span></div>
      <div class="toc-item level-2"><a href="#sec-7-6">7.6 Cronograma de Partidas do Rodízio com Detalhamento de Trocas</a><span class="toc-dots"></span><span class="toc-page">23</span></div>

      <div class="toc-item level-1"><a href="#sec-8">8 SEGURANÇA E VALIDAÇÕES DO SISTEMA</a><span class="toc-dots"></span><span class="toc-page">24</span></div>
      <div class="toc-item level-1"><a href="#sec-9">9 CASOS DE TESTES AUTOMATIZADOS (BATERIA 100% OK)</a><span class="toc-dots"></span><span class="toc-page">25</span></div>
      <div class="toc-item level-1"><a href="#sec-10">10 CONSIDERAÇÕES FINAIS</a><span class="toc-dots"></span><span class="toc-page">26</span></div>
      <div class="toc-item level-1"><a href="#sec-11">11 REFERÊNCIAS</a><span class="toc-dots"></span><span class="toc-page">27</span></div>
    </div>
  </div>

  <!-- ================= SEÇÃO 1: INTRODUÇÃO ================= -->
  <div class="page" id="sec-1">
    <h2 class="section-title">1 INTRODUÇÃO</h2>
    
    <p>
      O presente documento de engenharia de software tem por objetivo apresentar a especificação formal, a modelagem de dados relacional e a comprovação técnica de funcionamento da plataforma <strong>Chico B.E.T</strong>. O sistema foi desenvolvido por nós, discentes do 4º semestre de Análise e Desenvolvimento de Sistemas (ADS) do IFBA Campus Eunápolis, como projeto integrador da disciplina de <strong>Programação Web</strong>, ministrada pela professora <strong>Ana Cristina Oliveira Linhares</strong>.
    </p>

    <h3 class="subsection-title" id="sec-1-1">1.1 Contexto e Justificativa (A Crise do Baba no IFBA)</h3>
    <p>
      A prática de futebol amador na quadra poliesportiva do IFBA — tradicionalmente denominada "baba" na Bahia ou "pelada" no restante do Brasil — enfrentava semanalmente dificuldades organizacionais crônicas. O processo manual de escolha dos times demandava até 25 minutos de discussões acaloradas, resultando na formação de "panelinhas" em que os atletas mais habilidosos ficavam concentrados em um mesmo time. Consequentemente, as partidas tornavam-se desiguais, gerando frustração nos demais colegas.
    </p>
    <p>
      Outro ponto crítico envolvia a posição de goleiro: raros eram os discentes dispostos a atuar debaixo das traves durante toda a noite. A ausência de um mecanismo de rodízio justo gerava atritos frequentes. Por fim, os atletas no banco de reservas não contavam com critérios transparentes de substituição, gerando disputas entre mensalistas fixos e convidados externos.
    </p>

    <h3 class="subsection-title" id="sec-1-2">1.2 Definição Formal do Acrônimo B.E.T</h3>
    <p>
      O sistema denomina-se formalmente <strong>Chico B.E.T</strong>, no qual o acrônimo <strong>B.E.T</strong> significa <strong>Balanceamento Estratégico de Times</strong>. No ambiente descontraído da quadra, o termo é carinhosamente traduzido pelos estudantes como <em>Baba Equilibrado e Tático</em>. A plataforma une princípios científicos de otimização combinatória à estética esportiva gamificada do <em>EA Sports FC / FUTBIN</em>.
    </p>

    <h3 class="subsection-title" id="sec-1-3">1.3 Objetivos do Projeto</h3>
    <p>
      <strong>Objetivo Geral:</strong> Projetar, codificar, testar e implantar uma aplicação web full-stack para automação de sorteios de futebol amador, nivelamento de equipes por Overall (OVR), gestão de cartas virtuais com estatísticas dos discentes e controle de rodízio de partidas na quadra poliesportiva do IFBA Eunápolis.
    </p>
    <p class="sem-recuo"><strong>Objetivos Específicos:</strong></p>
    <ul>
      <li>Implementar arquitetura desacoplada em três camadas (SPA, PHP 8.2 e MySQL);</li>
      <li>Garantir separação estrita entre Requisitos Funcionais (RF) e Não Funcionais (RNF);</li>
      <li>Modelar banco relacional normalizado (3FN) com integridade referencial via PDO;</li>
      <li>Desenvolver algoritmo 2-Opt Swaps para limitar a disparidade de OVR a menos de 0.5 ponto;</li>
      <li>Implementar a prancheta tática 1-2-2-1 com suporte a vagas abertas tracejadas em desfalques.</li>
    </ul>

    <h3 class="subsection-title" id="sec-1-4">1.4 Atores do Sistema e Casos de Uso</h3>
    <p>
      O sistema atende a dois perfis principais de usuários:
    </p>
    <ul>
      <li><strong>Organizador do Baba (Administrador):</strong> Autentica-se com credenciais validadas via Bcrypt, gerencia o cadastro dos atletas, define quem está presente na quadra, seleciona o modo de goleiro, aciona o sorteio inteligente e salva o histórico da sessão no banco de dados.</li>
      <li><strong>Discente / Atleta da Comunidade Acadêmica:</strong> Consulta o catálogo gamificado de Cartas FUT, verifica seus atributos de drible (fintas), pé preferido e acompanha a sua escalação na prancheta tática e no cronograma de substituições.</li>
    </ul>
  </div>

  <!-- ================= SEÇÃO 2: ARQUITETURA ================= -->
  <div class="page" id="sec-2">
    <h2 class="section-title">2 ARQUITETURA E ENGENHARIA DO SISTEMA</h2>

    <h3 class="subsection-title" id="sec-2-1">2.1 Padrão Arquitetural em Três Camadas (3-Tier)</h3>
    <p>
      A aplicação adota a consagrada arquitetura em três camadas (3-Tier), assegurando independência física e lógica entre interface, processamento de regras e persistência:
    </p>

    <div class="nota-box">
      <strong>1. Camada de Apresentação (Frontend SPA):</strong> Construída em HTML5 semântico, CSS3 Modular (6 arquivos: <code>variaveis.css</code>, <code>base.css</code>, <code>componentes.css</code>, <code>cartas-fut.css</code>, <code>sorteio.css</code>, <code>responsivo.css</code>) e JavaScript Vanilla puro (ES6+). Opera como Single Page Application sem recarregamentos lentos.<br><br>
      <strong>2. Camada de Serviços e Domínio (Core Engine &amp; PHP 8.2):</strong> Abriga o motor matemático de sorteio (<code>sorteio.js</code>), os controladores RESTful em JSON (<code>api/auth.php</code>, <code>api/jogadores.php</code>, <code>api/baba.php</code>) e a conexão PDO Singleton com tratamento de segurança.<br><br>
      <strong>3. Camada de Persistência (MySQL Relacional na Porta 3306):</strong> Base de dados <code>chico_bet</code> normalizada na 3ª Forma Normal com 6 tabelas estruturadas, chaves primárias, chaves estrangeiras com <code>CASCADE</code> e tabela de auditoria (<code>logs_seguranca</code>).
    </div>

    <h3 class="subsection-title" id="sec-2-2">2.2 Stack Tecnológico Oficial</h3>
    
    <div class="tabela-container">
      <div class="tabela-titulo">Tabela 01 – Tecnologias Adotadas no Projeto Chico B.E.T</div>
      <table>
        <thead>
          <tr><th>Componente</th><th>Tecnologia Adotada</th><th>Finalidade / Responsabilidade</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>Linguagem Back-end</strong></td><td>PHP 8.2+</td><td>Construção de APIs RESTful, validações de integridade, hash Bcrypt e PDO.</td></tr>
          <tr><td><strong>Banco de Dados</strong></td><td>MySQL 8.0 / MariaDB</td><td>Armazenamento relacional estruturado, integridade referencial e auditoria.</td></tr>
          <tr><td><strong>Motor de Sorteio</strong></td><td>JavaScript ES6+</td><td>Algoritmos Snake-Draft e 2-Opt Swaps combinatório com busca local.</td></tr>
          <tr><td><strong>Frontend</strong></td><td>HTML5 + CSS3 Modular</td><td>Interface SPA, design tokens esportivos, cartas FUT e campo tático dinâmico.</td></tr>
          <tr><td><strong>Baterias de Testes</strong></td><td>PHP CLI + Node.js</td><td>Execução de 42 testes automatizados validando todas as camadas de ponta a ponta.</td></tr>
        </tbody>
      </table>
      <div class="fonte-legenda">Fonte: Próprio Autor.</div>
    </div>
  </div>

  <!-- ================= SEÇÃO 3: REQUISITOS ================= -->
  <div class="page" id="sec-3">
    <h2 class="section-title">3 REQUISITOS DO SISTEMA</h2>
    <p>
      Atendendo à orientação da docente Profª Ana Cristina, segregamos formalmente o que o sistema realiza (Requisitos Funcionais) das restrições e qualidades técnicas da solução (Requisitos Não Funcionais).
    </p>

    <h3 class="subsection-title" id="sec-3-1">3.1 Requisitos Funcionais (RF01 a RF12)</h3>
    <div class="tabela-container">
      <div class="tabela-titulo">Tabela 02 – Especificação dos Requisitos Funcionais</div>
      <table>
        <thead>
          <tr><th>ID</th><th>Requisito Funcional</th><th>Descrição Operacional</th><th>Critério de Aceitação</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>RF01</strong></td><td>Autenticação Segura</td><td>Cadastro e login de organizadores validados por hash Bcrypt com flag HttpOnly.</td><td>Bloqueio de senhas erradas e proteção contra roubo de sessão.</td></tr>
          <tr><td><strong>RF02</strong></td><td>Recuperação Local de Senha</td><td>Geração de código de 6 dígitos com validade de 15 min exibido na tela no ambiente local.</td><td>Permitir reset de senha sem servidor SMTP em ambiente de testes.</td></tr>
          <tr><td><strong>RF03</strong></td><td>CRUD de Atletas</td><td>Cadastrar, editar atributos técnicos e excluir atletas com modal de confirmação.</td><td>Persistência instantânea no MySQL e atualização do DOM.</td></tr>
          <tr><td><strong>RF04</strong></td><td>Cálculo de Overall (OVR)</td><td>Cálculo automático de 1 a 99 a partir dos 6 atributos técnicos ponderados pela posição.</td><td>Atacantes valorizam FIN/RIT/DRI; goleiros valorizam DEF/FIS.</td></tr>
          <tr><td><strong>RF05</strong></td><td>Catálogo de Cartas FUT</td><td>Exibição de cartas gamificadas com tier Ouro/Prata/Bronze, foto real e pé preferido.</td><td>Visual fiel ao padrão EA Sports FC / FUTBIN.</td></tr>
          <tr><td><strong>RF06</strong></td><td>Ordenação por Maior OVR</td><td>Abertura do catálogo ordenado pelo maior OVR, com seletor de filtros dinâmicos.</td><td>Atletas de maior OVR no topo da listagem inicial.</td></tr>
          <tr><td><strong>RF07</strong></td><td>Estrelas de Fintas (DRI)</td><td>Cálculo dinâmico das estrelas (1★ a 5★) no rodapé da carta baseado no atributo DRI.</td><td>DRI &ge; 85 &rarr; 5★; 75 &rarr; 4★; 60 &rarr; 3★; 45 &rarr; 2★; &lt; 45 &rarr; 1★.</td></tr>
          <tr><td><strong>RF08</strong></td><td>Sorteio Combinatório</td><td>Distribuição em serpente seguida por 600 iterações do algoritmo 2-Opt Swaps.</td><td>Diferença de OVR entre equipes &lt; 0.50 ponto.</td></tr>
          <tr><td><strong>RF09</strong></td><td>Formação Oficial 1-2-2-1</td><td>Disposição tática estrita: 1 GOL dourado, 2 ZAG, 2 ALA e 1 ATA.</td><td>Zero posições inexistentes ou invenções táticas na quadra.</td></tr>
          <tr><td><strong>RF10</strong></td><td>Vagas Abertas Tracejadas</td><td>Desenho de círculo tracejado com rótulo 'Vago ALA/ZAG' em times com desfalques.</td><td>Formação 1-2-2-1 permanece visualmente intacta na tela.</td></tr>
          <tr><td><strong>RF11</strong></td><td>Três Modos de Goleiro</td><td>Seleção entre: 1) Com goleiro fixo; 2) Rodízio interno no time; 3) Goleiro de fora.</td><td>Alocação de goleiros de ofício ou ciclo justo entre atletas de linha.</td></tr>
          <tr><td><strong>RF12</strong></td><td>Revezamento Individual</td><td>Escala de jogos com substituições: Convidado ⇆ Convidado e Convidado ⇆ Fixo.</td><td>Garantia de que nenhum reserva passe 2 jogos seguidos no banco.</td></tr>
        </tbody>
      </table>
      <div class="fonte-legenda">Fonte: Próprio Autor.</div>
    </div>

    <h3 class="subsection-title" id="sec-3-2">3.2 Requisitos Não Funcionais (RNF01 a RNF07)</h3>
    <div class="tabela-container">
      <div class="tabela-titulo">Tabela 03 – Especificação dos Requisitos Não Funcionais</div>
      <table>
        <thead>
          <tr><th>ID</th><th>Categoria</th><th>Descrição do Requisito Não Funcional</th><th>Métrica de Aceitação</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>RNF01</strong></td><td>Arquitetura de Software</td><td>Estruturação em três camadas (Apresentação SPA, Serviços PHP e Persistência MySQL).</td><td>Desacoplamento total via endpoints RESTful JSON.</td></tr>
          <tr><td><strong>RNF02</strong></td><td>Desempenho</td><td>Execução das 600 iterações de otimização combinatória 2-Opt em tempo imperceptível.</td><td>Tempo de processamento do sorteio &lt; 100ms.</td></tr>
          <tr><td><strong>RNF03</strong></td><td>Segurança da Informação</td><td>Prepared Statements PDO sem emulação e armazenamento seguro de senhas.</td><td>Impossibilidade de SQL Injection e senhas em hashes Bcrypt.</td></tr>
          <tr><td><strong>RNF04</strong></td><td>Usabilidade</td><td>Interface rica e fluida sem alertas intrusivos (<code>alert</code> e <code>confirm</code> nativos).</td><td>Utilização exclusiva de toasts e modais estilizados.</td></tr>
          <tr><td><strong>RNF05</strong></td><td>Responsividade</td><td>Leiaute flexível adaptado para dispositivos móveis de 360px até monitores Full HD.</td><td>Grid CSS e Flexbox fluidos em qualquer dispositivo.</td></tr>
          <tr><td><strong>RNF06</strong></td><td>Portabilidade</td><td>Clonagem do repositório Git com fotos e setup completo em 1 comando.</td><td>Script <code>php api/setup_db.php</code> cria e popula a base.</td></tr>
          <tr><td><strong>RNF07</strong></td><td>Controle de Emojis</td><td>Eliminação de emojis decorativos informais na interface e documentação.</td><td>Uso restrito da luva (🧤) como identificador de goleiro.</td></tr>
        </tbody>
      </table>
      <div class="fonte-legenda">Fonte: Próprio Autor.</div>
    </div>
  </div>

  <!-- ================= SEÇÃO 4: BANCO DE DADOS ================= -->
  <div class="page" id="sec-4">
    <h2 class="section-title">4 MODELAGEM DO BANCO DE DADOS RELACIONAL (MYSQL)</h2>

    <h3 class="subsection-title" id="sec-4-1">4.1 Modelo Conceitual e Lógico (MER/DER)</h3>
    <p>
      O modelo relacional do Chico B.E.T foi desenvolvido visando total integridade referencial e normalização rigorosa (3FN). A base é composta por 6 tabelas interconectadas: <code>usuarios</code>, <code>jogadores</code>, <code>babas</code>, <code>baba_times</code>, <code>baba_partidas</code> e <code>logs_seguranca</code>.
    </p>

    <h3 class="subsection-title" id="sec-4-2">4.2 Dicionário de Dados das 6 Tabelas Relacionais</h3>

    <div class="tabela-container">
      <div class="tabela-titulo">Tabela 04 – Dicionário de Dados: Tabela `usuarios`</div>
      <table>
        <thead>
          <tr><th>Campo</th><th>Tipo de Dado</th><th>Chave / Restrição</th><th>Descrição</th></tr>
        </thead>
        <tbody>
          <tr><td><code>id</code></td><td>INT AUTO_INCREMENT</td><td>PK / NOT NULL</td><td>Identificador único do usuário organizador.</td></tr>
          <tr><td><code>nome</code></td><td>VARCHAR(100)</td><td>NOT NULL</td><td>Nome completo do discente ou docente.</td></tr>
          <tr><td><code>email</code></td><td>VARCHAR(120)</td><td>UNIQUE / NOT NULL</td><td>E-mail institucional/pessoal para login.</td></tr>
          <tr><td><code>senha</code></td><td>VARCHAR(255)</td><td>NOT NULL</td><td>Hash criptográfico unidirecional Bcrypt.</td></tr>
          <tr><td><code>nivel</code></td><td>ENUM('admin', 'organizador')</td><td>NOT NULL</td><td>Nível de privilégios no sistema.</td></tr>
          <tr><td><code>codigo_recuperacao</code></td><td>VARCHAR(10)</td><td>NULL</td><td>Código numérico de 6 dígitos para redefinição local.</td></tr>
          <tr><td><code>codigo_expira_em</code></td><td>DATETIME</td><td>NULL</td><td>Limite de validade do código de redefinição (15 min).</td></tr>
        </tbody>
      </table>
      <div class="fonte-legenda">Fonte: Próprio Autor.</div>
    </div>

    <div class="tabela-container">
      <div class="tabela-titulo">Tabela 05 – Dicionário de Dados: Tabela `jogadores`</div>
      <table>
        <thead>
          <tr><th>Campo</th><th>Tipo de Dado</th><th>Chave / Restrição</th><th>Descrição</th></tr>
        </thead>
        <tbody>
          <tr><td><code>id</code></td><td>VARCHAR(50)</td><td>PK / NOT NULL</td><td>Identificador textual semântico (ex.: <code>j_victor</code>).</td></tr>
          <tr><td><code>nome</code></td><td>VARCHAR(100)</td><td>NOT NULL</td><td>Nome de matrícula do discente no SUAP.</td></tr>
          <tr><td><code>apelido</code></td><td>VARCHAR(60)</td><td>NOT NULL</td><td>Nome de guerra esportivo exibido na Carta FUT.</td></tr>
          <tr><td><code>posicao</code></td><td>VARCHAR(10)</td><td>NOT NULL</td><td>Posição principal: GOL, ZAG, ALA, MEI ou ATA.</td></tr>
          <tr><td><code>posicao_secundaria</code></td><td>VARCHAR(10)</td><td>NULL</td><td>Segunda opção tática para encaixe em quadra.</td></tr>
          <tr><td><code>perna</code></td><td>VARCHAR(5)</td><td>NOT NULL</td><td>Pé preferido: R (Destro), L (Canhoto), LR (Ambidestro).</td></tr>
          <tr><td><code>status</code></td><td>VARCHAR(20)</td><td>NOT NULL</td><td>Vínculo com a pelada: 'mensalista' ou 'convidado'.</td></tr>
          <tr><td><code>foto</code></td><td>MEDIUMTEXT</td><td>NULL</td><td>Caminho relativo (<code>fotos/foto_1.jpg</code>) ou base64.</td></tr>
          <tr><td><code>rit, fin, pas, dri, def, fis</code></td><td>INT</td><td>NOT NULL</td><td>Os 6 atributos técnicos individuais do atleta (0 a 99).</td></tr>
          <tr><td><code>ovr</code></td><td>INT</td><td>NOT NULL</td><td>Overall ponderado calculado pela posição.</td></tr>
          <tr><td><code>jogos_fora_seguidos</code></td><td>INT</td><td>DEFAULT 0</td><td>Contador de partidas descansando no banco (fila justa).</td></tr>
          <tr><td><code>vezes_no_gol</code></td><td>INT</td><td>DEFAULT 0</td><td>Contador de vezes em que atuou como goleiro.</td></tr>
        </tbody>
      </table>
      <div class="fonte-legenda">Fonte: Próprio Autor.</div>
    </div>

    <div class="tabela-container">
      <div class="tabela-titulo">Tabela 06 – Dicionário de Dados: Tabelas `babas`, `baba_times` e `baba_partidas`</div>
      <table>
        <thead>
          <tr><th>Tabela</th><th>Campos Principais</th><th>Tipo / Chave</th><th>Função e Regras</th></tr>
        </thead>
        <tbody>
          <tr><td><code>babas</code></td><td><code>id</code>, <code>usuario_id</code>, <code>data_baba</code>, <code>modo_goleiro</code>, <code>diferenca_ovr</code></td><td>PK, FK, DATE, DECIMAL</td><td>Registra a sessão mestra do baba, data e equilíbrio.</td></tr>
          <tr><td><code>baba_times</code></td><td><code>id</code>, <code>baba_id</code>, <code>nome</code>, <code>media_ovr</code>, <code>titulares_json</code>, <code>reservas_json</code></td><td>PK, FK (CASCADE), TEXT</td><td>Armazena a composição de cada time e médias.</td></tr>
          <tr><td><code>baba_partidas</code></td><td><code>id</code>, <code>baba_id</code>, <code>numero_jogo</code>, <code>time_casa</code>, <code>time_fora</code>, <code>goleiro_casa</code></td><td>PK, FK (CASCADE), VARCHAR</td><td>Agenda e histórico da sequência de confrontos.</td></tr>
          <tr><td><code>logs_seguranca</code></td><td><code>id</code>, <code>usuario_id</code>, <code>acao</code>, <code>ip</code>, <code>user_agent</code>, <code>criado_em</code></td><td>PK, FK, TIMESTAMP</td><td>Trilha de auditoria para monitoramento de acessos.</td></tr>
        </tbody>
      </table>
      <div class="fonte-legenda">Fonte: Próprio Autor.</div>
    </div>

    <h3 class="subsection-title" id="sec-4-3">4.3 Script DDL (Data Definition Language)</h3>
    <p>
      O banco de dados é inicializado automaticamente pelo script <code>php api/setup_db.php</code> a partir do arquivo <code>database.sql</code>, que cria as tabelas com motor InnoDB e charset <code>utf8mb4</code>:
    </p>
    <pre><code>CREATE DATABASE IF NOT EXISTS chico_bet CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE chico_bet;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    nivel ENUM('admin', 'organizador') DEFAULT 'admin',
    codigo_recuperacao VARCHAR(10) NULL,
    codigo_expira_em DATETIME NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS jogadores (
    id VARCHAR(50) PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    apelido VARCHAR(60) NOT NULL,
    posicao VARCHAR(10) NOT NULL DEFAULT 'MEI',
    posicao_secundaria VARCHAR(10) NULL,
    perna VARCHAR(5) NOT NULL DEFAULT 'R',
    status VARCHAR(20) NOT NULL DEFAULT 'mensalista',
    foto MEDIUMTEXT NULL,
    rit INT NOT NULL DEFAULT 70, fin INT NOT NULL DEFAULT 70,
    pas INT NOT NULL DEFAULT 70, dri INT NOT NULL DEFAULT 70,
    def INT NOT NULL DEFAULT 70, fis INT NOT NULL DEFAULT 70,
    ovr INT NOT NULL DEFAULT 70,
    jogos_fora_seguidos INT DEFAULT 0, vezes_no_gol INT DEFAULT 0
) ENGINE=InnoDB;</code></pre>
  </div>

  <!-- ================= SEÇÃO 5: LOGICA E ALGORITMOS ================= -->
  <div class="page" id="sec-5">
    <h2 class="section-title">5 LÓGICA DE NEGÓCIO E ALGORITMOS DO SORTEIO</h2>

    <h3 class="subsection-title" id="sec-5-1">5.1 Algoritmo Snake-Draft com Busca Local 2-Opt Swaps</h3>
    <p>
      O equilíbrio técnico do Chico B.E.T não é fruto de aleatoriedade pura. Para erradicar as "panelas", implementamos uma rotina combinatória em duas fases:
    </p>

    <div class="nota-box">
      <strong>Fase 1 — Distribuição em Serpente (Snake-Draft):</strong><br>
      Os atletas presentes são ordenados pelo Overall de forma decrescente. Na primeira rodada, o algoritmo distribui sequencialmente do Time 1 ao Time N; na rodada seguinte, inverte o sentido (do Time N ao Time 1). Esse processo elimina a vantagem de ser o primeiro time sorteado.<br><br>
      <strong>Fase 2 — Busca Local com 600 Iterações 2-Opt Swaps:</strong><br>
      O motor sorteia pares de atletas de linha pertencentes a times distintos e simula a troca. A troca só se consolida se reduzir a função de custo global:
      <pre><code>Custo = (0.60 * ΔOVR_Titulares) + (0.40 * ΔOVR_Total) + Penalidade_Posição</code></pre>
      Onde <code>ΔOVR</code> é a diferença entre a maior e a menor média de OVR entre as equipes. O resultado prático é que a diferença média final fica rigorosamente <strong>inferior a 0.5 ponto</strong>.
    </div>

    <h3 class="subsection-title" id="sec-5-2">5.2 Formação Tática Oficial da Quadra (1-2-2-1) e Vagas Abertas</h3>
    <p>
      A quadra poliesportiva do IFBA Eunápolis atende à modalidade de futsal 7a0. A prancheta tática do sistema fixa com rigor a formação clássica <strong>1-2-2-1</strong>:
    </p>
    <ul>
      <li><strong>1 Goleiro (GOL):</strong> Centralizado na linha de fundo, destacado com moldura dourada (<code>.slot-gk</code>) e o ícone 🧤;</li>
      <li><strong>2 Zagueiros (ZAG):</strong> Zagueiro Esquerdo (<code>pos-zag-e</code>) e Zagueiro Direito (<code>pos-zag-d</code>);</li>
      <li><strong>2 Alas (ALA):</strong> Ala Esquerdo (<code>pos-ala-e</code>) e Ala Direito (<code>pos-ala-d</code>);</li>
      <li><strong>1 Centroavante (ATA):</strong> Atacante de referência ofensiva (<code>pos-ata</code>).</li>
    </ul>
    <p>
      <strong>Engenharia de Vagas Abertas em Times Reduzidos:</strong> Quando o baba conta com número de atletas que não preenche múltiplos de 6 (ex.: um time com 5 atletas), o sistema <strong>não deforma o campo</strong>. Os 6 postos permanecem visíveis, e a vaga desocupada é representada com um círculo tracejado (<code>.slot-photo.empty</code>) contendo a sigla da posição vazia (ex.: <code>ALA</code>) e a etiqueta <code>Vago ALA</code>, assegurando clareza tática imediata.
    </p>

    <h3 class="subsection-title" id="sec-5-3">5.3 Tratamento Flexível de Goleiros (Três Modos Operacionais)</h3>
    <p>
      Para atender à realidade de cada noite de jogo, disponibilizamos três modalidades de goleiro:
    </p>
    <ul>
      <li><strong>Com Goleiro Fixo (<code>com</code>):</strong> Aloca os goleiros de ofício da turma (Paulo, Ícaro, Abner e Daniel) debaixo das traves;</li>
      <li><strong>Sem Goleiro Fixo / Rodízio Interno (<code>sem-rodizio</code>):</strong> Os próprios atletas de linha de cada time revezam no gol ciclicamente uma partida cada;</li>
      <li><strong>Goleiro Externo (<code>sem-externo</code>):</strong> Convidados externos atuam exclusivamente no gol, liberando todos os alunos para a linha.</li>
    </ul>

    <h3 class="subsection-title" id="sec-5-4">5.4 Motor de Revezamento Individual de Atletas (Convidado ⇆ Fixo)</h3>
    <p>
      Para erradicar discussões na beira da quadra, o motor de jogos implementa uma política transparente de substituição:
    </p>
    <div class="nota-box">
      <strong>Regra de Ouro do Revezamento:</strong><br>
      <em>"Convidado no banco de reservas reveza prioritariamente com convidado em quadra. Caso não haja outro convidado no time, o revezamento é feito com o mensalista fixo há mais tempo sem descansar."</em>
    </div>
  </div>

  <!-- ================= SEÇÃO 6: ELENCO ================= -->
  <div class="page" id="sec-6">
    <h2 class="section-title">6 ELENCO E MASSA DE DADOS DE TESTES (SUAP)</h2>
    <p>
      O elenco cadastrado no banco relacional reflete fielmente os integrantes da turma de ADS do IFBA Campus Eunápolis, com atributos técnicos nivelados para simulação realista:
    </p>

    <div class="nota-box">
      <strong>Contexto e Origem dos Dados de Testes:</strong><br>
      A autoria e o desenvolvimento deste software pertencem estritamente aos <strong>5 discentes desenvolvedores</strong> (Paulo Amaral, Victor Hugo, Kauan Bento, Francisco António e Yan Lacerda). Os demais 29 estudantes e a professora orientadora foram incluídos como massa de dados esportiva, extraída a partir da lista oficial de presença do <strong>SUAP (IFBA Eunápolis)</strong>, para permitir testes de estresse em escala real.
    </div>

    <div class="tabela-container">
      <div class="tabela-titulo">Tabela 07 – Elenco Completo de Atletas Cadastrados no Banco de Dados</div>
      <table>
        <thead>
          <tr><th>#</th><th>Nome Oficial (SUAP)</th><th>Nome de Guerra</th><th>Posição</th><th>OVR</th><th>Pé</th><th>Categoria</th></tr>
        </thead>
        <tbody>
          <tr><td>01</td><td>Ana Cristina Oliveira Linhares</td><td>Profª Cris Linhares</td><td>MEI / ATA</td><td>85</td><td>R</td><td>Docente / Mensalista</td></tr>
          <tr><td>02</td><td>Kauan Bento Cerqueira</td><td>Bento</td><td>ATA / ALA</td><td>81</td><td>L</td><td>Mensalista (Autor)</td></tr>
          <tr><td>03</td><td>Victor Hugo Santana Sousa</td><td>Victor</td><td>MEI / ALA</td><td>81</td><td>R</td><td>Mensalista (Autor)</td></tr>
          <tr><td>04</td><td>Paulo César Barreto Amaral</td><td>Capitão Paulo</td><td>GOL / ZAG</td><td>78</td><td>R</td><td>Mensalista (Autor)</td></tr>
          <tr><td>05</td><td>Francisco Simão Escrita António</td><td>Chico Muralha</td><td>ZAG / MEI</td><td>78</td><td>R</td><td>Mensalista (Autor)</td></tr>
          <tr><td>06</td><td>Guilherme Pereira Coelho</td><td>Guilherme Paredão</td><td>ZAG / GOL</td><td>78</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>07</td><td>João Vitor Souza de Abreu</td><td>JV Artilheiro</td><td>ATA / MEI</td><td>78</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>08</td><td>José Henrique Araújo Ravani</td><td>Zé Fumaça</td><td>ATA / ALA</td><td>78</td><td>L</td><td>Mensalista</td></tr>
          <tr><td>09</td><td>Luís Roberto Barbosa Braga Almeida</td><td>Roberto Matador</td><td>ATA / MEI</td><td>78</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>10</td><td>Marcelo Henrique Noronha Brito</td><td>Marcelo Brocador</td><td>ATA / ALA</td><td>78</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>11</td><td>Marcelo Oliveira Campos</td><td>Marcelo Flecha</td><td>ALA / ATA</td><td>78</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>12</td><td>Pedro Wandrey Barbosa Xavier</td><td>Pedro Raça</td><td>ZAG / MEI</td><td>78</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>13</td><td>Ícaro Rodrigues Pacheco</td><td>Ícaro Muralha</td><td>GOL / ZAG</td><td>76</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>14</td><td>Jhon Abner Santos Almeida</td><td>Abner Paredão</td><td>GOL / ZAG</td><td>75</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>15</td><td>Luis Gustavo Silva Melo</td><td>Luis Gustavo</td><td>ZAG / ALA</td><td>75</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>16</td><td>Alejandro de Lima Costa</td><td>Alejandro Finta</td><td>ALA / MEI</td><td>74</td><td>R</td><td>Convidado</td></tr>
          <tr><td>17</td><td>Ana Beatriz de Andrade Casiano</td><td>Bia Craque</td><td>MEI / ALA</td><td>74</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>18</td><td>Daniele Soares de Araujo</td><td>Dani Precisão</td><td>ALA / MEI</td><td>74</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>19</td><td>Ian Marcos Rocha Santos</td><td>Ian Relâmpago</td><td>ALA / ATA</td><td>74</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>20</td><td>Lucas de Oliveira Figueiredo</td><td>Lucas Tanque</td><td>ZAG / MEI</td><td>74</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>21</td><td>Maria Eduarda Lima Silveira</td><td>Madu Drible</td><td>MEI / ALA</td><td>74</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>22</td><td>Raylla Bianka Ferreira Dias</td><td>Raylla Toque</td><td>ALA / MEI</td><td>74</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>23</td><td>Alaine Santos da Silva</td><td>Alaine Firmeza</td><td>ZAG / MEI</td><td>73</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>24</td><td>Eduardo Moreira Santos Barreto</td><td>Dudu Seguro</td><td>ZAG / ALA</td><td>73</td><td>R</td><td>Convidado</td></tr>
          <tr><td>25</td><td>Jefferson Conceição dos Santos</td><td>Jeff Cadência</td><td>MEI / ALA</td><td>73</td><td>R</td><td>Convidado</td></tr>
          <tr><td>26</td><td>João Batista Vieira Carvalho Júnior</td><td>JB Batista</td><td>ZAG / ALA</td><td>73</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>27</td><td>Jorvane Pereira dos Santos</td><td>Jorvane Motor</td><td>MEI / ALA</td><td>73</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>28</td><td>Karine Vitoria Rodrigues</td><td>Karine Classe</td><td>MEI / ALA</td><td>73</td><td>R</td><td>Convidado</td></tr>
          <tr><td>29</td><td>Lucas Souza Santos</td><td>Lucas Souza</td><td>ALA / MEI</td><td>73</td><td>L</td><td>Mensalista</td></tr>
          <tr><td>30</td><td>Queteli Tourinho de Oliveira</td><td>Queteli Veloz</td><td>ALA / MEI</td><td>73</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>31</td><td>Ellen Cristina Ferreira Bispo</td><td>Ellen Trunfa</td><td>ATA / ALA</td><td>66</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>32</td><td>Ricardo Germano Westfal Souza</td><td>Renatão dos 3 OITÃO</td><td>ZAG / GOL</td><td>59</td><td>R</td><td>Mensalista</td></tr>
          <tr><td>33</td><td>Daniel da Silva Souza</td><td>Luva de Farmácia</td><td>GOL / ZAG</td><td>58</td><td>R</td><td>Convidado</td></tr>
          <tr><td>34</td><td>Yan Cristiano Oliveira Lacerda</td><td>Yan Flecha</td><td>ALA / MEI</td><td>55</td><td>LR</td><td>Mensalista (Autor)</td></tr>
          <tr><td>35</td><td>Isaac Carvalho Paternostro</td><td>Isaac Maestro</td><td>MEI / ATA</td><td>30</td><td>R</td><td>Mensalista</td></tr>
        </tbody>
      </table>
      <div class="fonte-legenda">Fonte: Próprio Autor / SUAP IFBA Eunápolis.</div>
    </div>
  </div>

  <!-- ================= SEÇÃO 7: TELAS REAIS ================= -->
  <div class="page" id="sec-7">
    <h2 class="section-title">7 INTERFACE GRÁFICA E TELAS REAIS DO SISTEMA</h2>
    <p>
      As figuras a seguir foram capturadas diretamente do sistema em execução no servidor local, comprovando a interface esportiva, o funcionamento dos módulos e a validação visual das regras de negócio:
    </p>

    <h3 class="subsection-title" id="sec-7-1">7.1 Catálogo de Cartas FUT com Ordenação e Estrelas de Drible</h3>
    <div class="figura-container">
      <div class="figura-card">
        <img src="{img01_b64}" alt="Catálogo de Cartas FUT">
      </div>
      <div class="figura-titulo">Figura 01 – Catálogo oficial de Cartas FUT ordenado por maior OVR com estrelas dinâmicas</div>
      <div class="figura-fonte">Fonte: Próprio Autor.</div>
    </div>
  </div>

  <div class="page">
    <h3 class="subsection-title" id="sec-7-2">7.2 Painel de Presença e Configuração do Sorteio</h3>
    <div class="figura-container">
      <div class="figura-card">
        <img src="{img05_b64}" alt="Painel de Presença e Sorteio">
      </div>
      <div class="figura-titulo">Figura 02 – Painel de lista de presença e configuração do sorteio</div>
      <div class="figura-fonte">Fonte: Próprio Autor.</div>
    </div>

    <h3 class="subsection-title" id="sec-7-3">7.3 Prancheta Tática Oficial 1-2-2-1 com Goleiro Dourado</h3>
    <div class="figura-container">
      <div class="figura-card">
        <img src="{img02_b64}" alt="Prancheta Tática Oficial 1-2-2-1">
      </div>
      <div class="figura-titulo">Figura 03 – Prancheta tática oficial 1-2-2-1 com slot GOL dourado</div>
      <div class="figura-fonte">Fonte: Próprio Autor.</div>
    </div>
  </div>

  <div class="page">
    <h3 class="subsection-title" id="sec-7-4">7.4 Comportamento Tático com Elenco Reduzido (Vagas Abertas)</h3>
    <div class="figura-container">
      <div class="figura-card">
        <img src="{img03_b64}" alt="Prancheta com Vagas Abertas Tracejadas">
      </div>
      <div class="figura-titulo">Figura 04 – Prancheta tática com vagas abertas tracejadas em time com 5 atletas</div>
      <div class="figura-fonte">Fonte: Próprio Autor.</div>
    </div>

    <h3 class="subsection-title" id="sec-7-5">7.5 Modo Sem Goleiro Fixo (Rodízio Interno no Gol)</h3>
    <div class="figura-container">
      <div class="figura-card">
        <img src="{img04_b64}" alt="Modo Sem Goleiro Fixo">
      </div>
      <div class="figura-titulo">Figura 05 – Campo tático no modo sem goleiro fixo com rodízio interno</div>
      <div class="figura-fonte">Fonte: Próprio Autor.</div>
    </div>
  </div>

  <div class="page">
    <h3 class="subsection-title" id="sec-7-6">7.6 Cronograma de Partidas do Rodízio com Detalhamento de Trocas</h3>
    <div class="figura-container">
      <div class="figura-card">
        <img src="{img06_b64}" alt="Cronograma Sequencial de Partidas">
      </div>
      <div class="figura-titulo">Figura 06 – Cronograma sequencial de partidas com substituições e tags de trocas</div>
      <div class="figura-fonte">Fonte: Próprio Autor.</div>
    </div>
  </div>

  <!-- ================= SEÇÃO 8: SEGURANÇA ================= -->
  <div class="page" id="sec-8">
    <h2 class="section-title">8 SEGURANÇA E VALIDAÇÕES DO SISTEMA</h2>
    <p>
      A segurança da aplicação foi projetada seguindo as diretrizes oficiais de desenvolvimento web seguro:
    </p>
    <ul>
      <li><strong>Proteção contra SQL Injection:</strong> Utilização estrita de Prepared Statements com PDO sem emulação (<code>PDO::ATTR_EMULATE_PREPARES =&gt; false</code>), garantindo que dados de entrada nunca sejam interpretados como código SQL;</li>
      <li><strong>Criptografia com Bcrypt:</strong> Armazenamento seguro de senhas através de <code>password_hash($senha, PASSWORD_DEFAULT)</code> gerando hashes irreversíveis com custo computacional 10;</li>
      <li><strong>Segurança de Sessão e Cookies:</strong> Cookies de autenticação com atributo <code>HttpOnly</code> ativado para prevenção de roubo de sessão via ataques Cross-Site Scripting (XSS);</li>
      <li><strong>Trilha de Auditoria (<code>logs_seguranca</code>):</strong> Registro em tempo real de acessos, erros de login e alterações com data, hora, IP do cliente e user-agent;</li>
      <li><strong>Fluxo de Recuperação Local de Senha:</strong> Geração segura de código de 6 dígitos via <code>random_int(100000, 999999)</code> gravado no MySQL com expiração de 15 minutos e retorno imediato na tela em ambiente local de testes.</li>
    </ul>

    <h2 class="section-title" id="sec-9">9 CASOS DE TESTES AUTOMATIZADOS (BATERIA 100% OK)</h2>
    <p>
      Para garantir conformidade operacional, o Chico B.E.T conta com 20 casos de testes automatizados executados via CLI:
    </p>

    <div class="tabela-container">
      <div class="tabela-titulo">Tabela 08 – Relatório dos Casos de Teste Automatizados</div>
      <table>
        <thead>
          <tr><th>Caso</th><th>Módulo / Script</th><th>Cenário Testado</th><th>Resultado Obtido</th><th>Status</th></tr>
        </thead>
        <tbody>
          <tr><td>CT01</td><td><code>teste_api.php</code></td><td>Conexão Singleton PDO com MySQL</td><td>Conexão ativa e tabelas acessíveis</td><td>APROVADO</td></tr>
          <tr><td>CT02</td><td><code>teste_api.php</code></td><td>Autenticação com credenciais válidas</td><td>Acesso permitido (HTTP 200) com sessão</td><td>APROVADO</td></tr>
          <tr><td>CT03</td><td><code>teste_api.php</code></td><td>Tentativa de login com senha incorreta</td><td>Acesso negado (HTTP 401) com erro JSON</td><td>APROVADO</td></tr>
          <tr><td>CT04</td><td><code>teste_api.php</code></td><td>Cadastro com formato de e-mail inválido</td><td>Rejeição com validação (HTTP 400)</td><td>APROVADO</td></tr>
          <tr><td>CT05</td><td><code>teste_api.php</code></td><td>Cadastro com e-mail duplicado</td><td>Bloqueio por unicidade relacional (HTTP 400)</td><td>APROVADO</td></tr>
          <tr><td>CT06</td><td><code>teste_api.php</code></td><td>Validação de campos obrigatórios</td><td>Exibição de erro para campos vazios</td><td>APROVADO</td></tr>
          <tr><td>CT07</td><td><code>teste_api.php</code></td><td>Cadastro de atleta no banco SQL</td><td>Atleta inserido com ID único gerado</td><td>APROVADO</td></tr>
          <tr><td>CT08</td><td><code>teste_api.php</code></td><td>Consulta de atleta por ID</td><td>Dados íntegros retornados da tabela</td><td>APROVADO</td></tr>
          <tr><td>CT09</td><td><code>teste_api.php</code></td><td>Atualização de atributos e apelido</td><td>Registro atualizado no MySQL</td><td>APROVADO</td></tr>
          <tr><td>CT10</td><td><code>teste_api.php</code></td><td>Exclusão física de atleta</td><td>Registro removido com integridade</td><td>APROVADO</td></tr>
          <tr><td>CT11</td><td><code>teste_api.php</code></td><td>Redefinição de senha com token local</td><td>Hash Bcrypt gravado e login validado</td><td>APROVADO</td></tr>
          <tr><td>CT12</td><td><code>teste-sorteio.js</code></td><td>Alocação de goleiros de verdade</td><td>1 goleiro fixo por time no modo 'com'</td><td>APROVADO</td></tr>
          <tr><td>CT13</td><td><code>teste-sorteio.js</code></td><td>Goleiro convidado externo</td><td>Prioridade para goleiro externo</td><td>APROVADO</td></tr>
          <tr><td>CT14</td><td><code>teste-sorteio.js</code></td><td>Modo rodízio no time</td><td>Gol distribuído ciclicamente na equipe</td><td>APROVADO</td></tr>
          <tr><td>CT15</td><td><code>teste-sorteio.js</code></td><td>Limite de 24 atletas em quadra</td><td>24+ presentes formam 4 times de 6 e reservas</td><td>APROVADO</td></tr>
          <tr><td>CT16</td><td><code>teste-sorteio.js</code></td><td>Goleiro excedente na linha</td><td>Quem tem posição secundária vai para a linha</td><td>APROVADO</td></tr>
          <tr><td>CT17</td><td><code>teste-sorteio.js</code></td><td>Rodízio com 4 e 5 equipes</td><td>Nenhum time joga duas partidas seguidas</td><td>APROVADO</td></tr>
          <tr><td>CT18</td><td><code>teste-sorteio.js</code></td><td>Estresse: 30 sorteios com 28 atletas</td><td>Diferença média máxima &le; 0.29 OVR</td><td>APROVADO</td></tr>
          <tr><td>CT19</td><td><code>teste-sorteio.js</code></td><td>Revezamento: Convidado ⇆ Convidado</td><td>Convidado no banco reveza com convidado</td><td>APROVADO</td></tr>
          <tr><td>CT20</td><td><code>teste-sorteio.js</code></td><td>Revezamento: Convidado ⇆ Fixo</td><td>Sem outro convidado, reveza com fixo</td><td>APROVADO</td></tr>
        </tbody>
      </table>
      <div class="fonte-legenda">Fonte: Próprio Autor.</div>
    </div>
  </div>

  <!-- ================= SEÇÃO 10 E 11: CONCLUSÃO ================= -->
  <div class="page" id="sec-10">
    <h2 class="section-title">10 CONSIDERAÇÕES FINAIS</h2>
    <p>
      O desenvolvimento do <strong>Chico B.E.T</strong> representou para a nossa equipe uma experiência completa e integradora de Engenharia de Software e Programação Web. Foi possível aplicar na prática os conceitos teóricos de modelagem relacional, segurança de aplicações, otimização de algoritmos e modularidade de interface visual.
    </p>
    <p>
      Todas as solicitações da professora orientadora <strong>Ana Cristina Oliveira Linhares</strong> foram plenamente sanadas: a definição do acrônimo B.E.T foi detalhada na primeira seção, os Requisitos Funcionais e Não Funcionais foram formalmente segregados, as fotos reais do projeto foram incorporadas no formato acadêmico oficial com legendas padronizadas e o banco de dados MySQL foi totalmente integrado.
    </p>
    <p>
      O sistema encontra-se pronto, funcional e validado por testes automatizados, pronto para ser implantado na rotina esportiva do IFBA Campus Eunápolis.
    </p>

    <h2 class="section-title" id="sec-11" style="margin-top: 35px;">11 REFERÊNCIAS</h2>
    <p class="sem-recuo">EA SPORTS. <strong>EA Sports FC Ultimate Team Ratings &amp; Attributes System</strong>. Electronic Arts Inc., 2024.</p>
    <p class="sem-recuo">INSTITUTO FEDERAL DA BAHIA. <strong>Regulamento de Ensino e Atividades Acadêmicas do IFBA</strong>. Salvador: IFBA, 2024. Disponível em: &lt;https://portal.ifba.edu.br&gt;. Acesso em: 30 nov. 2026.</p>
    <p class="sem-recuo">ORACLE CORPORATION. <strong>MySQL 8.0 Reference Manual</strong>. Oracle, 2024. Disponível em: &lt;https://dev.mysql.com/doc/&gt;. Acesso em: 30 nov. 2026.</p>
    <p class="sem-recuo">PHP GROUP. <strong>PHP 8.2 Documentation &amp; PDO Driver Manual</strong>. The PHP Group, 2024. Disponível em: &lt;https://www.php.net/manual/pt_BR/&gt;. Acesso em: 30 nov. 2026.</p>
    <p class="sem-recuo">PRESSMAN, Roger S.; MAXIM, Bruce R. <strong>Engenharia de Software: Uma Abordagem Profissional</strong>. 8. ed. Porto Alegre: AMGH, 2016.</p>
    <p class="sem-recuo">SOMMERVILLE, Ian. <strong>Engenharia de Software</strong>. 10. ed. São Paulo: Pearson Education do Brasil, 2019.</p>
    <p class="sem-recuo">W3C (World Wide Web Consortium). <strong>HTML5 &amp; CSS3 Web Standards Recommendations</strong>. W3C, 2024. Disponível em: &lt;https://www.w3.org/&gt;. Acesso em: 30 nov. 2026.</p>

    <div style="margin-top: 60px; text-align: center; font-size: 10pt; font-weight: bold; text-transform: uppercase;">
      Eunápolis, BA<br>2026
    </div>
  </div>

</body>
</html>
"""

html_path = os.path.join(base_dir, "docs", "documento_oficial_ifba.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Arquivo HTML gerado com sucesso: {html_path}")

# Compilando para PDF com Chrome / Edge
chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
browser_path = chrome_path if os.path.exists(chrome_path) else edge_path

pdf_output = os.path.join(base_dir, "docs", "ESPECIFICACAO_PROJETO_CHICO_BET.pdf")
file_url = "file:///" + html_path.replace("\\", "/")

print(f"Executando navegador para gerar PDF: {browser_path}")
print(f"URL de entrada: {file_url}")
print(f"Arquivo PDF de saída: {pdf_output}")

cmd = [
    browser_path,
    "--headless",
    "--disable-gpu",
    "--no-margins",
    f"--print-to-pdf={pdf_output}",
    file_url
]

res = subprocess.run(cmd, capture_output=True, text=True)
if os.path.exists(pdf_output):
    size = os.path.getsize(pdf_output)
    print(f"SUCESSO TOTAL! PDF gerado com {size} bytes (~{size / (1024*1024):.2f} MB)")
else:
    print(f"Erro ao gerar PDF: {res.stderr}")
