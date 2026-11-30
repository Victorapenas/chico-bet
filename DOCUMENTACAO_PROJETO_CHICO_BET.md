# INSTITUTO FEDERAL DE EDUCAÇÃO, CIÊNCIA E TECNOLOGIA DA BAHIA (IFBA)
## CAMPUS EUNÁPOLIS
### CURSO SUPERIOR DE TECNOLOGIA EM ANÁLISE E DESENVOLVIMENTO DE SISTEMAS (ADS) — 4º SEMESTRE
### DISCIPLINA: PROGRAMAÇÃO WEB | DOCENTE: PROFª ANA CRISTINA O. LINHARES

---

<br><br><br>

# DOCUMENTO DE ESPECIFICAÇÃO DE PROJETO DE SOFTWARE
## SISTEMA CHICO B.E.T — ETAPA FINAL (VERSÃO 3.0)

<br><br><br>

**DISCENTES / EQUIPE DE DESENVOLVIMENTO:**
- **Victor Hugo Santana Sousa** (Estrutura, Integração Full-Stack & API REST)
- **Paulo Amaral** (Arquitetura da Lógica de Negócio e Algoritmo de Sorteio)
- **Kauan Bento** (Design UI/UX, Estilização e Cartas FUT)
- **Francisco António** (Estilização CSS Modular, Documentação & Modelagem)
- **Yan Lacerda** (Estrutura Semântica, Validações & Documentação)

<br><br>

**Eunápolis - BA**  
**2026**

---

<div style="page-break-after: always;"></div>

# FOLHA DE ROSTO

**INSTITUTO FEDERAL DA BAHIA — CAMPUS EUNÁPOLIS**  
**CURSO DE ANÁLISE E DESENVOLVIMENTO DE SISTEMAS**

**TÍTULO:** Especificação Técnica de Requisitos, Arquitetura de Software e Modelagem de Dados do Sistema **Chico B.E.T**  
**SUBTÍTULO:** Aplicação Web Full-Stack para Balanceamento Tático de Equipes Amadoras e Gestão de Elenco com Cartas Estilo FUT

> **Natureza do Trabalho:** Documento de Especificação de Software e Arquitetura de Projeto submetido como requisito de avaliação da disciplina **Programação Web**, ministrada pela **Profª Ana Cristina O. Linhares**, no 4º semestre do curso de ADS do IFBA Campus Eunápolis.

---

## SUMÁRIO EXECUTIVO

