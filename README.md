# Chico B.E.T — Balanceamento Estratégico de Times

<p align="center">
  <img src="docs/logo_ifba_eunapolis.jpg" alt="IFBA Campus Eunápolis" width="110" style="margin-bottom: 10px;"><br>
  <img src="docs/screenshots/02_campo_tatico_1221.png" alt="Chico B.E.T - Campo Tático Oficial 1-2-2-1" width="650" style="border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.5);">
</p>

O **Chico B.E.T** (**B**alanceamento **E**stratégico de **T**imes — carinhosamente apelidado no contexto do futebol amador como *Baba Equilibrado e Tático*) é uma plataforma web full-stack de engenharia de software desenvolvida para automatizar o sorteio matemático por Overall (OVR), gerenciar elencos com cartas gamificadas estilo EA Sports FC / FUTBIN, aplicar a formação tática oficial **1-2-2-1** e organizar a escala de rodízio justo de atletas e goleiros na quadra poliesportiva do **IFBA Campus Eunápolis**.

---

### 🎓 Informações Acadêmicas
- **Instituição:** Instituto Federal de Educação, Ciência e Tecnologia da Bahia (IFBA) — Campus Eunápolis
- **Curso:** Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS) — 4º Semestre
- **Disciplina:** Programação Web
- **Docente Avaliadora:** Profª Ana Cristina Oliveira Linhares
- **Ano Letivo:** 2026

---

## 📌 Links Rápidos do Projeto

- 📕 **Documento Oficial em PDF (Pronto para Entrega/Impressão):** [**docs/ESPECIFICACAO_PROJETO_CHICO_BET.pdf**](docs/ESPECIFICACAO_PROJETO_CHICO_BET.pdf) *(PDF de 1.74 MB formatado no padrão ABNT com Capa Oficial, Logo do IFBA, DER/MER, RF/RNF, Fotos Reais e Testes)*
- 🌐 **Versão Web do Documento Oficial (HTML):** [**docs/documento_oficial_ifba.html**](docs/documento_oficial_ifba.html) *(Versão interativa paginada para impressão)*
- 📄 **Documentação Técnica em Markdown (Etapa 3):** [**DOCUMENTACAO_PROJETO_CHICO_BET.md**](DOCUMENTACAO_PROJETO_CHICO_BET.md) *(580+ linhas com Capa, Folha de Rosto, Sumário, DER/MER, Dicionário de Dados, RF/RNF, Evidências e Referências)*
- 🖥️ **Slides Interativos de Apresentação (HTML):** [**docs/slides.html**](docs/slides.html) *(Apresentação web em tela cheia com F11, atalhos de setas e design esportivo)*
- 🎙️ **Roteiro de Fala dos Slides (Speaker Notes):** [**docs/APRESENTACAO_SLIDES_CHICO_BET.md**](docs/APRESENTACAO_SLIDES_CHICO_BET.md)
- 🗄️ **Script DDL Oficial do Banco de Dados SQL:** [**database.sql**](database.sql)

---

## 🚀 Guia Passo a Passo: Como Copiar e Rodar na Sua Máquina

Siga o passo a passo abaixo para clonar o repositório, subir o banco de dados e rodar o Chico B.E.T localmente em qualquer sistema operacional (**Windows, Linux ou macOS**).

### 1. Pré-requisitos de Software
Certifique-se de ter instalado em sua máquina:
1. **PHP 8.2 ou superior** (com a extensão `pdo_mysql` habilitada no `php.ini`);
2. **Servidor MySQL** (recomendamos o **XAMPP**, WampServer, Laragon ou serviço local na porta 3306);
3. **Git** (para clonar o repositório);
4. **Navegador Web Moderno** (Google Chrome, Microsoft Edge, Firefox, Opera ou Brave);
5. *(Opcional)* **Node.js** (necessário apenas se desejar rodar a suíte CLI de testes de algoritmos).

