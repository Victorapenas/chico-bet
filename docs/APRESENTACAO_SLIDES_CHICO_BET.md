# APRESENTAÇÃO OFICIAL DO PROJETO CHICO B.E.T
## INSTITUTO FEDERAL DA BAHIA (IFBA) — CAMPUS EUNÁPOLIS
### CURSO SUPERIOR DE TECNOLOGIA EM ANÁLISE E DESENVOLVIMENTO DE SISTEMAS (ADS) — 4º SEMESTRE
### DISCIPLINA: PROGRAMAÇÃO WEB | DOCENTE: PROFª ANA CRISTINA LINHARES

> 💡 **Dica de Apresentação:** Você pode abrir o arquivo interativo [`docs/slides.html`](slides.html) no navegador para apresentar estes slides em **tela cheia (F11)**, navegando com as **setas do teclado** ou **barra de espaço**!

---

## SLIDE 1 — CAPA INSTITUCIONAL

### ⚽ CHICO B.E.T
#### **B**alanceador de **E**quipes e **T**orneios
*Solução Full-Stack para Gestão de Elenco, Cartas Estilo FUT e Sorteio Tático Inteligente 1-2-2-1*

**Equipe de Discentes (Turma ADS - 4º Semestre):**
- **Victor Hugo Santana Sousa** (Líder Técnico & Full-Stack)
- **Paulo César Barreto Amaral** (Lógica de Goleiros & Fila de Espera)
- **Kauan Bento Cerqueira** (Design UI/UX & Prancheta Tática 1-2-2-1)
- **Francisco Simão Escrita António** (Revezamento Individual & CSS Modular)
- **Yan Cristiano Oliveira Lacerda** (Interatividade DOM & WhatsApp)
- **Ana Beatriz de Andrade Casiano** (API RESTful PHP & Modelagem SQL)
- **Daniele Soares de Araujo** (Persistência & Validações Back-end)
- **Lucas de Oliveira Figueiredo** (Segurança, Sessões & Bcrypt)
- **Luís Roberto Barbosa Braga Almeida** (Catálogo de Cartas FUT & Componentes)
- **Ellen Cristina Ferreira Bispo** (Feedback Visual & Modais de Confirmação)

**Docente Avaliadora:** Profª Ana Cristina Oliveira Linhares  
*Eunápolis - BA, 2026*

> 🎙️ **O que falar neste slide:**  
> *"Boa noite, professora Cris e colegas de turma! Hoje nossa equipe tem o prazer de apresentar o Chico B.E.T — sigla para Balanceador de Equipes e Torneios. Esse projeto nasceu de uma dor real nossa na quadra poliesportiva do IFBA: organizar o baba de forma rápida, justa, profissional e com a nossa resenha característica."*

---

## SLIDE 2 — O PROBLEMA E CONTEXTUALIZAÇÃO

### As Dores Tradicionais da Pelada ("O Baba Amador")

1. **Desbalanceamento Técnico ("Panelas"):**
   - Escolha manual e subjetiva que concentra os melhores em um único time;
   - Partidas desiguais, goleadas previsíveis e desmotivação dos atletas.

2. **A Crise dos Goleiros Debaixo das Traves:**
   - Quase ninguém quer passar a sessão inteira no gol;
   - Falta de critérios objetivos para saber quem agarra e quando deve rodar.

3. **Injustiça no Tempo de Quadra:**
   - Reservas esquecidos no banco sem critérios claros de substituição;
   - Conflitos entre mensalistas fixos e convidados.

4. **Ausência de Métricas e Registro Histórico:**
   - Nenhuma ferramenta gamificada para registrar os atributos dos discentes.

> 🎙️ **O que falar neste slide:**  
> *"Todo mundo aqui já viveu a frustração de chegar na quadra do IFBA e perder 20 minutos só decidindo quem joga com quem, para no final um time ficar fortíssimo e o outro desequilibrado. Além disso, o goleiro é sempre uma dor de cabeça. O Chico B.E.T foi desenhado para eliminar todas essas dores por meio de software e matemática."*