1. [Introdução e Justificativa](#1-introdução-e-justificativa)
   - 1.1 [Definição do Sistema e Acrônimo B.E.T](#11-definição-do-sistema-e-acrônimo-bet)
   - 1.2 [Contextualização do Problema](#12-contextualização-do-problema)
   - 1.3 [Objetivos do Projeto](#13-objetivos-do-projeto)
   - 1.4 [Público-Alvo e Atores do Sistema](#14-público-alvo-e-atores-do-sistema)
2. [Arquitetura de Software e Tecnologias](#2-arquitetura-de-software-e-tecnologias)
   - 2.1 [Padrão Arquitetural em Três Camadas (3-Tier)](#21-padrão-arquitetural-em-três-camadas-3-tier)
   - 2.2 [Stack Tecnológico](#22-stack-tecnológico)
3. [Levantamento e Especificação de Requisitos](#3-levantamento-e-especificação-de-requisitos)
   - 3.1 [Requisitos Funcionais (RF)](#31-requisitos-funcionais-rf)
   - 3.2 [Requisitos Não Funcionais (RNF)](#32-requisitos-não-funcionais-rnf)
4. [Modelagem e Estruturação de Banco de Dados (SQL)](#4-modelagem-e-estruturação-de-banco-de-dados-sql)
   - 4.1 [Modelo Conceitual e MER](#41-modelo-conceitual-e-mer)
   - 4.2 [Diagrama Entidade-Relacionamento (DER)](#42-diagrama-entidade-relacionamento-der)
   - 4.3 [Modelo Lógico e Dicionário de Dados](#43-modelo-lógico-e-dicionário-de-dados)
   - 4.4 [Script DDL (Data Definition Language)](#44-script-ddl-data-definition-language)
5. [Módulo CRUD e Regras de Negócio](#5-módulo-crud-e-regras-de-negócio)
   - 5.1 [Operações CRUD Implementadas](#51-operações-crud-implementadas)
   - 5.2 [Regras de Balanceamento e Rodízio do Baba](#52-regras-de-balanceamento-e-rodízio-do-baba)
   - 5.3 [Elenco Oficial Integrado da Turma de ADS](#53-elenco-oficial-integrado--turma-de-ads-4º-semestre-e-docente)
6. [Mecanismos de Validação e Segurança](#6-mecanismos-de-validação-e-segurança)
   - 6.1 [Autenticação e Controle de Acesso (RBAC)](#61-autenticação-e-controle-de-acesso-rbac)
   - 6.2 [Criptografia de Senhas](#62-criptografia-de-senhas)
   - 6.3 [Prevenção contra SQL Injection e Validação Dupla](#63-prevenção-contra-sql-injection-e-validação-dupla)
7. [Relatório e Casos de Testes de Software](#7-relatório-e-casos-de-testes-de-software)
8. [Checklist de Usabilidade e Responsividade](#8-checklist-de-usabilidade-e-responsividade)
9. [Guia de Apresentação Final](#9-guia-de-apresentação-final)
10. [Conclusão e Trabalhos Futuros](#10-conclusão-e-trabalhos-futuros)

---

<div style="page-break-after: always;"></div>

## 1. INTRODUÇÃO E JUSTIFICATIVA

### 1.1 Definição do Sistema e Acrônimo B.E.T
O sistema desenvolvido denomina-se **Chico B.E.T**, no qual o acrônimo **B.E.T** significa formalmente **Balanceador de Equipes e Torneios** (adotando também no contexto informal esportivo a denominação *Baba Equilibrado e Tático*). 

O software foi concebido como uma solução tecnológica completa para planejamento, parametrização atlética e sorteio automatizado de partidas de futebol amador realizadas na quadra poliesportiva do Instituto Federal da Bahia (IFBA), campus Eunápolis.

### 1.2 Contextualização do Problema
O futebol amador de quadra ou campo (popularmente denominado "baba" no estado da Bahia ou "pelada" em outras regiões) enfrenta tradicionalmente obstáculos organizacionais severos:
1. **Desigualdade e Desbalanceamento:** A escolha manual e improvisada de equipes quase invariavelmente resulta em "panelas" (times com concentração desproporcional de jogadores com alto rendimento técnico), desmotivando os demais participantes;
2. **Conflito de Posições:** Jogadores escalados fora de sua aptidão técnica e escassez crônica de goleiros fixos dispostos a atuar debaixo das traves durante toda a sessão;
3. **Falta de Histórico e Desgaste Social:** Discussões constantes sobre quem deve sair da quadra, excesso de atletas à espera sem critérios objetivos e inexistência de métricas individuais de rendimento.

### 1.3 Objetivos do Projeto
- **Objetivo Geral:** Desenvolver e implantar uma aplicação web full-stack interativa, amigável e responsiva para cadastro do elenco, cálculo matemático de *Overall* (OVR) individual, balanceamento automático de confrontos e controle de rodízio de partidas e reservas.
- **Objetivos Específicos:**
  - Implementar arquitetura cliente-servidor padronizada com front-end SPA e back-end em PHP com conexão via PDO a banco de dados relacional MySQL;
  - Modelar banco de dados relacional íntegro com chaves primárias, estrangeiras e auditoria de acessos;
  - Assegurar conformidade com requisitos de segurança: validação em camadas, autenticação com *hash* criptográfico e proteção contra injeções SQL;
  - Fornecer interface gamificada inspirada no modo *Ultimate Team* (FUT) da EA Sports.

### 1.4 Público-Alvo e Atores do Sistema
- **Administrador / Organizador do Baba:** Responsável por realizar login, gerenciar o elenco (CRUD de jogadores), parametrizar atributos, configurar regras de presença, iniciar sorteios e salvar o histórico das partidas.
- **Atletas / Comunidade Esportiva do IFBA:** Usuários consumidores que consultam o catálogo de cartas, visualizam suas notas técnicas e acompanham a tabela de jogos gerada.

---

## 2. ARQUITETURA DE SOFTWARE E TECNOLOGIAS

### 2.1 Padrão Arquitetural em Três Camadas (3-Tier)
A aplicação adota a consagrada arquitetura em três camadas (Three-Tier Architecture), garantindo desacoplamento entre apresentação, regras de negócio e camada de dados:

```
[ Usuário / Dispositivo Móvel / Desktop ]
                   │
                   ▼
┌─────────────────────────────────────────────────────────────┐
│ 1. CAMADA DE APRESENTAÇÃO (Front-end SPA)                   │
│    HTML5 Semântico + CSS3 Modular + JavaScript (ES6)        │
│    - Renderização de Cartas FUTBIN                          │
│    - Prancheta Tática 2D de Quadra                          │
│    - Painel de Gestão e Modais de Login / Cadastro          │
└──────────────────────────┬──────────────────────────────────┘
                           │ Requisições Assíncronas (JSON / Fetch API)
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ 2. CAMADA DE APLICAÇÃO E SERVIÇOS (Back-end PHP 8.2)        │
│    - api/auth.php      -> Autenticação, Sessões & Logs      │
│    - api/jogadores.php -> Endpoints REST para CRUD Elenco   │
│    - api/baba.php      -> Persistência de Sessões e Rodízio │
│    - api/db.php        -> Conexão PDO Singleton             │
└──────────────────────────┬──────────────────────────────────┘
                           │ Driver PDO (Prepared Statements)
                           ▼
┌─────────────────────────────────────────────────────────────┐
│ 3. CAMADA DE PERSISTÊNCIA (Banco de Dados SQL)              │
│    Servidor MySQL / MariaDB (chico_bet)                     │
│    - Tabelas: usuarios, jogadores, babas, baba_times,        │
│      baba_partidas, logs_seguranca                          │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 Stack Tecnológico
- **Front-end:** HTML5 semântico, CSS3 (com custom properties e arquitetura modular de folhas de estilo), JavaScript Vanilla (orientado a módulos e manipulação ágil do DOM).
- **Back-end:** PHP 8.2 estruturado em APIs RESTful com padrão JSON nativo.
- **Banco de Dados:** MySQL 8 / MariaDB com engine InnoDB, codificação `utf8mb4_unicode_ci` e suporte a transações ACID.
- **Ambiente de Desenvolvimento:** Servidor Apache/MySQL integrado via XAMPP.

---

## 3. LEVANTAMENTO E ESPECIFICAÇÃO DE REQUISITOS

Em estrita consonância com a recomendação da banca avaliadora, os requisitos do sistema foram categorizados separadamente em **Requisitos Funcionais (RF)** e **Requisitos Não Funcionais (RNF)**.

### 3.1 Requisitos Funcionais (RF)

| Identificador | Nome do Requisito | Descrição Detalhada | Prioridade |
| :--- | :--- | :--- | :--- |
| **RF01** | Gestão de Elenco (CRUD) | O sistema deve permitir criar, consultar, atualizar e excluir atletas, incluindo dados biográficos (nome, apelido, cidade de origem, país, time) e operacionais (categoria, perna dominante, foto). | **Essencial** |
| **RF02** | Parametrização de Atributos | O sistema deve permitir a atribuição de notas de 30 a 99 em seis atributos técnicos: Ritmo (RIT), Finalização (FIN), Passe (PAS), Drible (DRI), Defesa (DEF) e Físico (FIS). | **Essencial** |
| **RF03** | Cálculo Automático de Overall (OVR) | O sistema deve calcular automaticamente a nota geral (OVR) do atleta, aplicando pesos específicos de acordo com a posição principal cadastrada (GOL, ZAG, ALA, MEI, ATA). | **Essencial** |
| **RF04** | Suporte a Posição Secundária | O sistema deve permitir que o atleta possua uma segunda posição cadastrada para melhor flexibilidade tática no algoritmo de balanceamento. | **Importante** |
| **RF05** | Seleção e Confirmação de Presença | O administrador deve poder marcar/desmarcar a presença de atletas antes de cada baba através de controles interativos (*checkboxes*). | **Essencial** |
| **RF06** | Sorteio e Balanceamento por OVR | O sistema deve distribuir os atletas confirmados em equipes equilibradas, respeitando o número de times escolhido, minimizando a diferença de média de OVR geral e de titulares. | **Essencial** |
| **RF07** | Gestão Flexível de Goleiros | O sorteio deve admitir 3 modalidades: goleiros fixos inscritos (`com`), revezamento sorteado no time (`sem-rodizio`) e utilização de goleiros de fora convidados (`sem-externo`). | **Importante** |
| **RF08** | Geração de Rodízio de Partidas | O sistema deve computar a grade de confrontos sequenciais da sessão, garantindo tempo de descanso equitativo entre os times. | **Importante** |
| **RF09** | Autenticação de Usuários | O sistema deve fornecer tela de login e cadastro de contas com controle de sessão ativa e autorização de operações administrativas. | **Essencial** |
| **RF10** | Histórico de Babas Realizados | O sistema deve salvar no banco de dados o registro de cada edição de baba, incluindo data, times formados, médias atingidas e partidas disputadas. | **Desejável** |

### 3.2 Requisitos Não Funcionais (RNF)

| Identificador | Categoria | Descrição do Critério de Qualidade | Métrica de Aceitação |
| :--- | :--- | :--- | :--- |
| **RNF01** | **Usabilidade & Responsividade** | A interface gráfica do usuário deve ser totalmente responsiva (design fluido), adaptando-se confortavelmente a telas de smartphones (360px+), tablets e monitores desktop. | Renderização correta em resoluções de 360px a 1920px sem quebra de leiaute. |
| **RNF02** | **Desempenho** | O processamento do algoritmo heurístico de sorteio e retorno das consultas SQL da API REST deve ser quase instantâneo. | Tempo de resposta inferior a 500ms para até 60 atletas cadastrados. |
| **RNF03** | **Segurança de Acesso** | Nenhuma senha de usuário pode ser armazenada em texto plano. As rotas devem validar autorização e filtrar entradas contra ataques de injeção. | Armazenamento de credenciais exclusivamente via algoritmo BCRYPT (`password_hash`). |
| **RNF04** | **Confiabilidade e Persistência** | O sistema deve utilizar transações no banco de dados SQL (ACID) para inserção de babas e elencos, prevenindo inconsistência em caso de falha de conexão. | *Rollback* automático em caso de erro na transação PDO. |
| **RNF05** | **Compatibilidade e Padrões Web** | A aplicação deve funcionar nos principais navegadores modernos (Google Chrome, Mozilla Firefox, Microsoft Edge e Safari) em conformidade com os padrões da W3C. | Testes funcionais com 100% de êxito nos navegadores citados. |
| **RNF06** | **Integridade de Dados** | Todos os formulários devem possuir validação dupla: no front-end (HTML5 e JS) e no back-end (PHP antes da execução SQL). | Rejeição imediata com código HTTP 400/422 para dados vazios ou corrompidos. |

---

## 4. MODELAGEM E ESTRUTURAÇÃO DE BANCO DE DADOS (SQL)

### 4.1 Modelo Conceitual e MER
No modelo conceitual identificam-se as seguintes entidades fundamentais:
- **USUARIO:** Representa os operadores do sistema (administradores e organizadores);
- **JOGADOR:** Representa os atletas integrantes do elenco do IFBA Eunápolis com seus respectivos atributos técnicos e estatísticas acumuladas;
- **BABA:** Representa uma sessão de jogos realizada na quadra;
- **BABA_TIME:** Representa cada um dos times formados por um sorteio de baba;
- **BABA_PARTIDA:** Representa cada confronto individual agendado pelo sistema de rodízio;
- **LOG_SEGURANCA:** Registra tentativas de login e ocorrências de segurança para auditoria.

### 4.2 Diagrama Entidade-Relacionamento (DER)

```mermaid
erDiagram
    USUARIO ||--o{ BABA : "organiza / registra"
    USUARIO ||--o{ LOG_SEGURANCA : "gera"
    BABA ||--|{ BABA_TIME : "contém"
    BABA ||--|{ BABA_PARTIDA : "programa"
    
    USUARIO {
        int id PK
        string nome
        string email UK
        string senha
        string nivel
        string status
        datetime ultimo_acesso
        timestamp criado_em
    }

    JOGADOR {
        string id PK
        string nome
        string apelido
        string posicao
        string posicao_secundaria
        char perna
        string status
        string categoria
        string origem
        string pais
        string foto
        int rit
        int fin
        int pas
        int dri
        int def
        int fis
        int ovr
        int jogos_fora_seguidos
        int vezes_no_gol
    }

    BABA {
        int id PK
        date data_baba
        int num_times
        int tamanho_time
        string modo_goleiro
        decimal diferenca_ovr
        decimal diferenca_titulares
        int criado_por FK
        timestamp criado_em
    }

    BABA_TIME {
        int id PK
        int baba_id FK
        string nome_time
        decimal media_ovr
        decimal media_titulares
        string cor_colete
        text jogadores_json
        text reservas_json
    }

    BABA_PARTIDA {
        int id PK
        int baba_id FK
        int numero_partida
        string time_a
        string time_b
        string goleiro_a
        string goleiro_b
        text detalhes_json
    }

    LOG_SEGURANCA {
        int id PK
        string acao
        string email
        string ip
        boolean sucesso
        string mensagem
        timestamp criado_em
    }
```

### 4.3 Modelo Lógico e Dicionário de Dados

#### Tabela 1: `usuarios`
- `id`: Chave Primária (PK), Inteiro com auto-incremento.
- `nome`: Nome do usuário (VARCHAR 100), Não nulo.
- `email`: E-mail único de acesso (VARCHAR 120, UNIQUE), Não nulo.
- `senha`: Hash criptográfico da senha (VARCHAR 255), Não nulo.
- `nivel`: Nível de permissão ENUM ('admin', 'organizador', 'espectador'), Padrão: 'admin'.
- `status`: Estado da conta ENUM ('ativo', 'inativo'), Padrão: 'ativo'.
- `ultimo_acesso`: Data e hora da última sessão bem-sucedida (DATETIME, NULL).
- `criado_em` / `atualizado_em`: Marcadores temporais automáticos (TIMESTAMP).

#### Tabela 2: `jogadores`
- `id`: Chave Primária (PK), Identificador textual alfanumérico (VARCHAR 50).
- `nome` / `apelido`: Identificação do atleta (VARCHAR 100 / 60), Não nulos.
- `posicao`: Posição tática primordial ('GOL', 'ZAG', 'ALA', 'MEI', 'ATA').
- `posicao_secundaria`: Segunda posição opcional (VARCHAR 10, NULL).
- `perna`: Destreza de membro inferior ('R', 'L', 'LR').
- `status` / `categoria`: Categoria de participação ('mensalista', 'convidado').
- `origem` / `pais` / `bandeira` / `time_origem`: Dados de identificação FUTBIN.
- `rit`, `fin`, `pas`, `dri`, `def`, `fis`: Seis atributos essenciais FIFA (INT 30-99).
- `ovr`: Média ponderada calculada do atleta (INT 30-99).
- `jogos_fora_seguidos`: Contador da fila de espera do baba (INT, default 0).
- `vezes_no_gol`: Contador do rodízio interno de goleiros (INT, default 0).

#### Tabela 3: `babas`
- `id`: Chave Primária (PK), Inteiro com auto-incremento.
- `data_baba`: Data de realização do evento (DATE).
- `num_times`: Quantidade de equipes configuradas (INT, padrão 4).
- `tamanho_time`: Atletas em quadra por time (INT, padrão 6).
- `modo_goleiro`: Modalidade escolhida ('com', 'sem-rodizio', 'sem-externo').
- `diferenca_ovr`: Discrepância máxima entre as médias dos times formados (DECIMAL 4,2).
- `criado_por`: Chave Estrangeira (FK) referenciando `usuarios.id`.

#### Tabela 4: `baba_times`
- `id`: Chave Primária (PK), Inteiro.
- `baba_id`: Chave Estrangeira (FK) referenciando `babas.id` com `ON DELETE CASCADE`.
- `nome_time`: Título da equipe (VARCHAR 60).
- `media_ovr` / `media_titulares`: Índices de força do time (DECIMAL 4,2).
- `jogadores_json` / `reservas_json`: Composição escalada em formato serializado JSON.

#### Tabela 5: `baba_partidas`
- `id`: Chave Primária (PK), Inteiro.
- `baba_id`: Chave Estrangeira (FK) referenciando `babas.id` com `ON DELETE CASCADE`.
- `numero_partida`: Ordem sequencial do jogo no rodízio (INT).
- `time_a` / `time_b`: Nomes dos times em disputa (VARCHAR 60).
- `goleiro_a` / `goleiro_b`: Nomes dos goleiros designados para o confronto.

#### Tabela 6: `logs_seguranca`
- `id`: Chave Primária (PK), Inteiro.
- `acao`: Tipo de evento ('LOGIN_SUCESSO', 'LOGIN_FALHA', 'CADASTRO_SUCESSO', etc.).
- `email`: E-mail associado à tentativa (VARCHAR 120).
- `ip`: Endereço IP do cliente requisitante (VARCHAR 45).
- `sucesso`: Flag booleana (TINYINT 1).
- `mensagem`: Descrição do evento de auditoria (VARCHAR 255).

### 4.4 Script DDL (Data Definition Language)
O arquivo de definição completo e executável encontra-se disponível na raiz do repositório sob o nome [`database.sql`](file:///c:/Users/Técnico/Desktop/chico%20bet/database.sql).

---

## 5. MÓDULO CRUD E REGRAS DE NEGÓCIO

### 5.1 Operações CRUD Implementadas

| Operação | Função do Sistema | Método HTTP | Endpoint da API | Descrição |
| :--- | :--- | :--- | :--- | :--- |
| **Create** | Cadastrar Atleta | `POST` | `/api/jogadores.php` | Recebe dados do formulário, valida preenchimento obrigatório e insere no banco via PDO. |
| **Read** | Consultar Elenco | `GET` | `/api/jogadores.php` | Retorna lista ordenada de atletas ou registro específico por ID (`?id=...`). |
| **Update** | Atualizar Atleta | `POST` | `/api/jogadores.php` | Atualiza atributos ou notas de jogador existente identificado por chave primária. |
| **Delete** | Excluir Atleta | `DELETE` | `/api/jogadores.php?id=...` | Remove com segurança o registro do jogador no banco de dados relacional. |

### 5.2 Regras de Negócio e Algoritmo de Sorteio de Times (`sorteio.js`)

O módulo central de inteligência esportiva do sistema é responsável pelo balanceamento algorítmico do baba da quadra do IFBA Campus Eunápolis, respeitando as seguintes diretrizes evolutivas:

#### Comparativo de Evolução Arquitetural
| Funcionalidade | Implementação Legada (Antes) | Implementação Atual (Chico B.E.T) |
| :--- | :--- | :--- |
| **Formato de Equipes** | Formato estático pré-fixado | Quantidade de equipes configurável (3, 4, 5...) |
| **Papel do Goleiro** | Goleiro fixo obrigatório | 3 modalidades: fixo (`com`), rodízio interno (`sem-rodizio`) ou de fora (`sem-externo`) |
| **Aptidão de Posição** | 1 posição rígida por jogador | Posição principal e secundária com flexibilidade tática |
| **Excedente de Atletas**| Sem tratamento para excesso | Limite de 24 em quadra; excedente distribuído como reservas ou fila |
| **Sistema de Partidas** | Sem ordenação estruturada | Rodízio inteligente de times inteiros (*fair play* garantido) |

---

#### As 6 Regras Fundamentais do Algoritmo

1. **Quantidade de Times e Limite de 24 Atletas:**
   - O organizador seleciona o número desejado de times (`numTimes`).
   - Com **24 ou mais atletas confirmados**, o sistema estrutura rigorosamente **4 equipes de 6 jogadores** (limite de segurança e capacidade da quadra poliesportiva).
   - Com contingente inferior à capacidade nominal, os times são formados proporcionalmente com alertas visuais informativos.

2. **Equilíbrio Matemático por Overall (OVR):**
   - Os jogadores são inicialmente distribuídos através do método de serpente (*Snake Draft*, do melhor atleta ao de menor pontuação e de volta), seguido por um algoritmo de otimização combinatória local que efetua trocas de pares de jogadores entre os times até minimizar a variância das médias de OVR.
   - O equilíbrio é monitorado tanto na equipe completa (titulares + reservas) quanto isoladamente entre os titulares de linha.
   - O valor de OVR atua exclusivamente como métrica de nivelamento de força das equipes, jamais conferindo privilégio ou prioridade arbitrária na ocupação de posições táticas.

3. **Posição Principal, Secundária e Formação Tática Oficial (1-2-2-1):**
   - A formação tática padrão da quadra do IFBA (6 atletas por equipe: 1 goleiro + 5 de linha) é rigorosamente composta por:
     - **1 Goleiro (GOL):** Atua centralizado dentro da área de meta;
     - **2 Zagueiros (ZAG):** Zagueiro Esquerdo (`pos-zag-e`) e Zagueiro Direito (`pos-zag-d`) na cobertura defensiva;
     - **2 Alas (ALA):** Ala Esquerdo (`pos-ala-e`) e Ala Direito (`pos-ala-d`), responsáveis pela transição pelas pontas (ocupados por especialistas de ala, meio-campistas de ligação ou atacantes de beirada);
     - **1 Centroavante / Atacante (ATA):** Centralizado no comando ofensivo (`pos-ata`).
   - Cada atleta dispõe de uma posição primordial (`posicao`) e uma segunda opção opcional (`posicaoSecundaria`). O algoritmo aloca o atleta prioritariamente na posição principal; na impossibilidade de vaga correspondente, aloca na secundária; apenas em último caso aloca fora de posição.

4. **Três Modos de Gestão de Goleiro:**

| Modo (`modoGoleiro`) | Mecânica de Funcionamento |
| :--- | :--- |
| `'com'` | Um goleiro de ofício por equipe (1 goleiro fixo + 5 jogadores de linha). |
| `'sem-rodizio'` | Sem goleiro fixo: o goleiro é **sorteado entre os próprios jogadores da equipe**, em ciclo fechado (cada um atua uma partida antes de repetir). |
| `'sem-externo'` | Sem goleiro fixo: **um atleta convidado/de fora agarra**; a equipe atua com 5 na linha + o goleiro externo, e eventuais excedentes vão para o banco de reservas. |

- *Tratamento de Exceções:* Pessoas de fora capacitadas para o gol (`goleirosDeFora`) têm prioridade sobre o sorteio no time. Havendo mais goleiros do que equipes, o excedente atua na linha (priorizando quem tem posição secundária definida).

5. **Distribuição do Excedente (Reservas vs Fila de Espera):**
   - Opção `'reservas'`: Quem excede o limite de titulares torna-se **reserva de uma equipe**, sendo inserido no balanceamento global do time para revezamento contínuo.
   - Opção `'fila'`: O excedente é direcionado para uma **fila de espera**, na qual atletas que ficaram de fora na rodada anterior ganham prioridade absoluta no baba subsequente.

6. **Rodízio Contínuo de Equipes:**
   - O sistema programa a sequência de partidas assegurando que equipes em descanso entrem na ordem de maior tempo ocioso.
   - Com 4 ou 5 times, **nenhuma equipe disputa duas partidas consecutivas**. Com 3 times, a repetição necessária é calculada e sinalizada no relatório.

---

### 5.3 Parâmetros e Estrutura de Retorno do Sorteio

#### Parâmetros de Configuração (`config`)
- `numTimes` (padrão: `4`): Quantidade de equipes almejada;
- `tamanhoTime` (padrão: `6`): Atletas em quadra por time (goleiro incluso);
- `limiteJogadores` (padrão: `24`): Teto máximo de atletas em quadra;
- `excedente` (padrão: `'reservas'`): Modalidade de excedente (`'reservas'` ou `'fila'`);
- `modoGoleiro` (padrão: `'com'`): `'com'`, `'sem-rodizio'` ou `'sem-externo'`;
- `goleirosDeFora` (padrão: `[]`): Lista de goleiros convidados externos;
- `pesoPosicao` (padrão: `0.25`): Fator de ponderação tática frente ao OVR;
- `seed`: Semente opcional para reprodutibilidade matemática em testes unitários.

#### Objeto de Retorno (`resultado`)
- `times`: Array com as equipes geradas, contendo `nome`, `mediaOVR`, `mediaTitulares`, `goleiro`, `jogadores` e `reservas`;
- `espera`: Relação de atletas na fila de espera (quando `excedente: 'fila'`);
- `diferencaOVR`: Discrepância calculada entre a maior e a menor média das equipes completas;
- `diferencaTitulares`: Discrepância calculada entre os titulares;
- `avisos`: Alertas contextuais exibidos na tela para os organizadores.

### 5.3 Elenco Oficial Integrado — Turma de ADS (4º Semestre) e Docente

Em atendimento ao levantamento nominal da turma no SUAP do IFBA Campus Eunápolis, o sistema realizou o expurgo de registros fictícios genéricos e o cadastramento integral dos 34 discentes da turma e da docente avaliadora (como Cartão de Honra/Diretoria Técnica), estruturados de forma profissional, balanceada e descontraída (*resenha esportiva*):

| Nº | Matrícula | Nome Completo Oficial | Apelido (Resenha) | Pos. Princ. | Pos. Sec. | Perna | OVR | Origem |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | `202511240019` | Victor Hugo Santana Sousa | Victor | MEI | ALA | R | 77 | Porto Seguro / IFBA |
| 2 | `202411240025` | Paulo César Barreto Amaral | Capitão Paulo | GOL | ZAG | R | 78 | Eunápolis / IFBA |
| 3 | `202511240004` | Kauan Bento Cerqueira | Bento | ATA | ALA | L | 81 | Eunápolis / IFBA |
| 4 | `202511240033` | Francisco Simão Escrita António | Chico Muralha | ZAG | MEI | R | 78 | Luanda / Angola |
| 5 | `202511240020` | Yan Cristiano Oliveira Lacerda | Yan Flecha | ALA | MEI | LR | 75 | Eunápolis / IFBA |
| 6 | `202511240009` | Ícaro Rodrigues Pacheco | Muralha Ícaro | GOL | ZAG | L | 76 | Eunápolis / IFBA |
| 7 | `202511240011` | Jhon Abner Santos Almeida | Luva de Ouro Abner | GOL | ZAG | R | 75 | Eunápolis / IFBA |
| 8 | `202511240007` | Daniel da Silva Souza | Gato Daniel | GOL | ALA | R | 74 | Eunápolis / IFBA |
| 9 | `202211240002` | Alaine Santos da Silva | Alaine Turbina | ALA | MEI | R | 73 | Eunápolis / IFBA |
| 10 | `202511240001` | Alejandro de Lima Costa | Alejandro Raio | ALA | ATA | L | 74 | Eunápolis / IFBA |
| 11 | `202511240028` | Ana Beatriz de Andrade Casiano | Bia Domínio | MEI | ALA | R | 74 | Porto Seguro / IFBA |
| 12 | `202511240037` | Daniele Soares de Araujo | Dani Caneta | ALA | ATA | R | 73 | Itabela / IFBA |
| 13 | `202511240025` | Eduardo Moreira Santos Barreto | Dudu Seguro | ZAG | ALA | R | 73 | Eunápolis / IFBA |
| 14 | `202511240006` | Ellen Cristina Ferreira Bispo | Ellen Goleadora | ATA | ALA | R | 76 | Eunápolis / IFBA |
| 15 | `202511240030` | Guilherme Pereira Coelho | Coelho da Zaga | ZAG | MEI | R | 74 | Eunápolis / IFBA |
| 16 | `202511240008` | Ian Marcos Rocha Santos | Ian Visão | MEI | ALA | R | 74 | Eunápolis / IFBA |
| 17 | `202511240036` | Isaac Carvalho Paternostro | Isaac Maestro | MEI | ATA | R | 76 | Porto Seguro / IFBA |
| 18 | `202411240024` | Jefferson Conceição dos Santos | Jeff Cadência | MEI | ZAG | R | 73 | Eunápolis / IFBA |
| 19 | `202511240010` | João Batista Vieira Carvalho Júnior | JB Batista | ZAG | MEI | R | 73 | Eunápolis / IFBA |
| 20 | `202511240012` | João Vitor Souza de Abreu | JV Artilheiro | ATA | MEI | R | 78 | Eunápolis / IFBA |
| 21 | `202511240024` | Jorvane Pereira dos Santos | Jorvane Motor | MEI | ZAG | R | 73 | Eunápolis / IFBA |
| 22 | `202511240013` | José Henrique Araújo Ravani | Ravani Tranca | ZAG | ALA | R | 74 | Eunápolis / IFBA |
| 23 | `202511240032` | Karine Vitoria Rodrigues | Karine Classe | MEI | ALA | R | 73 | Eunápolis / IFBA |
| 24 | `202511240023` | Lucas de Oliveira Figueiredo | Lucas Fig | ZAG | ALA | R | 75 | Eunápolis / IFBA |
| 25 | `202511240015` | Lucas Souza Santos | Lucas Souza | ALA | MEI | L | 73 | Eunápolis / IFBA |
| 26 | `202511240016` | Luis Gustavo Silva Melo | Gustavo Pifador | MEI | ATA | R | 74 | Eunápolis / IFBA |
| 27 | `202511240017` | Luís Roberto Barbosa Braga Almeida | Roberto Matador | ATA | MEI | R | 78 | Eunápolis / IFBA |
| 28 | `202411240006` | Marcelo Henrique Noronha Brito | Brito Xerife | ZAG | MEI | R | 75 | Eunápolis / IFBA |
| 29 | `202511240029` | Marcelo Oliveira Campos | Marcelo Brocador | ATA | ALA | R | 78 | Eunápolis / IFBA |
| 30 | `202511240027` | Maria Eduarda Lima Silveira | Duda Régua | MEI | ALA | R | 74 | Eunápolis / IFBA |
| 31 | `202511240021` | Pedro Wandrey Barbosa Xavier | Pedro Bala | ALA | ATA | R | 74 | Eunápolis / IFBA |
| 32 | `202511240018` | Queteli Tourinho de Oliveira | Queteli Veloz | ALA | MEI | R | 73 | Eunápolis / IFBA |
| 33 | `202511240038` | Raylla Bianka Ferreira Dias | Raylla Drible | ALA | ATA | L | 74 | Eunápolis / IFBA |
| 34 | `202511240022` | Ricardo Germano Westfal Souza | Germano Foguete | ATA | MEI | R | 78 | Eunápolis / IFBA |
| 35 | `DOCENTE-01` | Ana Cristina Oliveira Linhares | Profª Cris Linhares | MEI | ATA | R | 85 | Salvador / Técnica de Honra |

> **Distribuição Tática Garantida:** O elenco conta com **4 goleiros naturais fixos** (Paulo, Ícaro, Jhon Abner e Daniel), assegurando cobertura integral para sorteios de 4 equipes no modo oficial com goleiro, além de 7 zagueiros, 8 alas/laterais, 9 meio-campistas e 6 atacantes.

---

## 6. MECANISMOS DE VALIDAÇÃO E SEGURANÇA

### 6.1 Autenticação e Controle de Acesso (RBAC)
O sistema introduz controle de sessões nativas PHP com proteção de cookies:
- Configurações `session.cookie_httponly = 1` e `session.use_only_cookies = 1` ativadas para proteção contra ataques do tipo *Cross-Site Scripting* (XSS);
- Geração de *token* criptográfico pseudoaleatório de 64 caracteres hexadecimais via `bin2hex(random_bytes(32))`.

### 6.2 Criptografia de Senhas
- Todas as senhas cadastradas são processadas por meio da função padrão `password_hash($senha, PASSWORD_DEFAULT)`, gerando hashes BCRYPT de 60 caracteres com custo computacional ajustado e *salt* randômico integrado;
- A validação de login utiliza `password_verify($senha, $hashBanco)`, impossibilitando ataques de temporização (*timing attacks*).

### 6.3 Prevenção contra SQL Injection e Validação Dupla
1. **Prepared Statements Obrigatórios:** Toda interação de leitura, escrita, atualização e remoção utiliza consultas parametrizadas do driver PDO (`$pdo->prepare()`), neutralizando injeções SQL;
2. **Validação no Front-End:** Validação por atributos HTML5 (`required`, `type="email"`, `minlength="6"`) e manipuladores de eventos em `js/auth.js` e `js/cadastro.js`;
3. **Validação no Back-End:** Checagem estrita de campos em branco, uso de `filter_var(..., FILTER_VALIDATE_EMAIL)` e checagem de integridade contra duplicidade de e-mail (retorno HTTP 409).

### 6.4 Fluxo de Recuperação de Senha e Simulação Local (Ambiente de Testes)
Como o sistema opera em ambiente acadêmico local (localhost sem servidor de e-mail SMTP ativo), a recuperação de senha implementa um mecanismo de **código de segurança de 6 dígitos**:
- O usuário solicita a recuperação informando seu e-mail cadastrado (`/api/auth.php?action=request_recovery_code`);
- O sistema gera um código pseudoaleatório criptograficamente seguro via `random_int(100000, 999999)`, persiste no banco na coluna `codigo_recuperacao` com expiração de 15 minutos (`codigo_expira_em`);
- Para viabilizar os testes locais sem dependência de internet ou servidores de correio, o código é exibido diretamente em um banner de simulação na interface com opção de preenchimento automático;
- A redefinição (`/api/auth.php?action=reset_password_with_code`) confere o código informado contra o banco, valida a data limite de expiração via SQL (`NOW()`), aplica a criptografia BCRYPT na nova senha e invalida o código utilizado.

---

## 7. RELATÓRIO E CASOS DE TESTES DE SOFTWARE

A tabela a seguir apresenta os resultados dos testes automatizados e funcionais realizados sobre a aplicação, em total conformidade com o modelo exigido no roteiro da disciplina:

| Caso de Teste | Categoria | Entrada Informada | Resultado Esperado | Status / Resultado |
| :---: | :--- | :--- | :--- | :---: |
| **CT-01** | Banco de Dados | Conexão PDO MySQL | Conexão ativa e tabelas acessíveis | ✅ **APROVADO** |
| **CT-02** | Cadastro | Dados válidos completos | Cadastro realizado com sucesso (201 Created) | ✅ **APROVADO** |
| **CT-03** | Cadastro | E-mail inválido (`victor_sem_arroba`) | Exibir erro de validação (400 Bad Request) | ✅ **APROVADO** |
| **CT-04** | Cadastro | E-mail já cadastrado no banco | Bloquear por dados duplicados (409 Conflict) | ✅ **APROVADO** |
| **CT-05** | Validação | Formulário com campos vazios | Exibir mensagem de campo obrigatório | ✅ **APROVADO** |
| **CT-06** | Login | Senha correta (`admin123`) | Acesso permitido e sessão iniciada (200 OK) | ✅ **APROVADO** |
| **CT-07** | Login | Senha incorreta (`senha_errada`) | Acesso negado e falha registrada em log (401) | ✅ **APROVADO** |
| **CT-08** | CRUD - Create | Inserção de novo atleta no SQL | Registro inserido na tabela `jogadores` | ✅ **APROVADO** |
| **CT-09** | CRUD - Read | Consulta de atleta por ID | Dados recuperados com atributos formatados | ✅ **APROVADO** |
| **CT-10** | CRUD - Update | Atualização de notas e apelido | Registro atualizado no banco MySQL | ✅ **APROVADO** |
| **CT-11** | CRUD - Delete | Exclusão com Modal Profissional | Confirmação em modal estilizado e DELETE SQL | ✅ **APROVADO** |
| **CT-12** | Sorteio | Algoritmo com 35 atletas | 4 times balanceados (dif. OVR < 0.5) com goleiros | ✅ **APROVADO** |
| **CT-13** | Redefinição Local | Solicitação de código de 6 dígitos | Código retornado na tela e senha redefinida | ✅ **APROVADO** |

> **Nota:** Todos os testes unitários do back-end foram validados via script automatizado [`teste_api.php`](file:///c:/Users/Técnico/Desktop/chico%20bet/teste_api.php) e os testes de algoritmo via [`teste-sorteio.js`](file:///c:/Users/Técnico/Desktop/chico%20bet/teste-sorteio.js), obtendo **100% de aprovação**.

#### Detalhamento da Suíte de Testes do Algoritmo (`teste-sorteio.js`)
1. **Goleiros de verdade:** Aloca 1 goleiro natural por time no modo `'com'` *(Aprovado)*;
2. **Goleiro de fora (com lista):** Times recebem goleiro externo com prioridade *(Aprovado)*;
3. **Goleiro de fora (sem lista):** Emissão de avisos e sugestões de candidatos *(Aprovado)*;
4. **Goleiro sorteado no time:** Modo `'sem-rodizio'` organiza revezamento uniforme *(Aprovado)*;
5. **Limite de 24 com 4 times:** 24+ atletas geram sempre 4 times de 6 *(Aprovado)*;
6. **Goleiro excedente na linha:** Atleta com posição secundária atua na linha *(Aprovado)*;
7. **Rodízio com 4 e 5 times:** Nenhuma equipe atua em partidas consecutivas *(Aprovado)*;
8. **Rodízio com 3 times:** Repetição estritamente controlada com flag `jogamSeguidas` *(Aprovado)*;
9. **Reservas com quantidades desiguais:** Excedente distribuído com equilíbrio de OVR *(Aprovado)*;
10. **Fila de espera e contadores:** Atletas fora incrementam `jogosForaSeguidos`; quem joga é zerado *(Aprovado)*;
11. **Encaixe de posições:** Priorização de posição principal, secundária e improviso como fallback *(Aprovado)*;
12. **Teste de Estresse (30 sorteios com 28 jogadores):** Pior diferença média no time inteiro de apenas **0.29 OVR** (limite teórico 1.43) e **0.50 OVR** nos titulares (limite teórico 1.33) *(Aprovado)*;
13. **Revezamento Individual de Atletas (Regra Convidado ⇆ Convidado):** Convidado no banco reveza prioritariamente com outro convidado em quadra; todos os atletas revezam *(Aprovado)*;
14. **Revezamento com Convidado Solitário (Regra Convidado ⇆ Fixo):** Quando não há outro convidado em quadra, o convidado reveza obrigatoriamente com atleta fixo/mensalista *(Aprovado)*.

---

## 8. CHECKLIST DE USABILIDADE E RESPONSIVIDADE

Em atendimento ao **Item 12** da especificação avaliativa, a aplicação foi auditada conforme o checklist abaixo:

- [x] **Funciona no computador (Desktop):** Leiaute estruturado em grade fluida (*CSS Grid* e *Flexbox*), navegação fluida e atalhos rápidos.
- [x] **Funciona no celular (Mobile):** Dimensionamento adequado para telas pequenas, dispensando rolagem horizontal.
- [x] **Menu adaptado:** Barra de navegação com botões táteis e transição suave entre telas na SPA.
- [x] **Textos legíveis:** Tipografia profissional combinando as fontes *Inter* (corpo e leitura) e *Rajdhani* (elementos numéricos e cartas FUT).
- [x] **Botões adequados:** Alvos de toque com área mínima de 44x44px, feedback visual de foco e clique (*active/hover*).
- [x] **Imagens adaptáveis:** Fotos dos atletas recortadas em formato oval/avatar com suporte a placeholders dinâmicos com iniciais do nome.
- [x] **Formulários fáceis de utilizar:** Modais com campos agrupados, sliders com prévia do Overall em tempo real e foco inteligente.
- [x] **Mensagens de erro compreensíveis:** Caixas de feedback com cores semânticas (vermelho para erros e verde para êxito).

---

## 9. GUIA DE APRESENTAÇÃO FINAL

Para a apresentação perante a banca (Item 13 do roteiro acadêmico), o grupo deve estruturar a fala nos seguintes tópicos objetivos:

1. **O Problema:** Como organizar a tradicional pelada/baba de futebol na quadra do IFBA sem perder tempo, sem discussões de "panelas" e garantindo que todos joguem em equipes equilibradas.
2. **A Solução (Chico B.E.T):** Uma plataforma web que calcula a nota de cada participante no estilo de cartas colecionáveis do FIFA/EA Sports, monta times matematicamente balanceados por Overall e gerencia o rodízio de partidas e goleiros.
3. **Tecnologias Utilizadas:**
   - **Front-end:** HTML5 semântico, CSS3 modular (componentes, cartas FUT, campo tático) e JavaScript Vanilla SPA.
   - **Back-end:** PHP 8.2 estruturado em APIs RESTful com conexão segura PDO.
   - **Banco de Dados:** MySQL com modelagem relacional completa (MER/DER), chaves primárias/estrangeiras e logs de segurança.
4. **Demonstração Prática:**
   - Efetuar login com o usuário administrador padrão (`admin@chico.bet` / `admin123`);
   - Exibir a listagem de cartas do elenco e cadastrar um novo atleta ajustando os sliders de atributos;
   - Realizar o sorteio ao vivo selecionando os jogadores confirmados;
   - Mostrar a tabela de partidas gerada pelo rodízio e a persistência dos dados no MySQL.

---

## 10. CONCLUSÃO E TRABALHOS FUTUROS

O projeto **Chico B.E.T** consolida a integração completa entre as camadas de front-end interativo, back-end em PHP e persistência relacional em banco de dados SQL. 

A refatoração realizada nesta etapa atendeu integralmente a todos os apontamentos pedagógicos da docente: explicitou formalmente a sigla do projeto, segregou com rigor acadêmico os requisitos funcionais e não funcionais, implementou autenticação criptografada com proteção de sessões e estruturou um banco de dados relacional normalizado.

Como evolução futura do projeto, vislumbra-se:
- Transformação da aplicação em PWA (*Progressive Web App*) com capacidade de operação *offline* direto na quadra;
- Módulo de súmula digital para marcação de gols, artilharia e ranking histórico de vitórias da turma de ADS;
- Exportação e compartilhamento automático das escalações como imagem em redes sociais e WhatsApp.

---
**Instituto Federal de Educação, Ciência e Tecnologia da Bahia — Campus Eunápolis**  
*Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS)*  
*Eunápolis, Novembro de 2026.*
