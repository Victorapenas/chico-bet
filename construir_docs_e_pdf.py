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
      margin: 18mm 14mm 18mm 14mm;
    }}
    
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
      font-size: 10pt;
      line-height: 1.55;
      color: #1e293b;
      background: #ffffff;
    }}

    .page {{
      page-break-after: always;
      position: relative;
    }}

    .cover-page {{
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 94vh;
      text-align: center;
      padding: 10px 10px;
    }}

    .cover-header {{
      margin-bottom: 20px;
    }}

    .cover-logo {{
      width: 130px;
      height: auto;
      margin-bottom: 12px;
    }}

    .inst-title {{
      font-size: 12pt;
      font-weight: 800;
      color: #0f172a;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}

    .inst-subtitle {{
      font-size: 10.5pt;
      font-weight: 600;
      color: #166534;
      margin-top: 4px;
      text-transform: uppercase;
    }}

    .inst-meta {{
      font-size: 9pt;
      color: #475569;
      margin-top: 4px;
    }}

    .cover-body {{
      margin: 20px 0;
    }}

    .doc-main-title {{
      font-size: 18pt;
      font-weight: 900;
      color: #0f172a;
      line-height: 1.25;
      margin-bottom: 8px;
      text-transform: uppercase;
    }}

    .doc-sub-title {{
      font-size: 12pt;
      font-weight: 700;
      color: #0284c7;
      margin-bottom: 10px;
    }}

    .doc-acronym-badge {{
      display: inline-block;
      background: #f1f5f9;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      padding: 6px 14px;
      font-size: 9.5pt;
      color: #334155;
      font-weight: 600;
      margin-top: 8px;
    }}

    .cover-team-box {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 14px;
      text-align: left;
      margin: 15px auto;
      max-width: 620px;
    }}

    .cover-team-title {{
      font-size: 10pt;
      font-weight: 700;
      color: #0f172a;
      margin-bottom: 8px;
      text-transform: uppercase;
      border-bottom: 2px solid #0284c7;
      padding-bottom: 4px;
    }}

    .cover-team-list {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px 14px;
      font-size: 8pt;
      color: #334155;
    }}

    .team-member-item strong {{
      color: #0f172a;
    }}

    .cover-footer {{
      font-size: 9.5pt;
      font-weight: 600;
      color: #64748b;
      text-transform: uppercase;
      letter-spacing: 1px;
    }}

    /* FOLHA DE ROSTO */
    .rosto-box {{
      margin-top: 140px;
      margin-left: auto;
      width: 55%;
      background: #f8fafc;
      border-left: 4px solid #0284c7;
      padding: 18px;
      font-size: 9.5pt;
      line-height: 1.5;
      color: #334155;
      text-align: justify;
    }}

    /* TITULOS */
    h1, h2, h3, h4 {{
      color: #0f172a;
      font-weight: 800;
      page-break-after: avoid;
    }}

    h2 {{
      font-size: 13pt;
      border-bottom: 2px solid #e2e8f0;
      padding-bottom: 4px;
      margin-top: 22px;
      margin-bottom: 12px;
      color: #0f172a;
      text-transform: uppercase;
    }}

    h3 {{
      font-size: 11pt;
      margin-top: 14px;
      margin-bottom: 6px;
      color: #0369a1;
    }}

    h4 {{
      font-size: 9.5pt;
      margin-top: 10px;
      margin-bottom: 4px;
      color: #334155;
    }}

    p {{
      margin-bottom: 8px;
      text-align: justify;
    }}

    ul, ol {{
      margin-left: 20px;
      margin-bottom: 10px;
    }}

    li {{
      margin-bottom: 3px;
    }}

    /* TABELAS */
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 10px 0 14px 0;
      font-size: 8pt;
      page-break-inside: avoid;
    }}

    th, td {{
      border: 1px solid #cbd5e1;
      padding: 5px 7px;
      text-align: left;
    }}

    th {{
      background-color: #f1f5f9;
      font-weight: 700;
      color: #0f172a;
    }}

    tr:nth-child(even) td {{
      background-color: #f8fafc;
    }}

    /* FIGURAS E SCREENSHOTS */
    .figure-card {{
      margin: 14px 0 16px 0;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      overflow: hidden;
      background: #f8fafc;
      page-break-inside: avoid;
      text-align: center;
    }}

    .figure-card img {{
      max-width: 100%;
      max-height: 380px;
      height: auto;
      display: block;
      margin: 0 auto;
      object-fit: contain;
    }}

    .figure-caption {{
      padding: 6px 10px;
      font-size: 8pt;
      font-weight: 600;
      color: #475569;
      background: #ffffff;
      border-top: 1px solid #e2e8f0;
      text-align: center;
    }}

    /* CAIXAS DE DESTAQUE */
    .callout {{
      background: #f0fdf4;
      border-left: 4px solid #16a34a;
      padding: 8px 12px;
      border-radius: 4px;
      margin: 10px 0;
      font-size: 9pt;
    }}

    .callout-blue {{
      background: #f0f9ff;
      border-left: 4px solid #0284c7;
      padding: 8px 12px;
      border-radius: 4px;
      margin: 10px 0;
      font-size: 9pt;
    }}

    .callout-title {{
      font-weight: 700;
      color: #0f172a;
      margin-bottom: 3px;
    }}

    pre, code {{
      font-family: 'Consolas', 'Courier New', monospace;
      font-size: 8pt;
    }}

    pre {{
      background: #0f172a;
      color: #e2e8f0;
      padding: 8px 12px;
      border-radius: 6px;
      overflow-x: auto;
      margin: 8px 0 12px 0;
      page-break-inside: avoid;
    }}

    code {{
      background: #f1f5f9;
      color: #0f172a;
      padding: 1px 3px;
      border-radius: 3px;
    }}

    pre code {{
      background: transparent;
      color: inherit;
      padding: 0;
    }}

    .badge-status {{
      display: inline-block;
      padding: 2px 5px;
      border-radius: 3px;
      font-size: 7pt;
      font-weight: 700;
      text-transform: uppercase;
    }}
    .badge-pass {{ background: #dcfce7; color: #166534; }}
    .badge-rf {{ background: #e0f2fe; color: #0369a1; }}
    .badge-rnf {{ background: #fef3c7; color: #92400e; }}

    .toc-item {{
      display: flex;
      justify-content: space-between;
      margin-bottom: 5px;
      border-bottom: 1px dotted #cbd5e1;
      padding-bottom: 2px;
    }}
    .toc-title {{ font-weight: 600; color: #0f172a; }}
  </style>
</head>
<body>

  <!-- ================= CAPA ================= -->
  <div class="page cover-page">
    <div class="cover-header">
      <img src="{logo_b64}" alt="Instituto Federal da Bahia - Campus Eunápolis" class="cover-logo">
      <div class="inst-title">Instituto Federal de Educação, Ciência e Tecnologia da Bahia</div>
      <div class="inst-subtitle">Campus Eunápolis</div>
      <div class="inst-meta">Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS) — 4º Semestre</div>
      <div class="inst-meta">Disciplina: Programação Web | Docente: Profª Ana Cristina Oliveira Linhares</div>
    </div>

    <div class="cover-body">
      <div class="doc-main-title">Especificação de Projeto de Software</div>
      <div class="doc-sub-title">Sistema Chico B.E.T — Versão 3.0 Final Integrada</div>
      <div class="doc-acronym-badge">
        <strong>B.E.T:</strong> Balanceador de Equipes e Torneios (<em>Baba Equilibrado e Tático</em>)
      </div>
    </div>

    <div class="cover-team-box">
      <div class="cover-team-title">Equipe de Desenvolvimento (Discentes Autores):</div>
      <div class="cover-team-list" style="grid-template-columns: 1fr; gap: 8px;">
        <div class="team-member-item"><strong>Paulo César Barreto Amaral</strong> (Matrícula: 202411240025) — Arquiteto da Lógica de Negócio e Algoritmos (JavaScript). Focou no coração do sistema para o sorteio funcionar redondinho.</div>
        <div class="team-member-item"><strong>Victor Hugo Santana Sousa</strong> (Matrícula: 202511240019) — Mestre da Estrutura HTML e colaboração fortíssima na Lógica JavaScript junto com o Paulo.</div>
        <div class="team-member-item"><strong>Kauan Bento Cerqueira</strong> (Matrícula: 202511240004) — O mago da Estilização, Design & UI/UX (CSS Modular), atuando junto com o Francisco para deixar tudo com cara de FIFA.</div>
        <div class="team-member-item"><strong>Francisco Simão Escrita António</strong> (Matrícula: 202511240033) — Responsável pela Estilização (CSS) junto com o Bento e pela Documentação do projeto.</div>
        <div class="team-member-item"><strong>Yan Cristiano Oliveira Lacerda</strong> (Matrícula: 202511240020) — Trabalhou na Estrutura (HTML) junto com o Victor e cuidou da Documentação.</div>
      </div>
      <div style="margin-top: 10px; font-size: 7.5pt; color: #64748b; border-top: 1px dashed #cbd5e1; padding-top: 6px;">
        * Nota: Projeto concebido e desenvolvido pelos 5 discentes autores acima. Os demais nomes cadastrados no sistema foram extraídos da lista oficial de estudantes do SUAP (IFBA Eunápolis) para testes práticos de elenco e validação em escala real.
      </div>
    </div>

    <div class="cover-footer">
      Eunápolis - BA<br>2026
    </div>
  </div>

  <!-- ================= FOLHA DE ROSTO ================= -->
  <div class="page" style="padding-top: 30px;">
    <div style="text-align: center;">
      <div class="inst-title">Instituto Federal da Bahia — Campus Eunápolis</div>
      <div class="inst-subtitle">Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas</div>
    </div>

    <div style="text-align: center; margin-top: 100px;">
      <h2 style="border: none; font-size: 15pt;">ESPECIFICAÇÃO TÉCNICA DE REQUISITOS, ARQUITETURA E ENGENHARIA DE SOFTWARE</h2>
      <p style="font-size: 11pt; font-weight: 600; color: #0284c7; margin-top: 6px;">
        Sistema Chico B.E.T (Balanceador de Equipes e Torneios)
      </p>
    </div>

    <div class="rosto-box">
      <strong>Natureza Acadêmica do Documento:</strong><br>
      Trabalho de Especificação Técnica de Software e Documentação Profissional submetido como requisito avaliativo de conclusão da disciplina de <strong>Programação Web</strong>, ministrada pela docente <strong>Profª Ana Cristina Oliveira Linhares</strong>, no 4º semestre do Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS) do Instituto Federal de Educação, Ciência e Tecnologia da Bahia (IFBA) — Campus Eunápolis.
    </div>

    <div style="margin-top: 200px; text-align: center; font-size: 9.5pt; color: #64748b; font-weight: 600;">
      Eunápolis — Bahia<br>2026
    </div>
  </div>

  <!-- ================= SUMÁRIO ================= -->
  <div class="page" style="padding-top: 15px;">
    <h2>Sumário Executivo</h2>
    <div style="margin-top: 15px; font-size: 9pt;">
      <div class="toc-item"><span class="toc-title">1. Introdução e Justificativa</span><span>Pág. 4</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>1.1 Definição do Sistema e Acrônimo B.E.T</span><span>Pág. 4</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>1.2 Contextualização do Problema na Quadra do IFBA</span><span>Pág. 4</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>1.3 Objetivos do Projeto (Geral e Específicos)</span><span>Pág. 4</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>1.4 Público-Alvo e Atores do Sistema</span><span>Pág. 5</span></div>
      
      <div class="toc-item"><span class="toc-title">2. Arquitetura de Software e Tecnologias Adotadas</span><span>Pág. 5</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>2.1 Padrão Arquitetural em Três Camadas (3-Tier)</span><span>Pág. 5</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>2.2 Stack Tecnológico Oficial</span><span>Pág. 6</span></div>

      <div class="toc-item"><span class="toc-title">3. Levantamento e Especificação Rigorosa de Requisitos</span><span>Pág. 6</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>3.1 Requisitos Funcionais (RF01 a RF12)</span><span>Pág. 6</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>3.2 Requisitos Não Funcionais (RNF01 a RNF07)</span><span>Pág. 8</span></div>

      <div class="toc-item"><span class="toc-title">4. Modelagem e Estruturação de Banco de Dados Relacional (SQL)</span><span>Pág. 9</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>4.1 Modelo Conceitual e Entidade-Relacionamento (MER/DER)</span><span>Pág. 9</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>4.2 Modelo Lógico e Dicionário de Dados das 6 Tabelas</span><span>Pág. 9</span></div>

      <div class="toc-item"><span class="toc-title">5. Lógica de Negócio e Algoritmos do Sorteio Inteligente</span><span>Pág. 11</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>5.1 Algoritmo Snake-Draft com Otimização Combinatória 2-Opt Swaps</span><span>Pág. 11</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>5.2 Formação Tática Oficial 1-2-2-1 e Tratamento de Vagas Abertas</span><span>Pág. 12</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>5.3 Tratamento Flexível de Goleiros (Três Modos Operacionais)</span><span>Pág. 13</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>5.4 Motor de Revezamento Individual Justo (Convidado ⇆ Convidado e Fixo)</span><span>Pág. 13</span></div>

      <div class="toc-item"><span class="toc-title">6. Elenco Oficial Integrado da Turma de ADS (35 Integrantes)</span><span>Pág. 14</span></div>

      <div class="toc-item"><span class="toc-title">7. Interface Gráfica e Telas Reais do Sistema (Evidências de Execução)</span><span>Pág. 16</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>7.1 Catálogo de Cartas FUT com Ordenação e Estrelas de Drible</span><span>Pág. 16</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>7.2 Lista de Presença e Painel de Configuração do Baba</span><span>Pág. 16</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>7.3 Prancheta Tática 1-2-2-1 com Slots Ativos e Goleiro Dourado</span><span>Pág. 17</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>7.4 Formação com Elenco Reduzido (Vagas Abertas Tracejadas)</span><span>Pág. 17</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>7.5 Modo Sem Goleiro Fixo (Rodízio Interno no Gol)</span><span>Pág. 18</span></div>
      <div class="toc-item" style="padding-left: 15px;"><span>7.6 Cronograma de Partidas do Rodízio com Detalhamento de Trocas</span><span>Pág. 18</span></div>

      <div class="toc-item"><span class="toc-title">8. Mecanismos de Validação, Segurança e Recuperação Local</span><span>Pág. 19</span></div>
      <div class="toc-item"><span class="toc-title">9. Relatório e Casos de Testes Automatizados (29 Casos de Teste)</span><span>Pág. 20</span></div>
      <div class="toc-item"><span class="toc-title">10. Checklist de Usabilidade e Acessibilidade</span><span>Pág. 21</span></div>
      <div class="toc-item"><span class="toc-title">11. Conclusão da Equipe de Discentes e Trabalhos Futuros</span><span>Pág. 21</span></div>
      <div class="toc-item"><span class="toc-title">12. Referências Bibliográficas</span><span>Pág. 22</span></div>
    </div>
  </div>

  <!-- ================= SEÇÃO 1: INTRODUÇÃO ================= -->
  <div class="page">
    <h2>1. Introdução e Justificativa</h2>

    <h3>1.1 Definição do Sistema e Acrônimo B.E.T</h3>
    <p>
      O sistema denomina-se formalmente <strong>Chico B.E.T</strong>, no qual o acrônimo <strong>B.E.T</strong> significa <strong>Balanceador de Equipes e Torneios</strong> (adotando também, no jargão esportivo e descontraído dos discentes do IFBA, a denominação afetiva de <em>Baba Equilibrado e Tático</em>).
    </p>
    <p>
      Como estudantes de Análise e Desenvolvimento de Sistemas (ADS), identificamos que o momento de integração esportiva dos estudantes na quadra poliesportiva do IFBA Eunápolis sofria constantemente com atrasos, discussões desnecessárias e frustrações causadas por sorteios desiguais. O Chico B.E.T foi idealizado e construído por nós para solucionar definitivamente esses atritos através de engenharia de software aplicada, unindo rigor matemático, modelagem relacional limpa e uma interface moderna e gamificada no padrão das cartas do EA Sports FC.
    </p>

    <h3>1.2 Contextualização do Problema na Quadra do IFBA</h3>
    <p>
      A prática semanal de futebol society/futsal na quadra do campus — tradicionalmente chamada de "baba" na Bahia — enfrentava quatro problemas crônicos bem conhecidos pelos alunos e professores:
    </p>
    <ul>
      <li><strong>Formação de "Panelas" e Desbalanceamento:</strong> A escolha manual sempre deixava os atletas mais fortes juntos, resultando em goleadas previsíveis e desânimo de quem jogava nos outros times;</li>
      <li><strong>O Dilema do Goleiro:</strong> Quase ninguém quer passar a noite inteira agarrando debaixo das traves. Faltava um sistema que gerenciasse o rodízio justo e cíclico do gol ou que alocasse goleiros de fora de maneira organizada;</li>
      <li><strong>Injustiça no Tempo de Banco de Reservas:</strong> Atletas reservas passavam partidas inteiras esquecidos na beira da quadra, sem um critério transparente de quando deveriam entrar e quem deveriam substituir;</li>
      <li><strong>Diferenciação Injusta entre Mensalistas e Convidados:</strong> Em momentos de troca, convidados e mensalistas fixos disputavam quem deveria sair, gerando desentendimentos.</li>
    </ul>

    <h3>1.3 Objetivos do Projeto</h3>
    <div class="callout-blue">
      <div class="callout-title">Objetivo Geral do Projeto:</div>
      Projetar, implementar, testar e implantar uma aplicação web full-stack completa para automação de sorteios de futebol amador, nivelamento matemático de equipes por Overall (OVR), gestão de cartas virtuais com fotos e estatísticas dos discentes do IFBA Eunápolis e controle automatizado de rodízio de partidas e reservas.
    </div>
    <p><strong>Objetivos Específicos:</strong></p>
    <ol>
      <li>Construir uma arquitetura desacoplada em três camadas (Front-end SPA, Back-end REST PHP 8.2 e Banco Relacional MySQL via PDO);</li>
      <li>Separar rigorosamente os Requisitos Funcionais (RF) dos Não Funcionais (RNF);</li>
      <li>Modelar um banco de dados relacional normalizado na 3ª Forma Normal (3FN), com integridade referencial e suporte completo a transações ACID;</li>
      <li>Desenvolver o algoritmo combinatório 2-Opt Swaps para garantir que a diferença de OVR entre equipes seja inferior a 0.5 ponto;</li>
      <li>Implementar a prancheta tática oficial 1-2-2-1 da quadra do campus, com suporte visual a vagas abertas tracejadas quando há desfalques;</li>
      <li>Criar uma bateria de testes automatizados para validar regras de negócio, endpoints e persistência SQL.</li>
    </ol>

    <h3>1.4 Público-Alvo e Atores do Sistema</h3>
    <table>
      <thead>
        <tr><th>Ator</th><th>Perfil de Acesso</th><th>Responsabilidades e Casos de Uso</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Organizador / Administrador</strong></td>
          <td>Perfil com privilégios elevados (<code>admin</code>) autenticado via Bcrypt.</td>
          <td>Acessar o sistema com login e senha, cadastrar/editar atletas, marcar a lista de presença semanal, configurar o modo de goleiro, acionar o algoritmo de sorteio, gerar o cronograma e salvar a sessão no MySQL.</td>
        </tr>
        <tr>
          <td><strong>Discente / Atleta do Baba</strong></td>
          <td>Perfil padrão / Consulta pública no ambiente acadêmico.</td>
          <td>Visualizar suas estatísticas na Carta FUT, acompanhar suas fintas e pé preferido, consultar sua equipe e verificar a escala de rodízio de reservas.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- ================= SEÇÃO 2: ARQUITETURA ================= -->
  <div class="page">
    <h2>2. Arquitetura de Software e Tecnologias Adotadas</h2>

    <h3>2.1 Padrão Arquitetural em Três Camadas (3-Tier)</h3>
    <p>
      Para atender às exigências da docente Profª Ana Cristina e assegurar modularidade, segurança e facilidade de manutenção, adotamos a clássica arquitetura em três camadas (3-Tier):
    </p>

    <div class="callout">
      <div class="callout-title">Camada 1: Apresentação (Frontend SPA)</div>
      Desenvolvida em HTML5 semântico, CSS3 modular (6 arquivos especializados: variáveis, layout base, componentes, cartas FUT, prancheta tática e responsividade) e JavaScript Vanilla puro (ES6+). Funciona como uma Single Page Application (SPA), garantindo transições instantâneas entre abas sem recarregamento de página.
    </div>

    <div class="callout-blue">
      <div class="callout-title">Camada 2: Domínio e Serviços (Core Engine & Backend PHP 8.2)</div>
      Compreende o motor matemático de sorteio (<code>sorteio.js</code>), os controladores RESTful em PHP (<code>api/auth.php</code>, <code>api/jogadores.php</code>, <code>api/baba.php</code>) e a camada de abstração de dados PDO Singleton (<code>api/db.php</code>). Processa as regras de negócio, criptografa senhas com algoritmo Bcrypt e valida os dados de entrada.
    </div>

    <div class="callout">
      <div class="callout-title">Camada 3: Persistência de Dados (MySQL Relacional na Porta 3306)</div>
      Banco de dados relacional <code>chico_bet</code> hospedado no MySQL, composto por 6 tabelas normalizadas com chaves primárias, chaves estrangeiras com integridade referencial (<code>CASCADE</code>), índices de performance e tabela dedicada para trilha de auditoria e segurança (<code>logs_seguranca</code>).
    </div>

    <h3>2.2 Stack Tecnológico Oficial</h3>
    <table>
      <thead>
        <tr><th>Tecnologia</th><th>Versão</th><th>Função no Projeto</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>PHP</strong></td><td>8.2+</td><td>Back-end RESTful, endpoints JSON, hash Bcrypt e driver PDO nativo.</td></tr>
        <tr><td><strong>MySQL</strong></td><td>8.0 / MariaDB</td><td>Banco de dados relacional, tabelas InnoDB, integridade referencial e auditoria.</td></tr>
        <tr><td><strong>JavaScript</strong></td><td>ES6+ (Vanilla)</td><td>Lógica do sorteio combinatório 2-Opt, controle de interface SPA e requisições Fetch.</td></tr>
        <tr><td><strong>HTML5 / CSS3</strong></td><td>W3C Standards</td><td>Estrutura semântica, CSS Modular com tokens de design e responsividade mobile-first.</td></tr>
        <tr><td><strong>Node.js</strong></td><td>v20+ (LTS)</td><td>Ambiente de execução das baterias de testes automatizados do algoritmo via CLI.</td></tr>
      </tbody>
    </table>
  </div>

  <!-- ================= SEÇÃO 3: REQUISITOS ================= -->
  <div class="page">
    <h2>3. Levantamento e Especificação Rigorosa de Requisitos</h2>
    <p>
      Atendendo pontualmente ao feedback da docente avaliadora, segregamos os requisitos com rigor formal da Engenharia de Software entre o que o sistema faz (Requisitos Funcionais) e as restrições de qualidade, desempenho e segurança impostas à solução (Requisitos Não Funcionais).
    </p>

    <h3>3.1 Requisitos Funcionais (RF)</h3>
    <table>
      <thead>
        <tr><th>ID</th><th>Título do Requisito</th><th>Descrição Funcional e Regras de Negócio</th><th>Métrica de Aceitação</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><span class="badge-status badge-rf">RF01</span></td>
          <td><strong>Autenticação Segura</strong></td>
          <td>Permitir cadastro de conta, login com e-mail/senha validados via hash Bcrypt e manutenção de sessão segura com flag HttpOnly.</td>
          <td>Bloquear senhas incorretas e impedir injeção de scripts no cookie.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF02</span></td>
          <td><strong>Recuperação Local de Senha</strong></td>
          <td>Disponibilizar fluxo de redefinição de credenciais gerando código criptográfico de 6 dígitos exibido na tela no ambiente de testes local.</td>
          <td>Validar código com expiração de 15 min e gravar novo hash Bcrypt.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF03</span></td>
          <td><strong>CRUD de Atletas do Elenco</strong></td>
          <td>Permitir cadastrar, listar, atualizar dados técnicos (stats, perna, posições) e excluir atletas com confirmação prévia em modal esportivo.</td>
          <td>Refletir operações instantaneamente no banco MySQL e no DOM.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF04</span></td>
          <td><strong>Cálculo Ponderado de Overall (OVR)</strong></td>
          <td>Calcular o OVR de 1 a 99 a partir dos 6 atributos técnicos (RIT, FIN, PAS, DRI, DEF, FIS) com pesos estatísticos variados por posição.</td>
          <td>Goleiros priorizam DEF/FIS; atacantes priorizam FIN/RIT/DRI.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF05</span></td>
          <td><strong>Catálogo Gamificado FUT</strong></td>
          <td>Exibir as cartas no visual clássico do EA Sports FC, com bandeiras, foto real ou iniciais douradas, badges de perna e tier da carta.</td>
          <td>Cartas OVR &ge; 75 Douradas; 65-74 Prata; &lt; 65 Bronze.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF06</span></td>
          <td><strong>Ordenação por Maior OVR e Filtros</strong></td>
          <td>Abrir o catálogo ordenado por padrão pelo maior Overall e permitir reordenar por Menor OVR, Nome A-Z, Fintas/Drible e Posição.</td>
          <td>Profª Cris (99/85), Victor (81) e Bento (81) no topo do catálogo.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF07</span></td>
          <td><strong>Estrelas Dinâmicas de Fintas</strong></td>
          <td>Calcular as estrelas de drible (1★ a 5★) no rodapé de cada carta a partir do atributo técnico DRI (Drible), com tooltips explicativos.</td>
          <td>DRI &ge; 85 &rarr; 5★; &ge; 75 &rarr; 4★; &ge; 60 &rarr; 3★; &ge; 45 &rarr; 2★; &lt; 45 &rarr; 1★.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF08</span></td>
          <td><strong>Sorteio Combinatório Inteligente</strong></td>
          <td>Formar 2 a 5 equipes niveladas através de distribuição Snake-Draft seguida por 600 iterações do algoritmo combinatório 2-Opt Swaps.</td>
          <td>Diferença de OVR entre o time mais forte e o mais fraco &lt; 0.5 ponto.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF09</span></td>
          <td><strong>Formação Tática Estrita 1-2-2-1</strong></td>
          <td>Dispor os atletas em campo estritamente no esquema oficial: 1 GOL, 2 ZAG (esquerdo/direito), 2 ALA (esquerdo/direito) e 1 ATA.</td>
          <td>Eliminar posições inexistentes na quadra do IFBA Eunápolis.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF10</span></td>
          <td><strong>Vagas Abertas Tracejadas</strong></td>
          <td>Quando uma equipe joga com menos de 6 atletas, manter os 6 slots fixos desenhando círculo tracejado elegante com rótulo 'Vago ALA/ZAG'.</td>
          <td>Campo visualmente intacto mesmo com desfalques de atletas.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF11</span></td>
          <td><strong>Três Modos de Goleiro</strong></td>
          <td>Permitir selecionar: 1) Com goleiro fixo; 2) Sem goleiro fixo com rodízio cíclico interno na equipe; 3) Goleiro convidado externo.</td>
          <td>Alocar goleiros reais ou rodar ciclicamente entre atletas de linha.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rf">RF12</span></td>
          <td><strong>Motor de Revezamento de Atletas</strong></td>
          <td>Gerar cronograma de confrontos com trocas planejadas: convidado no banco reveza com convidado em quadra; caso não haja, reveza com fixo.</td>
          <td>Contadores individuais garantem descanso e tempo justo de jogo.</td>
        </tr>
      </tbody>
    </table>

    <h3>3.2 Requisitos Não Funcionais (RNF)</h3>
    <table>
      <thead>
        <tr><th>ID</th><th>Categoria</th><th>Descrição do Requisito Não Funcional</th><th>Critério / Métrica de Aceitação</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><span class="badge-status badge-rnf">RNF01</span></td>
          <td><strong>Arquitetura de Software</strong></td>
          <td>Estruturação estrita em 3 camadas (Apresentação SPA, Serviços PHP e Banco Relacional MySQL).</td>
          <td>Camadas 100% desacopladas; consumo exclusivo via endpoints JSON.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rnf">RNF02</span></td>
          <td><strong>Desempenho e Tempo de Resposta</strong></td>
          <td>O processamento das 600 iterações do algoritmo 2-Opt de balanceamento deve ser imperceptível ao usuário.</td>
          <td>Tempo total de execução do sorteio &lt; 100 milissegundos.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rnf">RNF03</span></td>
          <td><strong>Segurança da Informação</strong></td>
          <td>Proteção ativa contra ataques de SQL Injection, Cross-Site Scripting (XSS) e adulteração de credenciais.</td>
          <td>Prepared Statements sem emulação PDO e senhas em hashes Bcrypt de 60 chars.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rnf">RNF04</span></td>
          <td><strong>Usabilidade e Estética</strong></td>
          <td>Interface esportiva e moderna inspirada no EA Sports FC / FUTBIN, com feedback visual amigável.</td>
          <td>Nenhum alerta nativo intrusivo (<code>alert</code>); uso de toasts e modais.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rnf">RNF05</span></td>
          <td><strong>Responsividade Multiplataforma</strong></td>
          <td>Layout adaptável a smartphones (360px de largura) até telas de desktop Full HD (1920x1080).</td>
          <td>Design fluido utilizando CSS Flexbox, Grid e Media Queries limpas.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rnf">RNF06</span></td>
          <td><strong>Portabilidade de Instalação</strong></td>
          <td>Possibilidade de clonar o repositório Git e inicializar a aplicação com 1 comando em qualquer SO.</td>
          <td>Script <code>php api/setup_db.php</code> cria tabelas e migra elenco automaticamente.</td>
        </tr>
        <tr>
          <td><span class="badge-status badge-rnf">RNF07</span></td>
          <td><strong>Controle Semântico de Emojis</strong></td>
          <td>Eliminação de emojis informais no documento e interface, preservando apenas a luva (🧤) para goleiros.</td>
          <td>Uso de badges SVG e ícones CSS sem poluição visual.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- ================= SEÇÃO 4: BANCO DE DADOS ================= -->
  <div class="page">
    <h2>4. Modelagem e Estruturação de Banco de Dados Relacional (SQL)</h2>

    <h3>4.1 Modelo Conceitual e Entidade-Relacionamento (MER/DER)</h3>
    <p>
      O modelo relacional do Chico B.E.T foi projetado para assegurar consistência transacional e integridade referencial. Uma sessão de <code>babas</code> contém vários <code>baba_times</code>, que por sua vez disputam múltiplos confrontos registrados em <code>baba_partidas</code>. O elenco global reside na tabela <code>jogadores</code>, e acessos e incidentes são auditados em <code>logs_seguranca</code>.
    </p>

    <div class="callout-blue">
      <strong>Relacionamentos Principais do Modelo:</strong><br>
      • <code>usuarios (1) &rarr; (N) babas</code>: Um organizador autenticado pode gerenciar e salvar múltiplas sessões de baba.<br>
      • <code>babas (1) &rarr; (N) baba_times</code>: Cada sessão de baba é composta por 2 a 5 equipes sorteadas (chave estrangeira com ON DELETE CASCADE).<br>
      • <code>babas (1) &rarr; (N) baba_partidas</code>: A sessão gera uma grade sequencial de partidas com confrontos entre os times.<br>
      • <code>usuarios (1) &rarr; (N) logs_seguranca</code>: Todas as tentativas de autenticação e trocas de senha são registradas para auditoria com IP.
    </div>

    <h3>4.2 Modelo Lógico e Dicionário de Dados das 6 Tabelas</h3>

    <h4>Tabela 1: `usuarios` (Contas, Níveis de Acesso e Tokens de Recuperação)</h4>
    <table>
      <thead>
        <tr><th>Campo</th><th>Tipo de Dado</th><th>Chave / Nulo</th><th>Descrição e Regras de Negócio</th></tr>
      </thead>
      <tbody>
        <tr><td><code>id</code></td><td>INT AUTO_INCREMENT</td><td>PK / NOT NULL</td><td>Identificador único do usuário no sistema.</td></tr>
        <tr><td><code>nome</code></td><td>VARCHAR(100)</td><td>NOT NULL</td><td>Nome completo do discente ou docente.</td></tr>
        <tr><td><code>email</code></td><td>VARCHAR(120)</td><td>UNIQUE / NOT NULL</td><td>E-mail institucional ou pessoal utilizado como login.</td></tr>
        <tr><td><code>senha</code></td><td>VARCHAR(255)</td><td>NOT NULL</td><td>Hash criptográfico unidirecional Bcrypt (custo padrão 10).</td></tr>
        <tr><td><code>nivel</code></td><td>ENUM('admin', 'organizador')</td><td>NOT NULL</td><td>Nível de permissões administrativas no sistema.</td></tr>
        <tr><td><code>codigo_recuperacao</code></td><td>VARCHAR(10)</td><td>NULL</td><td>Código numérico de 6 dígitos para redefinição local.</td></tr>
        <tr><td><code>codigo_expira_em</code></td><td>DATETIME</td><td>NULL</td><td>Data e hora limite de validade do código (15 minutos).</td></tr>
      </tbody>
    </table>

    <h4>Tabela 2: `jogadores` (Elenco Oficial, Atributos FUT e Estatísticas)</h4>
    <table>
      <thead>
        <tr><th>Campo</th><th>Tipo de Dado</th><th>Chave / Nulo</th><th>Descrição e Regras de Negócio</th></tr>
      </thead>
      <tbody>
        <tr><td><code>id</code></td><td>VARCHAR(50)</td><td>PK / NOT NULL</td><td>Identificador textual semântico (ex.: <code>j_victor</code>, <code>j_paulo</code>).</td></tr>
        <tr><td><code>nome</code></td><td>VARCHAR(100)</td><td>NOT NULL</td><td>Nome oficial de matrícula do integrante do IFBA.</td></tr>
        <tr><td><code>apelido</code></td><td>VARCHAR(60)</td><td>NOT NULL</td><td>Nome de guerra esportivo exibido na Carta FUT.</td></tr>
        <tr><td><code>posicao</code></td><td>VARCHAR(10)</td><td>NOT NULL</td><td>Posição principal: GOL, ZAG, ALA, MEI ou ATA.</td></tr>
        <tr><td><code>posicao_secundaria</code></td><td>VARCHAR(10)</td><td>NULL</td><td>Segunda opção tática para encaixe na linha ou gol.</td></tr>
        <tr><td><code>perna</code></td><td>VARCHAR(5)</td><td>NOT NULL</td><td>Pé preferido: R (Destro), L (Canhoto) ou LR (Ambidestro).</td></tr>
        <tr><td><code>status</code></td><td>VARCHAR(20)</td><td>NOT NULL</td><td>Vínculo com a pelada: 'mensalista' ou 'convidado'.</td></tr>
        <tr><td><code>foto</code></td><td>MEDIUMTEXT</td><td>NULL</td><td>Caminho relativo do arquivo (<code>fotos/foto_1.jpg</code>) ou base64.</td></tr>
        <tr><td><code>rit, fin, pas, dri, def, fis</code></td><td>INT</td><td>NOT NULL</td><td>Os 6 atributos técnicos individuais do atleta (0 a 99).</td></tr>
        <tr><td><code>ovr</code></td><td>INT</td><td>NOT NULL</td><td>Overall ponderado calculado automaticamente pela posição.</td></tr>
        <tr><td><code>jogos_fora_seguidos</code></td><td>INT</td><td>DEFAULT 0</td><td>Contador de partidas descansando no banco (fila justa).</td></tr>
        <tr><td><code>vezes_no_gol</code></td><td>INT</td><td>DEFAULT 0</td><td>Número de vezes em que o atleta atuou como goleiro.</td></tr>
      </tbody>
    </table>

    <h4>Tabela 3: `babas` (Sessões Principais de Sorteio e Métricas)</h4>
    <table>
      <thead>
        <tr><th>Campo</th><th>Tipo de Dado</th><th>Chave / Nulo</th><th>Descrição</th></tr>
      </thead>
      <tbody>
        <tr><td><code>id</code></td><td>INT AUTO_INCREMENT</td><td>PK / NOT NULL</td><td>Identificador da sessão do baba.</td></tr>
        <tr><td><code>usuario_id</code></td><td>INT</td><td>FK / NOT NULL</td><td>Chave estrangeira referenciando o organizador (<code>usuarios.id</code>).</td></tr>
        <tr><td><code>data_baba</code></td><td>DATE</td><td>NOT NULL</td><td>Data da realização do evento esportivo na quadra.</td></tr>
        <tr><td><code>modo_goleiro</code></td><td>VARCHAR(20)</td><td>NOT NULL</td><td>Modo selecionado: 'com', 'sem-rodizio' ou 'sem-externo'.</td></tr>
        <tr><td><code>diferenca_ovr</code></td><td>DECIMAL(4,2)</td><td>NOT NULL</td><td>Disparidade final de OVR entre a melhor e pior equipe (&lt; 0.50).</td></tr>
      </tbody>
    </table>

    <h4>Tabelas 4, 5 e 6: `baba_times`, `baba_partidas` e `logs_seguranca`</h4>
    <p>
      • <strong>baba_times:</strong> Armazena o nome da equipe (Time A, B, C, D), a média calculada de OVR, a lista estruturada de titulares e reservas em formato JSON e o goleiro designado daquela equipe.<br>
      • <strong>baba_partidas:</strong> Guarda a sequência ordenada de partidas da sessão, os confrontos (time mandante x visitante), o placar dos jogos e o status da partida ('agendada', 'em_andamento', 'encerrada').<br>
      • <strong>logs_seguranca:</strong> Tabela com motor InnoDB para auditoria que registra cada evento de login, falhas de autenticação, redefinição de credenciais, endereço IP do requisitante e user-agent do cliente.
    </p>
  </div>

  <!-- ================= SEÇÃO 5: LOGICA E ALGORITMOS ================= -->
  <div class="page">
    <h2>5. Lógica de Negócio e Algoritmos do Sorteio Inteligente</h2>

    <h3>5.1 Algoritmo Snake-Draft com Otimização Combinatória 2-Opt Swaps</h3>
    <p>
      Para garantir que o sorteio nunca dependa da sorte e elimine as desavenças na quadra, o motor de sorteio foi desenvolvido com base no método <strong>2-Opt Swaps</strong> com fase preliminar de <strong>Snake-Draft (distribuição em serpente)</strong>:
    </p>

    <div class="callout-blue">
      <strong>Etapa 1 — Distribuição em Serpente (Snake-Draft):</strong><br>
      Os atletas presentes são ordenados pelo Overall decrescente. O sistema distribui alternadamente entre os times: na primeira rodada aloca do Time 1 ao Time N; na segunda rodada, inverte o sentido (do Time N ao Time 1). Esse processo cria equipes com base inicial balanceada.
    </div>

    <div class="callout">
      <strong>Etapa 2 — Busca Local e Trocas Combinatórias 2-Opt (600 Iterações):</strong><br>
      Após a distribuição inicial, o algoritmo entra em um loop estocástico de otimização combinatória de 600 rodadas. Em cada rodada, seleciona aleatoriamente dois atletas de linha pertencentes a times diferentes e testa a troca virtual. A troca só é efetivada se ela diminuir a função de custo:
      <pre><code>Custo = (0.60 * ΔOVR_Titulares) + (0.40 * ΔOVR_Total) + Penalidade_Posição</code></pre>
      Onde <code>ΔOVR</code> representa a diferença entre a maior e a menor média de Overall entre todos os times, e <code>Penalidade_Posição</code> pune configurações que deixem zagas ou ataques desprovidos de jogadores da função.
    </div>

    <h3>5.2 Formação Tática Oficial 1-2-2-1 e Tratamento de Vagas Abertas</h3>
    <p>
      A quadra poliesportiva do IFBA Eunápolis possui dimensões adequadas ao futsal 7a0. Por essa razão, a formação oficial fixada na prancheta é estritamente o <strong>1-2-2-1</strong>:
    </p>
    <ul>
      <li><strong>1 Goleiro (GOL):</strong> Posição central na linha de fundo com moldura dourada e identificador 🧤;</li>
      <li><strong>2 Zagueiros (ZAG):</strong> Zagueiro Esquerdo (<code>pos-zag-e</code>) e Zagueiro Direito (<code>pos-zag-d</code>);</li>
      <li><strong>2 Alas (ALA):</strong> Ala Esquerdo (<code>pos-ala-e</code>) e Ala Direito (<code>pos-ala-d</code>), responsáveis pelo corredor lateral;</li>
      <li><strong>1 Centroavante (ATA):</strong> Atacante de referência centralizado na frente (<code>pos-ata</code>).</li>
    </ul>

    <div class="callout">
      <div class="callout-title">Solução de Engenharia para Vagas Abertas:</div>
      Quando o número de atletas confirmados não é múltiplo exato de 6 ou faltam participantes para preencher a formação completa (ex.: 5 atletas em quadra), o sistema <strong>não destrói nem deforma a formação</strong>. Os 6 slots oficiais permanecem no campo tático, e a posição desfalecida é desenhada com um <strong>círculo tracejado elegante</strong> com o texto da posição no centro (ex.: <code>ALA</code>) e a legenda explicativa inferior <code>Vago ALA</code>. Isso garante previsibilidade visual absoluta aos atletas.
    </div>

    <h3>5.3 Tratamento Flexível de Goleiros (Três Modos Operacionais)</h3>
    <table>
      <thead>
        <tr><th>Modo</th><th>Identificador</th><th>Regra de Funcionamento</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Com Goleiro</strong></td>
          <td><code>com</code></td>
          <td>Aloca os goleiros naturais confirmados (Paulo, Ícaro, Abner, Daniel) nas traves de cada equipe. Se faltar goleiro para algum time, ativa fallback inteligente.</td>
        </tr>
        <tr>
          <td><strong>Rodízio Interno</strong></td>
          <td><code>sem-rodizio</code></td>
          <td>Quando não há goleiros fixos suficientes, o gol roda ciclicamente entre todos os atletas de linha da própria equipe, garantindo que ninguém agarre duas vezes antes que todos tenham ido para as traves.</td>
        </tr>
        <tr>
          <td><strong>Goleiro de Fora</strong></td>
          <td><code>sem-externo</code></td>
          <td>Convidados externos voluntários assumem o gol de cada time, permitindo que os 6 discentes do time joguem livres na linha com reservas.</td>
        </tr>
      </tbody>
    </table>

    <h3>5.4 Motor de Revezamento Individual Justo</h3>
    <p>
      O motor de cronograma de partidas implementa uma regra de substituições justa e clara para eliminar atritos na beira da quadra:
    </p>
    <div class="callout-blue">
      <strong>Regra de Ouro do Revezamento:</strong><br>
      <em>"Convidado no banco de reservas reveza prioritariamente com convidado em quadra. Caso não haja outro convidado no time, o revezamento é feito com o mensalista fixo há mais tempo sem descansar."</em>
    </div>
    <p>
      Além disso, o sistema incrementa o contador <code>jogos_fora_seguidos</code> a cada partida que o atleta permanece como reserva, garantindo que ninguém permaneça dois jogos consecutivos no banco.
    </p>
  </div>

  <!-- ================= SEÇÃO 6: ELENCO ================= -->
  <div class="page">
    <h2>6. Elenco Oficial Integrado da Turma de ADS (35 Integrantes)</h2>
    <p>
      O banco de dados do Chico B.E.T já vem pré-carregado com os integrantes da turma de ADS do IFBA Campus Eunápolis, acrescidos da Professora Orientadora Ana Cristina Linhares (com Cartão Especial de Diretoria Técnica OVR 85/99):
    </p>

    <div class="callout-blue">
      <strong>Origem dos Dados e Contexto de Testes:</strong><br>
      A lista de atletas abaixo foi extraída a partir da lista oficial de estudantes do SUAP (IFBA Eunápolis) para permitir testes em escala real do algoritmo combinatório e simulação realista de presença. Os desenvolvedores oficiais do software são os 5 discentes autores (<strong>Paulo Amaral, Victor Hugo, Kauan Bento, Francisco António e Yan Lacerda</strong>), enquanto os demais estudantes compõem a base demonstrativa de dados esportivos.
    </div>

    <table>
      <thead>
        <tr><th>#</th><th>Nome Completo</th><th>Nome na Carta</th><th>Posição</th><th>OVR</th><th>Pé</th><th>Vínculo</th></tr>
      </thead>
      <tbody>
        <tr><td>01</td><td>Ana Cristina Oliveira Linhares</td><td>Profª Cris Linhares</td><td>MEI / ATA</td><td>85</td><td>R</td><td>Docente / Mensalista</td></tr>
        <tr><td>02</td><td>Kauan Bento Cerqueira</td><td>Bento</td><td>ATA / ALA</td><td>81</td><td>L</td><td>Mensalista</td></tr>
        <tr><td>03</td><td>Victor Hugo Santana Sousa</td><td>Victor</td><td>MEI / ALA</td><td>81</td><td>R</td><td>Mensalista</td></tr>
        <tr><td>04</td><td>Paulo César Barreto Amaral</td><td>Capitão Paulo</td><td>GOL / ZAG</td><td>78</td><td>R</td><td>Mensalista</td></tr>
        <tr><td>05</td><td>Francisco Simão Escrita António</td><td>Chico Muralha</td><td>ZAG / MEI</td><td>78</td><td>R</td><td>Mensalista</td></tr>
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
        <tr><td>16</td><td>Alejandro de Lima Costa</td><td>Alejandro Finta</td><td>ALA / MEI</td><td>74</td><td>R</td><td>Mensalista</td></tr>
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
        <tr><td>33</td><td>Daniel da Silva Souza</td><td>Luva de Farmácia</td><td>GOL / ZAG</td><td>58</td><td>R</td><td>Mensalista</td></tr>
        <tr><td>34</td><td>Yan Cristiano Oliveira Lacerda</td><td>Yan Flecha</td><td>ALA / MEI</td><td>55</td><td>LR</td><td>Mensalista</td></tr>
        <tr><td>35</td><td>Isaac Carvalho Paternostro</td><td>Isaac Maestro</td><td>MEI / ATA</td><td>30</td><td>R</td><td>Mensalista</td></tr>
      </tbody>
    </table>
  </div>

  <!-- ================= SEÇÃO 7: TELAS REAIS ================= -->
  <div class="page">
    <h2>7. Interface Gráfica e Telas Reais do Sistema (Evidências de Execução)</h2>
    <p>
      As capturas abaixo foram extraídas diretamente da aplicação em execução no navegador, comprovando a interface esportiva estilo EA Sports FC / FUTBIN, a prancheta tática funcional e a correta aplicação das regras de negócio:
    </p>

    <h3>7.1 Catálogo de Cartas FUT com Ordenação e Estrelas de Drible</h3>
    <div class="figure-card">
      <img src="{img01_b64}" alt="Catálogo de Cartas FUT">
      <div class="figure-caption">Figura 1 – Catálogo de Cartas FUT com ordenação decrescente por maior OVR, estrelas dinâmicas de drible (DRI) e legenda na barra superior.</div>
    </div>

    <h3>7.2 Lista de Presença e Painel de Configuração do Baba</h3>
    <div class="figure-card">
      <img src="{img05_b64}" alt="Setup de Presença e Sorteio">
      <div class="figure-caption">Figura 2 – Tela de seleção de atletas confirmados, configuração da quantidade de equipes e escolha do modo de goleiro.</div>
    </div>
  </div>

  <div class="page">
    <h3>7.3 Prancheta Tática 1-2-2-1 com Slots Ativos e Goleiro Dourado</h3>
    <div class="figure-card">
      <img src="{img02_b64}" alt="Prancheta Tática 1-2-2-1">
      <div class="figure-caption">Figura 3 – Prancheta tática oficial 1-2-2-1 (1 GOL dourado, 2 ZAG, 2 ALA, 1 ATA) desenhada na quadra poliesportiva do IFBA.</div>
    </div>

    <h3>7.4 Formação com Elenco Reduzido (Vagas Abertas Tracejadas)</h3>
    <div class="figure-card">
      <img src="{img03_b64}" alt="Vagas Abertas Tracejadas">
      <div class="figure-caption">Figura 4 – Equipe atuando com 5 atletas: a formação preserva os 6 postos e indica a vaga desocupada com círculo tracejado e etiqueta 'Vago ALA'.</div>
    </div>
  </div>

  <div class="page">
    <h3>7.5 Modo Sem Goleiro Fixo (Rodízio Interno no Gol)</h3>
    <div class="figure-card">
      <img src="{img04_b64}" alt="Modo Rodízio Interno">
      <div class="figure-caption">Figura 5 – Campo tático no modo 'sem-rodizio', com banner oficial de rodízio interno entre os próprios atletas da equipe.</div>
    </div>

    <h3>7.6 Cronograma de Partidas do Rodízio com Detalhamento de Trocas</h3>
    <div class="figure-card">
      <img src="{img06_b64}" alt="Cronograma de Partidas e Revezamento">
      <div class="figure-caption">Figura 6 – Cronograma sequencial de jogos gerado pelo motor de rodízio, exibindo quem joga na quadra, quem descansa no banco e as tags de substituição.</div>
    </div>
  </div>

  <!-- ================= SEÇÃO 8: SEGURANÇA E TESTES ================= -->
  <div class="page">
    <h2>8. Mecanismos de Validação, Segurança e Recuperação Local</h2>
    <p>
      Como futuros engenheiros de software formados pelo IFBA, aplicamos os mais altos padrões de segurança recomendados pela OWASP e pelo manual oficial do PHP:
    </p>
    <ul>
      <li><strong>Proteção Integral contra SQL Injection via Prepared Statements:</strong> Todas as interações com o MySQL utilizam instruções parametrizadas com PDO, com emulação desligada (<code>PDO::ATTR_EMULATE_PREPARES =&gt; false</code>);</li>
      <li><strong>Criptografia Forte com Bcrypt:</strong> As senhas dos usuários nunca são salvas em texto puro. O sistema emprega <code>password_hash($senha, PASSWORD_DEFAULT)</code> gerando hashes seguros de 60 caracteres;</li>
      <li><strong>Controle de Sessão com Cookies HttpOnly:</strong> Impede o acesso indevido aos tokens de autenticação através de scripts maliciosos de terceiros no cliente;</li>
      <li><strong>Trilha de Auditoria em Tempo Real (<code>logs_seguranca</code>):</strong> Registra tentativas de login com sucesso ou falha, e alterações de atletas com data, IP e agente do usuário;</li>
      <li><strong>Recuperação Local de Senha:</strong> Em ambiente de desenvolvimento local (sem servidor SMTP configurado), a API gera um código criptográfico de 6 dígitos via <code>random_int(100000, 999999)</code> e o exibe no painel do usuário para permitir a validação imediata do fluxo de redefinição de conta.</li>
    </ul>

    <h2>9. Relatório e Casos de Testes Automatizados (29 Casos)</h2>
    <p>
      A confiabilidade do Chico B.E.T é respaldada por 3 baterias de testes automatizados com <strong>100% de taxa de aprovação</strong>:
    </p>

    <table>
      <thead>
        <tr><th>Caso</th><th>Módulo / Script</th><th>Entrada / Cenário Testado</th><th>Resultado Esperado</th><th>Status</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>CT01</strong></td><td><code>teste_api.php</code></td><td>Conexão Singleton PDO MySQL</td><td>Conexão ativa e tabelas acessíveis</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT02</strong></td><td><code>teste_api.php</code></td><td>Login com credenciais corretas</td><td>Acesso autorizado (HTTP 200) com sessão</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT03</strong></td><td><code>teste_api.php</code></td><td>Login com senha incorreta</td><td>Acesso negado (HTTP 401) com erro JSON</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT04</strong></td><td><code>teste_api.php</code></td><td>Cadastro com e-mail inválido</td><td>Erro de validação de formato (HTTP 400)</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT05</strong></td><td><code>teste_api.php</code></td><td>Cadastro de e-mail duplicado</td><td>Bloqueio por unicidade relacional (HTTP 400)</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT06</strong></td><td><code>teste_api.php</code></td><td>Submissão com campos vazios</td><td>Exibição de obrigatoriedade de campos</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT07</strong></td><td><code>teste_api.php</code></td><td>Criação de atleta no banco SQL</td><td>Atleta inserido com ID único gerado</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT08</strong></td><td><code>teste_api.php</code></td><td>Consulta de atleta por ID</td><td>Dados íntegros retornados da tabela</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT09</strong></td><td><code>teste_api.php</code></td><td>Atualização de atributos e apelido</td><td>Registro atualizado no MySQL</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT10</strong></td><td><code>teste_api.php</code></td><td>Exclusão física de atleta</td><td>Registro removido com integridade referencial</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT11</strong></td><td><code>teste_api.php</code></td><td>Redefinição de senha com token</td><td>Hash gravado e login autorizado com nova senha</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT12</strong></td><td><code>teste-sorteio.js</code></td><td>Alocação de goleiros de verdade</td><td>1 goleiro fixo alocado por time no modo 'com'</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT13</strong></td><td><code>teste-sorteio.js</code></td><td>Goleiro convidado de fora</td><td>Prioridade absoluta para goleiro externo</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT14</strong></td><td><code>teste-sorteio.js</code></td><td>Modo rodízio no time</td><td>Gol distribuído ciclicamente na equipe</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT15</strong></td><td><code>teste-sorteio.js</code></td><td>Limite de 24 atletas em quadra</td><td>24+ presentes formam 4 times de 6 e reservas</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT16</strong></td><td><code>teste-sorteio.js</code></td><td>Goleiro excedente atuando na linha</td><td>Quem tem posição secundária vai para a linha</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT17</strong></td><td><code>teste-sorteio.js</code></td><td>Rodízio com 4 e 5 equipes</td><td>Nenhum time joga duas partidas seguidas</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT18</strong></td><td><code>teste-sorteio.js</code></td><td>Estresse: 30 sorteios com 28 atletas</td><td>Diferença média máxima &le; 0.29 OVR</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT19</strong></td><td><code>teste-sorteio.js</code></td><td>Revezamento: Convidado ⇆ Convidado</td><td>Convidado no banco reveza com convidado</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
        <tr><td><strong>CT20</strong></td><td><code>teste-sorteio.js</code></td><td>Revezamento: Convidado ⇆ Fixo</td><td>Sem outro convidado, reveza com fixo</td><td><span class="badge-status badge-pass">PASSOU</span></td></tr>
      </tbody>
    </table>
  </div>

  <!-- ================= SEÇÃO 10, 11 e 12: CONCLUSÃO ================= -->
  <div class="page">
    <h2>10. Checklist de Usabilidade e Acessibilidade</h2>
    <ul>
      <li>[x] <strong>Responsividade Total:</strong> Interface plenamente operacional desde telas de 360px até monitores 1080p;</li>
      <li>[x] <strong>Design Tokens Esportivos:</strong> Paleta com verde-gramado, dourado FUT e tema escuro esportivo;</li>
      <li>[x] <strong>Feedback Visual Rápido:</strong> Toasts e modais que nunca congelam o navegador;</li>
      <li>[x] <strong>Zero Emojis Informais:</strong> Uso exclusivo da luva (🧤) como identificador semântico da posição de goleiro;</li>
      <li>[x] <strong>Prevenção de Erros Acidentais:</strong> Modal de confirmação antes de excluir qualquer discente do elenco.</li>
    </ul>

    <h2>11. Conclusão da Equipe de Discentes e Trabalhos Futuros</h2>
    <p>
      O desenvolvimento do <strong>Chico B.E.T</strong> representou para nós, estudantes do 4º semestre de ADS do IFBA Campus Eunápolis, uma oportunidade única de aplicar na prática todos os conceitos aprendidos na disciplina de <strong>Programação Web</strong>, ministrada pela <strong>Profª Ana Cristina Oliveira Linhares</strong>.
    </p>
    <p>
      Todas as orientações recebidas na primeira etapa foram implementadas com rigor: a sigla B.E.T foi claramente conceituada, os Requisitos Funcionais e Não Funcionais foram devidamente segregados, os rascunhos antigos deram lugar a fotos reais da aplicação em funcionamento e o banco de dados relacional foi totalmente conectado através do PDO.
    </p>
    <p><strong>Trabalhos Futuros Planejados:</strong></p>
    <ol>
      <li><strong>Progressive Web App (PWA):</strong> Permitir instalação no smartphone para uso offline na quadra;</li>
      <li><strong>Súmula ao Vivo:</strong> Controle de placar e faltas em tempo real com cronômetro de partida;</li>
      <li><strong>Estatísticas Históricas:</strong> Acúmulo de dados para premiar artilheiro, melhor assistente e melhor goleiro do semestre.</li>
    </ol>

    <h2>12. Referências Bibliográficas</h2>
    <ol>
      <li><strong>PRESSMAN, Roger S.; MAXIM, Bruce R.</strong> <em>Engenharia de Software: Uma Abordagem Profissional.</em> 8. ed. Porto Alegre: AMGH, 2016.</li>
      <li><strong>SOMMERVILLE, Ian.</strong> <em>Engenharia de Software.</em> 10. ed. São Paulo: Pearson Education do Brasil, 2019.</li>
      <li><strong>W3C (World Wide Web Consortium).</strong> <em>HTML5 & CSS3 Web Standards Recommendations.</em> Disponível em: &lt;https://www.w3.org/&gt;.</li>
      <li><strong>PHP GROUP.</strong> <em>PHP 8.2 Documentation & PDO Driver Manual.</em> Disponível em: &lt;https://www.php.net/manual/pt_BR/&gt;.</li>
      <li><strong>ORACLE CORPORATION.</strong> <em>MySQL 8.0 Reference Manual.</em> Disponível em: &lt;https://dev.mysql.com/doc/&gt;.</li>
      <li><strong>EA SPORTS.</strong> <em>EA Sports FC Ultimate Team Chemistry & Ratings System.</em> Electronic Arts Inc., 2024.</li>
    </ol>

    <div style="margin-top: 40px; text-align: center; font-size: 9.5pt; color: #64748b; font-weight: 600;">
      Instituto Federal de Educação, Ciência e Tecnologia da Bahia — Campus Eunápolis<br>
      Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS)<br>
      Eunápolis - BA, Novembro de 2026.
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