---

## SLIDE 3 — ARQUITETURA EM TRÊS CAMADAS (3-TIER)

### Engenharia de Software Moderna, Desacoplada e Segura

- **1. Camada de Apresentação (Frontend SPA):**
  - HTML5 Semântico + CSS3 Modular (6 folhas de estilo especializadas);
  - JavaScript Vanilla puro sem frameworks pesados, garantindo carregamento ultrarrápido;
  - Campo tático dinâmico 1-2-2-1 e cartas inspiradas no padrão EA Sports FC.

- **2. Camada de Serviços & APIs (Backend PHP 8.2):**
  - Controladores RESTful em JSON (`api/auth.php`, `api/jogadores.php`, `api/baba.php`);
  - Conexão segura via driver PDO com padrão Singleton (`api/db.php`);
  - Proteção integral contra SQL Injection com prepared statements sem emulação.

- **3. Camada de Dados (MySQL Relacional na Porta 3306):**
  - Banco de dados normalizado `chico_bet` com 6 tabelas relacionais (ACID):
    - `usuarios` (Contas com senha Bcrypt e tokens);
    - `jogadores` (Elenco com atributos FUT e estatísticas);
    - `babas` (Sessões mestras com métricas de OVR);
    - `baba_times` (Composição de titulares e reservas em JSON);
    - `baba_partidas` (Cronograma de confrontos do rodízio);
    - `logs_seguranca` (Trilha de auditoria em tempo real com IP e data).

> 🎙️ **O que falar neste slide:**  
> *"Seguindo as orientações da professora Cris, estruturamos o projeto na clássica arquitetura em 3 camadas: o frontend SPA em JavaScript Vanilla consome APIs RESTful em PHP 8.2, que se comunicam através do PDO com um banco de dados relacional MySQL normalizado. Não há senhas em texto puro — utilizamos Bcrypt — e 100% das queries utilizam Prepared Statements blindados contra SQL Injection."*

---

## SLIDE 4 — CATÁLOGO OFICIAL DE CARTAS FUT

### Gamificação do Elenco: Padrão EA Sports FC / FUTBIN

- **35 Integrantes Cadastrados:** 34 discentes do 4º semestre de ADS + Profª Cris Linhares (Cartão Especial de Diretoria Técnica).
- **🏆 Ordenação Inteligente por Maior OVR (Padrão FUT):**
  - As cartas abrem organizadas do maior Overall (`OVR 85` &rarr; `81` &rarr; `78` ...) até o menor;
  - Seletor interativo com opções: Menor OVR, Nome (A - Z), Nome (Z - A), Fintas/Drible e Posição Tática.
- **★ Significado Real das Estrelas (Fintas/Drible):**
  - Não é um número fixo: as estrelas de 1★ a 5★ são calculadas dinamicamente com base no atributo **DRI** (Drible) de cada atleta;
  - Tooltips explicativos na tela (ex.: `5★ Fintas` para Profª Cris e Victor, `4★` para Bento e JV, `2★` para goleiros).
- **Badges Semânticos:** Perna dominante (L, R ou LR), cidade de origem, bandeira de nacionalidade (Brasil e Angola) e escudo oficial do IFBA.

> 🎙️ **O que falar neste slide:**  
> *"Aqui está o nosso Catálogo de Cartas. Atendendo aos feedbacks da banca, as cartas agora são ordenadas por padrão pelo maior Overall, e as estrelas do rodapé agora têm um significado real e técnico: elas representam o nível de drible e fintas de 1 a 5 estrelas, calculado diretamente pelo atributo DRI de cada aluno!"*

---

## SLIDE 5 — O MOTOR DE SORTEIO MATEMÁTICO

### Como o Algoritmo Nivele as Equipes em Menos de 100ms