---

### 2. Passo a Passo de Execução

#### Passo 1: Clonar o Repositório
Abra o seu terminal (Prompt de Comando, PowerShell ou Terminal do Linux/Mac) e execute:
```bash
git clone https://github.com/Victorapenas/chico-bet.git
cd "chico-bet"
```
*(Se você recebeu o projeto em arquivo `.zip`, basta extraí-lo em uma pasta e abrir o terminal dentro do diretório raiz).*

---

#### Passo 2: Iniciar o Servidor MySQL
- Se você utiliza o **XAMPP**: Abra o *XAMPP Control Panel* e clique no botão **Start** ao lado de **MySQL**.
- Verifique se o MySQL está rodando na porta padrão **3306** com usuário `root` (sem senha por padrão).

---

#### Passo 3: Inicializar o Banco de Dados com 1 Comando
Criamos um script automatizado que faz todo o trabalho pesado para você! Execute no terminal:
```bash
php api/setup_db.php
```
**O que este comando faz automaticamente:**
1. Conecta ao MySQL e cria a base de dados relacional `chico_bet`;
2. Cria as **6 tabelas normalizadas** (`usuarios`, `jogadores`, `babas`, `baba_times`, `baba_partidas`, `logs_seguranca`);
3. Cadastra o usuário administrador padrão com hash criptográfico Bcrypt;
4. Migra e cadastra todos os **35 atletas reais** com seus respectivos atributos técnicos, posições e fotos.

---

#### Passo 4: Iniciar o Servidor Web PHP
No mesmo terminal (na raiz do projeto), execute o servidor embutido do PHP:
```bash
php -S 127.0.0.1:8080
```
*(Você verá a mensagem: `PHP 8.x.x Development Server (http://127.0.0.1:8080) started`)*.

---