1. **Distribuição em Serpente (*Snake-Draft*):**
   - Os jogadores são ordenados por Overall e distribuídos alternadamente entre os times:
     - Rodada 1: Time A &rarr; Time B &rarr; Time C &rarr; Time D
     - Rodada 2: Time D &rarr; Time C &rarr; Time B &rarr; Time A
   - Isso garante um ponto de partida estatisticamente equilibrado.

2. **Otimização Combinatória Local 2-Opt (600 Iterações):**
   - O algoritmo sorteia pares de atletas entre equipes diferentes e testa se a troca diminui a disparidade;
   - Avalia uma função de custo multiobjetivo:
     $$\text{Custo} = 0.6 \times \Delta\text{OVR}_{\text{titulares}} + 0.4 \times \Delta\text{OVR}_{\text{total}} + \text{Penalidade}_{\text{tática}}$$
   - Garante que a diferença entre o time mais forte e o mais fraco seja **inferior a 0.5 ponto de OVR**.

3. **Alocação Balanceada de Reservas:**
   - Os excedentes são distribuídos equilibrando a quantidade de reservas e o OVR médio total de cada time.

> 🎙️ **O que falar neste slide:**  
> *"O nosso sorteio não é um simples `Math.random()`. Nós implementamos um algoritmo combinatório sério: primeiro fazemos um Snake-Draft e depois rodamos 600 iterações do algoritmo 2-Opt de busca local. O resultado é que os times ficam com médias quase idênticas, eliminando qualquer possibilidade de panelinha."*

---

## SLIDE 6 — PRANCHETA TÁTICA OFICIAL 1-2-2-1

### A Formação Estrita da Quadra Poliesportiva do IFBA

- **1 Goleiro (GOL):** Slot inferior centralizado, com borda dourada reluzente (`.slot-gk`) e badge `GOL`.
- **2 Zagueiros (ZAG):** `pos-zag-e` (esquerdo) e `pos-zag-d` (direito), com prioridade para canhotos no lado esquerdo.
- **2 Alas (ALA):** `pos-ala-e` e `pos-ala-d`, responsáveis pela velocidade nas beiradas (ocupados por alas, meias ou pontas).
- **1 Centroavante (ATA):** `pos-ata` centralizado no comando ofensivo de ataque.
- **Zero Posições Inexistentes:** O sistema não utiliza posições alheias ao futsal na quadra (como meias centrais isolados); alas e atacantes ocupam seus postos corretos.

> 🎙️ **O que falar neste slide:**  
> *"No futsal 7a0 da nossa quadra, não existe invenção tática. A formação clássica e oficial é o 1-2-2-1: um goleiro, dois zagueiros, dois alas bem abertos e um centroavante de referência. O sistema respeita essa formação tática em 100% dos sorteios."*

---

## SLIDE 7 — SOLUÇÃO PARA TIMES REDUZIDOS: VAGAS ABERTAS

### Engenharia Visual: O Campo Nunca Fica Mutilado

- **O Desafio:** Quando há poucos atletas presentes (ex.: 9 atletas para 2 times, gerando 1 time com 5 atletas e 1 time com 4 atletas), o que acontece com a formação?
- **A Solução:**
  - O campo **mantém os 6 slots fixos da formação 1-2-2-1**;
  - As posições que não têm atleta alocado são desenhadas como **círculos tracejados elegantes de vaga aberta** (`.slot-photo.empty`);
  - No centro do círculo aparece a posição desocupada (ex.: `ALA`) e abaixo a etiqueta `Vago ALA`.
- **Resultado Prático:**
  - Time com 5 atletas: exibe GOL, 2 ZAG, 1 ALA, 1 ATA e **1 vaga vazia tracejada**;
  - Time com 4 atletas: exibe GOL, 2 ZAG, 1 ATA e **2 vagas vazias tracejadas** nas duas alas.

> 🎙️ **O que falar neste slide:**  
> *"Um ponto crítico que corrigimos foi o comportamento quando o baba tem poucos atletas: em vez de sumir com posições da tela deixando buracos confusos, o sistema preserva os 6 postos da formação 1-2-2-1 e marca visualmente com linhas tracejadas onde está a vaga aberta. Isso dá clareza imediata para os jogadores verem onde o time está desfalcado."*

---

## SLIDE 8 — REVEZAMENTO INDIVIDUAL E MODOS DE GOLEIRO

### Fair Play Total: Todos Jogam e Ninguém Fica Preso no Gol

- **Regra de Ouro do Revezamento de Atletas:**
  > *"Convidado no banco reveza prioritariamente com convidado em quadra. Se não houver outro convidado, reveza com o mensalista fixo."*
- **3 Modalidades de Goleiro:**
  1. **Com Goleiro Fixo (`com`):** Aloca os goleiros de ofício da turma (Paulo, Ícaro, Abner e Daniel) nas traves de cada equipe.
  2. **Sem Goleiro Fixo (`sem-rodizio`):** O gol roda ciclicamente entre todos os jogadores de linha do próprio time a cada nova partida.
  3. **Goleiro Externo (`sem-externo`):** Convidados externos assumem as traves, deixando todos os alunos livres na linha.
- **Cronograma de Partidas:** Gera a tabela completa com quadra, banco e tags de substituição para cada jogo.

> 🎙️ **O que falar neste slide:**  
> *"Para resolver de vez as brigas de quem sai e quem entra, criamos a escala de revezamento automático: o sistema programa as trocas jogo a jogo e respeita a hierarquia do baba: convidado troca com convidado; se não tiver, troca com fixo. E no gol, o usuário pode escolher se quer goleiro fixo, rodízio interno ou goleiro de fora."*

---

## SLIDE 9 — RELATÓRIO DE TESTES AUTOMATIZADOS (100% OK)

### Qualidade de Software Comprovada por 42 Testes

- **14 / 14 Testes no Motor de Sorteio (`teste-sorteio.js`):**
  - Goleiros naturais, limite de 24 atletas, rodízio sem repetição de times, estresse com 30 sorteios aleatórios e regras de troca individual.
- **11 / 11 Testes na API REST e Banco MySQL (`teste_api.php`):**
  - Conexão PDO, login correto/incorreto, validação de campos vazios, CRUD de atletas e exclusão com integridade.
- **7 / 7 Passos do Fluxo de Autenticação Local (`teste_recuperacao_local.php`):**
  - Registro de conta, login inicial, código de 6 dígitos gerado e exibido na tela local, bloqueio com código errado e redefinição com hash Bcrypt.
- **Estresse com 35 Atletas Reais:** 100% de conformidade com todos os dados reais dos discentes.

> 🎙️ **O que falar neste slide:**  
> *"Não deixamos a qualidade para o acaso: construímos três baterias completas de testes automatizados. O motor de sorteio passa em 14 de 14 testes no Node.js; a API e o banco passam em 11 de 11 testes em PHP; e a recuperação de senha foi testada em 7 passos sequenciais com 100% de sucesso."*

---

## SLIDE 10 — CONCLUSÃO E DEMONSTRAÇÃO AO VIVO

### O Chico B.E.T Está no Ar!

- **Projeto Full-Stack Completo:** Frontend SPA + Backend RESTful PHP 8.2 + MySQL Relacional.
- **Documentação de Engenharia:** Documento acadêmico de 580+ linhas no padrão ABNT com DER, MER, requisitos RF/RNF e evidências reais.
- **Pronto para Uso:**
  - **Servidor Local:** `http://127.0.0.1:8080/`
  - **Usuário Administrador:** `admin@chico.bet`
  - **Senha Padrão:** `admin123`

---
**Obrigado a todos! Estamos abertos às perguntas da Profª Ana Cristina Linhares e dos colegas.**