#### Passo 5: Acessar a Aplicação no Navegador
Abra o seu navegador e acesse a URL:
👉 **[http://127.0.0.1:8080](http://127.0.0.1:8080)** ou **[http://localhost:8080](http://localhost:8080)**

#### 🔑 Credenciais Padrão Pré-Cadastradas:
| Perfil | E-mail de Acesso | Senha Padrão | Nível de Permissão |
|---|---|---|---|
| **Administrador** | `admin@chico.bet` | `admin123` | Acesso total (Gerenciar Atletas, Sorteio, Exclusão) |
| **Usuário Teste** | `teste@chico.bet` | `teste123` | Usuário comum / Consulta |

> 💡 **Recuperação de Senha no Ambiente Local:** Caso esqueça a senha ou deseje testar o fluxo de recuperação, acesse "Esqueci a Senha" e insira o e-mail cadastrado. Como o ambiente é local (sem servidor SMTP configurado), o sistema gera um código criptográfico de 6 dígitos e **exibe na própria tela** para você testar a redefinição imediatamente!

---

### 3. Como Executar as Baterias de Testes Automatizados

O sistema conta com **três suítes de testes automatizados independentes** para validar todas as camadas da aplicação:

1. **Testes do Back-end REST e Banco de Dados MySQL (11 Testes PHP):**
   ```bash
   php teste_api.php
   ```
   *Valida conexão PDO Singleton, autenticação, cadastro, integridade relacional, consultas parametrizadas e exclusões.*

2. **Testes do Fluxo de Autenticação e Recuperação Local (7 Passos PHP):**
   ```bash
   php teste_recuperacao_local.php
   ```
   *Testa cadastro dinâmico, verificação Bcrypt, emissão de código de 6 dígitos no MySQL e redefinição de credenciais.*

3. **Testes do Algoritmo de Sorteio e Regras Táticas (14 Testes Node.js):**
   ```bash
   node teste-sorteio.js
   ```
   *Testa equilíbrio combinatório de OVR, Snake-Draft, 2-Opt Swaps, rodízio de goleiros e limite de 24 atletas.*

4. **Testes do Motor de Revezamento de Jogadores e Convidados:**
   ```bash
   node teste_revezamento_completo.js
   ```
   *Valida o fair play: convidado com convidado, convidado com fixo e rodízio cíclico de traves.*

---

## 📸 Galeria de Telas Reais do Sistema

Todas as telas abaixo foram capturadas diretamente da aplicação em execução no navegador, comprovando a interface moderna e a conformidade técnica com as diretrizes do projeto:

### 1. Catálogo de Cartas FUT com Ordenação e Estrelas de Drible
*Visualização no padrão EA Sports FC / FUTBIN. As cartas abrem ordenadas pelo maior Overall (OVR 85 &rarr; 81 &rarr; 78...), contam com seletor de ordenação e cálculo dinâmico de estrelas de fintas baseado no atributo técnico DRI (Drible).*

<p align="center">
  <img src="docs/screenshots/01_catalogo_cartas_fut.png" alt="Catálogo de Cartas FUT" width="720">
</p>

---

### 2. Prancheta Tática Oficial 1-2-2-1
*Formação oficial da quadra poliesportiva do IFBA Eunápolis: 1 Goleiro com borda dourada reluzente (`.slot-gk`), 2 Zagueiros, 2 Alas e 1 Centroavante de referência.*

<p align="center">
  <img src="docs/screenshots/02_campo_tatico_1221.png" alt="Campo Tático 1-2-2-1" width="550">
</p>

---

### 3. Comportamento com Elenco Reduzido (Vagas Abertas Tracejadas)
*Quando uma equipe joga desfalcada (ex.: 5 jogadores), a formação 1-2-2-1 permanece intacta na prancheta, desenhando círculos tracejados elegantes com a etiqueta da vaga aberta (ex.: `Vago ALA`).*

<p align="center">
  <img src="docs/screenshots/03_campo_vagas_vazias_5jogadores.png" alt="Vagas Abertas Tracejadas" width="550">
</p>

---

### 4. Modo Sem Goleiro Fixo (Rodízio Interno no Gol)
*Quando não há goleiros suficientes na turma, o sistema ativa o rodízio interno: cada atleta de linha assume as traves por uma partida em ciclo justo.*

<p align="center">
  <img src="docs/screenshots/04_campo_modo_rodizio_goleiro.png" alt="Modo Rodízio Interno de Goleiros" width="550">
</p>

---

### 5. Setup de Presença e Configuração do Sorteio
*Painel intuitivo para selecionar atletas confirmados, definir o número de equipes (2 a 5 times), escolher o modo de goleiro e a distribuição de reservas.*

<p align="center">
  <img src="docs/screenshots/05_setup_presenca_sorteio.png" alt="Setup de Presença e Sorteio" width="700">
</p>

---

### 6. Cronograma de Partidas e Revezamento Individual
*Grade de confrontos sequenciais da sessão com cards detalhando quem está na quadra, quem aguarda no banco e as regras automáticas de substituição individual.*

<p align="center">
  <img src="docs/screenshots/06_cronograma_partidas_rodizio.png" alt="Cronograma de Partidas e Revezamento" width="700">
</p>

---

## 🧠 Lógica de Negócio e Algoritmos Inteligentes

### 1. Equilíbrio Combinatório de OVR (Snake-Draft + 2-Opt Swaps)
- **Fase 1 (Snake-Draft):** Os atletas presentes são ordenados pelo Overall e distribuídos de forma alternada (serpente) entre os times (ex.: A &rarr; B &rarr; C &rarr; C &rarr; B &rarr; A);
- **Fase 2 (Busca Local 2-Opt):** O algoritmo realiza até **600 iterações** trocando pares de atletas entre equipes diferentes para minimizar a função de custo:
  $$\text{Custo} = 0.6 \times \Delta\text{OVR}_{\text{titulares}} + 0.4 \times \Delta\text{OVR}_{\text{total}} + \text{Penalidade}_{\text{tática}}$$
- **Resultado:** A diferença média de OVR entre o time mais forte e o mais fraco é **inferior a 0.5 ponto**, eliminando "panelas".

### 2. Formação Tática Estrita 1-2-2-1
- Adequada à quadra de futsal 7a0 do IFBA;
- Distribuição: 1 GOL, 2 ZAG (esquerdo/direito), 2 ALA (esquerdo/direito) e 1 ATA;
- Zero posições inexistentes ou improvisadas.

### 3. Três Modos Operacionais de Goleiro
1. **Com Goleiro (`com`):** Aloca os goleiros fixos da turma (Paulo, Ícaro, Abner e Daniel) debaixo das traves;
2. **Sem Goleiro Fixo / Rodízio Interno (`sem-rodizio`):** Sorteia ciclicamente os atletas de linha para agarrarem uma partida cada;
3. **Goleiro Externo (`sem-externo`):** Convidados externos assumem as traves, permitindo que todos os discentes joguem na linha.

### 4. Motor de Revezamento Individual
- **Regra de Fair Play:** Convidado no banco reveza prioritariamente com convidado em quadra. Caso não haja outro convidado no time, o revezamento é feito com mensalista fixo;
- O sistema mantém contadores individuais de jogos jogados e jogos no banco para garantir tempo de quadra equilibrado.

---

## 🏗️ Arquitetura de Software em Três Camadas (3-Tier)

O sistema foi estruturado seguindo as melhores práticas de desacoplamento, separando claramente Apresentação, Lógica de Negócios/APIs e Banco de Dados Relacional:

```text
chico-bet/
│
├── index.php                          # Ponto de entrada com injeção segura de dados via PDO
├── index.html                         # Interface Única da Aplicação (SPA)
├── database.sql                       # Script DDL oficial para criação do banco de dados MySQL
├── DOCUMENTACAO_PROJETO_CHICO_BET.md  # Especificação Técnica Oficial Completa (Etapa 3)
├── README.md                          # Este guia completo do repositório
│
├── api/                               # Back-end RESTful em PHP 8.2 (Camada de Serviços)
│   ├── db.php                         # Conexão PDO Singleton com MySQL e charset utf8mb4
│   ├── auth.php                       # Autenticação (Login, Registro, Sessão, Hash Bcrypt)
│   ├── jogadores.php                  # CRUD completo de atletas com Prepared Statements
│   ├── baba.php                       # Persistência de sessões de baba, times e confrontos
│   └── setup_db.php                   # Script automatizado de criação do banco e seed de atletas
│
├── css/                               # Arquitetura CSS Modular (Camada de Apresentação)
│   ├── variaveis.css                  # Design tokens (paleta de cores, tipografia, sombras)
│   ├── base.css                       # Reset CSS, estrutura global, cabeçalho e rodapé
│   ├── componentes.css                # Botões, modais, formulários, alertas e badges
│   ├── cartas-fut.css                 # Estilização completa das Cartas estilo FIFA/FUT
│   ├── sorteio.css                    # Prancheta tática 1-2-2-1 e prancheta de confrontos
│   └── responsivo.css                 # Media queries para smartphones, tablets e desktop
│
├── js/                                # Lógica Front-end Modular (JavaScript Vanilla puro)
│   ├── app.js                         # Bootstrap da aplicação e inicialização
│   ├── auth.js                        # Gerenciamento de sessão e login/cadastro no DOM
│   ├── dados.js                       # Definições base de atletas e parâmetros padrão
│   ├── utils.js                       # Funções utilitárias (cálculo de OVR, alertas)
│   ├── navegacao.js                   # Roteamento dinâmico entre abas (SPA)
│   ├── cartas.js                      # Renderização, ordenação por OVR e estrelas de fintas
│   ├── cadastro.js                    # Criação, edição e exclusão de atletas no back-end
│   ├── sorteio-ui.js                  # Interface do campo tático, vagas abertas e rodízio
│   └── sorteio.js                     # Motor matemático (Snake-Draft e 2-Opt Swaps)
│
├── docs/                              # Documentos de Apoio e Evidências
│   ├── screenshots/                   # Capturas reais da aplicação em funcionamento
│   ├── slides.html                    # Aplicação de slides interativos para a apresentação
│   └── APRESENTACAO_SLIDES_CHICO_BET.md # Roteiro de fala para a apresentação dos discentes
│
├── fotos/                             # Imagens e avatares dos atletas
├── teste_api.php                      # Teste automatizado de integração PHP + MySQL
├── teste_recuperacao_local.php        # Teste do fluxo de redefinição de credenciais
├── teste-sorteio.js                   # Bateria de testes do algoritmo combinatório
└── teste_revezamento_completo.js      # Bateria de testes do motor de revezamento justo
```

---

## 👥 Equipe de Desenvolvimento e Contribuições (Resenha FC)

Equipe de discentes autores do 4º Semestre de Análise e Desenvolvimento de Sistemas (IFBA Campus Eunápolis):

| Discente | Matrícula | Papel e Contribuição no Projeto |
|---|---|---|
| **Paulo César Barreto Amaral** | `202411240025` | **Arquiteto da Lógica de Negócio e Algoritmos (JavaScript):** Focou no coração do sistema para o sorteio funcionar redondinho. |
| **Victor Hugo Santana Sousa** | `202511240019` | **Mestre da Estrutura HTML:** Colaboração fortíssima na Lógica JavaScript junto com o Paulo e integração Full-Stack. |
| **Kauan Bento Cerqueira** | `202511240004` | **Mago da Estilização, Design & UI/UX (CSS Modular):** Atuou junto com o Francisco para deixar tudo com cara de FIFA. |
| **Francisco Simão Escrita António** | `202511240033` | **Responsável pela Estilização (CSS):** Junto com o Bento no design visual e responsável pela Documentação do projeto. |
| **Yan Cristiano Oliveira Lacerda** | `202511240020` | **Estrutura (HTML) e Documentação:** Trabalhou na estruturação HTML junto com o Victor e cuidou da Documentação. |

> 📌 **Nota sobre a Base de Dados de Elenco:**  
> A autoria e desenvolvimento do software são de exclusiva responsabilidade dos **5 discentes autores** acima. Os nomes, apelidos e dados dos demais discentes cadastrados no banco de dados e exibidos nas Cartas FUT foram extraídos a partir da lista oficial de estudantes do SUAP (IFBA Eunápolis) para fins de teste de carga, simulação realista de presença e validação do algoritmo combinatório.

---

## 🖥️ Como Apresentar os Slides do Projeto

Criamos uma apresentação web moderna e autônoma embutida diretamente no repositório:
1. Abra o arquivo [`docs/slides.html`](docs/slides.html) em qualquer navegador;
2. Pressione **`F11`** para colocar a apresentação em tela cheia;
3. Navegue entre os 10 slides utilizando:
   - **Seta para Direita (`→`)** ou **Barra de Espaço:** Avançar slide;
   - **Seta para Esquerda (`←`):** Voltar slide;
   - **Tecla `Home` / `End`:** Ir para o primeiro ou último slide.
4. Para saber exatamente o que falar em cada slide durante a apresentação para a Profª Ana Cristina e a turma, consulte o roteiro detalhado em [`docs/APRESENTACAO_SLIDES_CHICO_BET.md`](docs/APRESENTACAO_SLIDES_CHICO_BET.md).

---

## 📄 Licença e Uso

Este projeto foi desenvolvido para fins educacionais como trabalho acadêmico da disciplina de **Programação Web** do curso de ADS do **IFBA Campus Eunápolis**. O código é livre para estudo, testes e utilização pela comunidade acadêmica.
