<p align="center">
  <img src="docs/logo_ifba_eunapolis.jpg" alt="Instituto Federal da Bahia - Campus Eunápolis" width="140">
</p>

# INSTITUTO FEDERAL DE EDUCAÇÃO, CIÊNCIA E TECNOLOGIA DA BAHIA (IFBA)
## CAMPUS EUNÁPOLIS
### CURSO SUPERIOR DE TECNOLOGIA EM ANÁLISE E DESENVOLVIMENTO DE SISTEMAS (ADS) — 4º SEMESTRE
### DISCIPLINA: PROGRAMAÇÃO WEB | DOCENTE: PROFª ANA CRISTINA OLIVEIRA LINHARES

---

<br><br><br>

# DOCUMENTO DE ESPECIFICAÇÃO DE PROJETO DE SOFTWARE
## SISTEMA CHICO B.E.T — ETAPA FINAL INTEGRADA (VERSÃO 3.0)

<br><br><br>

**DISCENTES / EQUIPE DE DESENVOLVIMENTO (AUTORES):**
- **Paulo César Barreto Amaral** (Matrícula: `202411240025`) — Arquiteto da Lógica de Negócio e Algoritmos (JavaScript). Focou no coração do sistema para o sorteio funcionar redondinho.
- **Victor Hugo Santana Sousa** (Matrícula: `202511240019`) — Mestre da Estrutura HTML e colaboração fortíssima na Lógica JavaScript junto com o Paulo.
- **Kauan Bento Cerqueira** (Matrícula: `202511240004`) — O mago da Estilização, Design & UI/UX (CSS Modular), atuando junto com o Francisco para deixar tudo com cara de FIFA.
- **Francisco Simão Escrita António** (Matrícula: `202511240033`) — Responsável pela Estilização (CSS) junto com o Bento e pela Documentação do projeto.
- **Yan Cristiano Oliveira Lacerda** (Matrícula: `202511240020`) — Trabalhou na Estrutura (HTML) junto com o Victor e cuidou da Documentação.

> **Nota Metodológica sobre o Elenco de Testes:**  
> A equipe de concepção, codificação e documentação deste projeto é formada estritamente pelos **5 discentes autores** acima. Os demais discentes cadastrados no banco de dados e exibidos no catálogo de cartas foram incluídos como massa de dados de teste realística, extraída a partir da lista oficial de estudantes do SUAP (IFBA Eunápolis), viabilizando simulações práticas de presença com turmas cheias (até 35 pessoas) e estresse dos algoritmos combinatórios.

<br><br>

**Eunápolis - BA**  
**2026**

---

<div style="page-break-after: always;"></div>

# FOLHA DE ROSTO

**INSTITUTO FEDERAL DA BAHIA — CAMPUS EUNÁPOLIS**  
**CURSO SUPERIOR DE TECNOLOGIA EM ANÁLISE E DESENVOLVIMENTO DE SISTEMAS**

**TÍTULO:** Especificação Técnica de Requisitos, Arquitetura de Software e Modelagem de Dados do Sistema **Chico B.E.T**  
**SUBTÍTULO:** Aplicação Web Full-Stack para Balanceamento Tático de Equipes Amadoras, Gestão de Elenco com Cartas Estilo EA Sports FC / FUTBIN e Rodízio Individual Justo

> **Natureza do Trabalho:** Documento de Especificação de Software, Arquitetura e Engenharia de Aplicação Web submetido como requisito de avaliação da disciplina **Programação Web**, ministrada pela **Profª Ana Cristina Oliveira Linhares**, no 4º semestre do curso superior de ADS do IFBA Campus Eunápolis.

---

## SUMÁRIO EXECUTIVO

1. [Introdução e Justificativa](#1-introdução-e-justificativa)
   - 1.1 [Definição do Sistema e Acrônimo B.E.T](#11-definição-do-sistema-e-acrônimo-bet)
   - 1.2 [Contextualização do Problema](#12-contextualização-do-problema)
   - 1.3 [Objetivos do Projeto (Geral e Específicos)](#13-objetivos-do-projeto)
   - 1.4 [Público-Alvo e Atores do Sistema](#14-público-alvo-e-atores-do-sistema)
2. [Arquitetura de Software e Tecnologias](#2-arquitetura-de-software-e-tecnologias)
   - 2.1 [Padrão Arquitetural em Três Camadas (3-Tier)](#21-padrão-arquitetural-em-três-camadas-3-tier)
   - 2.2 [Stack Tecnológico](#22-stack-tecnológico)
3. [Levantamento e Especificação Rigorosa de Requisitos](#3-levantamento-e-especificação-rigorosa-de-requisitos)
   - 3.1 [Requisitos Funcionais (RF)](#31-requisitos-funcionais-rf)
   - 3.2 [Requisitos Não Funcionais (RNF)](#32-requisitos-não-funcionais-rnf)
4. [Modelagem e Estruturação de Banco de Dados Relacional (SQL)](#4-modelagem-e-estruturação-de-banco-de-dados-relacional-sql)
   - 4.1 [Modelo Conceitual (MER)](#41-modelo-conceitual-mer)
   - 4.2 [Diagrama Entidade-Relacionamento (DER)](#42-diagrama-entidade-relacionamento-der)
   - 4.3 [Modelo Lógico e Dicionário de Dados das 6 Tabelas](#43-modelo-lógico-e-dicionário-de-dados-das-6-tabelas)
   - 4.4 [Script DDL (Data Definition Language)](#44-script-ddl-data-definition-language)
5. [Lógica de Negócio e Algoritmos do Sorteio Inteligente](#5-lógica-de-negócio-e-algoritmos-do-sorteio-inteligente)
   - 5.1 [Algoritmo Snake-Draft com Otimização Combinatória 2-Opt Swaps](#51-algoritmo-snake-draft-com-otimização-combinatória-2-opt-swaps)
   - 5.2 [Formação Tática Oficial da Quadra do IFBA (1-2-2-1) e Vagas Abertas](#52-formação-tática-oficial-da-quadra-do-ifba-1-2-2-1-e-vagas-abertas)
   - 5.3 [Tratamento Flexível de Goleiros (Três Modos Operacionais)](#53-tratamento-flexível-de-goleiros-três-modos-operacionais)
   - 5.4 [Motor de Revezamento Individual (Convidado ⇆ Convidado e Convidado ⇆ Fixo)](#54-motor-de-revezamento-individual-convidado--convidado-e-convidado--fixo)
6. [Elenco Oficial Integrado da Turma de ADS (35 Integrantes)](#6-elenco-oficial-integrado-da-turma-de-ads-35-integrantes)
7. [Interface Gráfica e Telas Reais do Sistema (Capturas Reais)](#7-interface-gráfica-e-telas-reais-do-sistema-capturas-reais)
   - 7.1 [Catálogo de Cartas FUT com Ordenação e Estrelas de Drible](#71-catálogo-de-cartas-fut-com-ordenação-e-estrelas-de-drible)
   - 7.2 [Lista de Presença e Painel de Configuração do Baba](#72-lista-de-presença-e-painel-de-configuração-do-baba)
   - 7.3 [Prancheta Tática 1-2-2-1 com Slots Ativos e Destaque do Goleiro](#73-prancheta-tática-1-2-2-1-com-slots-ativos-e-destaque-do-goleiro)
   - 7.4 [Comportamento Tático com Elenco Reduzido (Vagas Abertas Tracejadas)](#74-comportamento-tático-com-elenco-reduzido-vagas-abertas-tracejadas)
   - 7.5 [Modo Sem Goleiro Fixo (Rodízio Interno no Gol)](#75-modo-sem-goleiro-fixo-rodízio-interno-no-gol)
   - 7.6 [Cronograma de Partidas do Rodízio com Detalhamento de Trocas](#76-cronograma-de-partidas-do-rodízio-com-detalhamento-de-trocas)
8. [Mecanismos de Validação, Segurança e Recuperação Local](#8-mecanismos-de-validação-segurança-e-recuperação-local)
   - 8.1 [Autenticação Bcrypt e Controle de Sessão](#81-autenticação-bcrypt-e-controle-de-sessão)
   - 8.2 [Proteção contra Injeção SQL via Prepared Statements](#82-proteção-contra-injeção-sql-via-prepared-statements)
   - 8.3 [Fluxo de Recuperação de Senha com Exibição Local (Ambiente de Testes)](#83-fluxo-de-recuperação-de-senha-com-exibição-local-ambiente-de-testes)
9. [Relatório e Casos de Testes Automatizados](#9-relatório-e-casos-de-testes-automatizados)
10. [Checklist de Usabilidade e Acessibilidade](#10-checklist-de-usabilidade-e-acessibilidade)
11. [Conclusão e Trabalhos Futuros](#11-conclusão-e-trabalhos-futuros)
12. [Referências Bibliográficas](#12-referências-bibliográficas)

---

<div style="page-break-after: always;"></div>

## 1. INTRODUÇÃO E JUSTIFICATIVA

### 1.1 Definição do Sistema e Acrônimo B.E.T
O sistema denomina-se formalmente **Chico B.E.T**, no qual o acrônimo **B.E.T** significa **Balanceamento Estratégico de Times** (adotando também, no jargão esportivo e descontraído dos discentes do IFBA, a denominação afetiva de *Baba Equilibrado e Tático*).

O software foi concebido como uma solução tecnológica full-stack de engenharia web voltada ao planejamento atlético, nivelamento de forças por habilidades técnicas e gestão automatizada de partidas de futebol amador na quadra poliesportiva do Instituto Federal de Educação, Ciência e Tecnologia da Bahia (IFBA), campus Eunápolis.

### 1.2 Contextualização do Problema
O futebol amador praticado em quadras ou campos — culturalmente denominado "baba" na Bahia ou "pelada" em outras regiões do Brasil — padece tradicionalmente de problemas organizacionais crônicos:
1. **Desbalanceamento e "Panelinhas":** A escolha manual e arbitrária de equipes frequentemente concentra os atletas de maior aptidão em um único time, gerando partidas desiguais e frustração competitiva;
2. **Escassez e Conflitos na Posição de Goleiro:** A ausência de goleiros fixos dispostos a atuar toda a sessão desencadeia discussões contínuas sobre quem deve assumir as traves;
3. **Injustiça no Tempo de Quadra:** Atletas reservas frequentemente ficam tempos excessivos sem jogar, ou são trocados sem qualquer equidade entre mensalistas fixos e convidados;
4. **Ausência de Métricas e Registro:** Inexistência de um histórico lúdico e auditável que registre o desempenho, posições e evolução dos participantes.

### 1.3 Objetivos do Projeto
- **Objetivo Geral:** Projetar, codificar, testar e implantar uma aplicação web full-stack de alto desempenho para parametrização atlética dos discentes, cálculo matemático de *Overall* (OVR), balanceamento de equipes via algoritmos combinatórios e gerenciamento dinâmico de rodízio de partidas e reservas.
- **Objetivos Específicos:**
  - Implementar uma arquitetura desacoplada em três camadas (Front-end SPA, Back-end REST PHP 8.2 e Banco Relacional MySQL via PDO);
  - Garantir rigorosa separação e atendimento dos Requisitos Funcionais e Não Funcionais;
  - Modelar um banco de dados relacional normalizado (3FN) com suporte a transações ACID e logs de segurança;
  - Desenvolver uma interface interativa rica inspirada no padrão *Ultimate Team* (FUT) da EA Sports, com cartas personalizadas dos 35 membros da turma e campo tático dinâmico 1-2-2-1.

### 1.4 Público-Alvo e Atores do Sistema
- **Administrador / Organizador do Baba:** Responsável por autenticar-se, gerenciar o elenco (operações CRUD), lançar atributos técnicos, selecionar os presentes, iniciar o sorteio e salvar as partidas no banco de dados.
- **Atletas / Comunidade Acadêmica do IFBA:** Usuários que consultam o catálogo de cartas, verificam suas notas de habilidades, acompanham a escalação e visualizam a prancheta de confrontos.

---

<div style="page-break-after: always;"></div>

## 2. ARQUITETURA DE SOFTWARE E TECNOLOGIAS

### 2.1 Padrão Arquitetural em Três Camadas (3-Tier)
A aplicação adota o modelo clássico de três camadas, proporcionando total independência entre a interface gráfica do cliente, os controladores de regras de negócio em PHP/JavaScript e a camada de persistência relacional:

```mermaid
graph TD
    subgraph Camada_Apresentacao ["1. Camada de Apresentação (Frontend SPA)"]
        UI["index.php / index.html (Layout Base)"]
        UI_CAMPO["js/sorteio-ui.js (Prancheta Tática 1-2-2-1 & Rodízio)"]
        UI_FUT["js/cartas.js (Catálogo de Cartas & Filtros de Ordenação)"]
        UI_AUTH["js/auth.js (Modal de Login, Registro e Esqueci Senha)"]
    end

    subgraph Camada_Negocio ["2. Camada de Domínio e Regras (Core Engine)"]
        ENGINE["sorteio.js & js/sorteio.js (Motor Snake-Draft, 2-Opt Swaps & Revezamento)"]
    end

    subgraph Camada_Servicos ["3. Camada de Serviços & Persistência (Backend PHP & MySQL)"]
        API_AUTH["api/auth.php (Sessões, Bcrypt e Código de Teste Local)"]
        API_JOG["api/jogadores.php (CRUD RESTful com Fallback)"]
        API_BABA["api/baba.php (Histórico de Babas em Transações ACID)"]
        DB["api/db.php (Singleton PDO MySQL na porta 3306)"]
        MYSQL[(MySQL Database: chico_bet)]
    end

    UI --> UI_CAMPO
    UI --> UI_FUT
    UI --> UI_AUTH
    UI_CAMPO --> ENGINE
    UI_AUTH --> API_AUTH
    UI_FUT --> API_JOG
    UI_CAMPO --> API_BABA
    API_AUTH --> DB
    API_JOG --> DB
    API_BABA --> DB
    DB --> MYSQL
```

### 2.2 Stack Tecnológico
- **Front-end:** HTML5 Semântico, CSS3 Modular (separado em `variaveis.css`, `base.css`, `componentes.css`, `cartas-fut.css`, `sorteio.css` e `responsivo.css`) e JavaScript Vanilla (ES6+) sem dependência de frameworks externos pesados.
- **Back-end:** PHP 8.2 estruturado em rotas RESTful com retornos em formato JSON padronizado.
- **Banco de Dados:** MySQL 8.0 / MariaDB rodando na porta padrão `3306` com driver PDO nativo, transações seguras e codificação `utf8mb4_unicode_ci`.
- **Servidor Web:** Compatível com servidor embutido do PHP (`php -S 127.0.0.1:8080`) e servidores Apache tradicionais (XAMPP).

---

<div style="page-break-after: always;"></div>

## 3. LEVANTAMENTO E ESPECIFICAÇÃO RIGOROSA DE REQUISITOS

Em estrito atendimento à orientação da docente avaliadora, os requisitos foram categorizados separadamente em **Requisitos Funcionais (RF)** e **Requisitos Não Funcionais (RNF)**.

### 3.1 Requisitos Funcionais (RF)

| ID | Nome do Requisito | Descrição Detalhada da Funcionalidade | Prioridade |
| :---: | :--- | :--- | :---: |
| **RF01** | Gestão de Elenco (CRUD) | O sistema deve permitir o cadastro, consulta, edição e exclusão de atletas contendo nome, apelido, posição principal, secundária, perna dominante, categoria (mensalista/convidado), origem e foto. | **Essencial** |
| **RF02** | Parametrização de Atributos | O sistema deve disponibilizar 6 atributos técnicos (Ritmo, Drible, Finalização, Defesa, Passe e Físico) graduados de 30 a 99 pontos. | **Essencial** |
| **RF03** | Cálculo Automático de Overall (OVR) | O sistema deve calcular matematicamente a pontuação geral do atleta mediante média ponderada dependente de sua posição tática primária. | **Essencial** |
| **RF04** | Formação Tática Oficial 1-2-2-1 | O sistema deve posicionar os atletas em quadra rigorosamente na formação 1-2-2-1 (1 Goleiro, 2 Zagueiros, 2 Alas e 1 Centroavante). | **Essencial** |
| **RF05** | Preservação Visual de Vagas Abertas | Quando o time atuar com elenco reduzido (menos de 6 atletas), o campo tático deve manter a estrutura 1-2-2-1 exibindo círculos tracejados de vaga aberta (ex: `Vago ALA`). | **Essencial** |
| **RF06** | Sorteio Balanceado (Snake-Draft e 2-Opt) | O algoritmo deve sortear equipes com discrepância de OVR inferior a 1.0 ponto entre os times formados. | **Essencial** |
| **RF07** | Três Modalidades de Goleiros | Suportar três modos operacionais: com goleiro fixo cadastrado (`com`), rodízio interno de goleiro no time (`sem-rodizio`) e utilização de goleiro externo convidado (`sem-externo`). | **Importante** |
| **RF08** | Motor de Revezamento Individual | O sistema deve calcular as trocas partida a partida seguindo a regra: *"Convidado reveza com convidado; se não houver, com o atleta fixo"*, garantindo que todos revezem. | **Essencial** |
| **RF09** | Ordenação do Catálogo de Cartas | O catálogo de cartas deve ser ordenado por padrão pelo maior OVR e disponibilizar seletor com opções de ordenação (Menor OVR, A-Z, Z-A, Fintas/Drible e Posição). | **Importante** |
| **RF10** | Cálculo Dinâmico de Estrelas de Drible | As cartas devem calcular dinamicamente de 1★ a 5★ o nível de fintas/drible com base no atributo DRI do atleta, exibindo tooltip explicativo. | **Importante** |
| **RF11** | Autenticação e Controle de Acesso | O sistema deve fornecer formulários de login e cadastro com senha criptografada e controle de perfil de usuário. | **Essencial** |
| **RF12** | Histórico Persistente de Babas | O sistema deve registrar no banco de dados relacional as sessões de baba encerradas, seus times e as partidas com transações atômicas ACID. | **Importante** |

### 3.2 Requisitos Não Funcionais (RNF)

| ID | Categoria | Critério Técnico de Qualidade e Aceitação | Métrica de Aceitação |
| :---: | :--- | :--- | :--- |
| **RNF01** | **Usabilidade e Responsividade** | Leiaute adaptável fluido utilizando CSS Grid e Flexbox, operando sem quebras em dispositivos móveis (360px) até monitores desktop (1920px). | 100% dos elementos visíveis sem barra de rolagem horizontal. |
| **RNF02** | **Desempenho** | O processamento do algoritmo heurístico do sorteio deve ocorrer em tempo hábil para visualização instantânea. | Tempo de processamento < 250ms para 4 equipes de 6 atletas. |
| **RNF03** | **Segurança Criptográfica** | Nenhuma senha de usuário pode trafegar ou residir em texto puro. Utilização obrigatória de hash Bcrypt com salt nativo. | Senhas gravadas com `password_hash($senha, PASSWORD_DEFAULT)`. |
| **RNF04** | **Proteção contra SQL Injection** | Blindagem integral da camada de banco de dados contra injeções de SQL. | 100% das consultas executadas via Prepared Statements PDO com emulação desativada. |
| **RNF05** | **Integridade Transacional (ACID)** | A persistência de sessões de baba com múltiplos times e partidas deve ser atômica. | Execução via `beginTransaction` com `rollBack` automático em falhas. |
| **RNF06** | **Compatibilidade de Padrões** | O módulo de cálculo de sorteio deve ser independente de ambiente (padrão UMD: Node.js e Navegador). | Mesma base de código executável em testes unitários CLI e no cliente SPA. |
| **RNF07** | **Operação em Ambiente Local** | O fluxo de recuperação de senha deve exibir o código na tela em modo local (localhost) para viabilizar testes sem dependência de SMTP. | Código de 6 dígitos retornado em JSON no payload local. |

---

<div style="page-break-after: always;"></div>

## 4. MODELAGEM E ESTRUTURAÇÃO DE BANCO DE DADOS RELACIONAL (SQL)

### 4.1 Modelo Conceitual (MER)
O modelo conceitual do banco de dados `chico_bet` estrutura as relações fundamentais do ecossistema do baba amador:
- Um **USUARIO** autentica-se e pode gerenciar múltiplos **BABAS**;
- Uma sessão de **BABA** congrega múltiplos **BABA_TIMES** e programa múltiplas **BABA_PARTIDAS**;
- Cada atleta do elenco reside na tabela mestra **JOGADORES**;
- Cada evento de autenticação ou tentativa de invasão é registrado na tabela de auditoria **LOGS_SEGURANCA**.

### 4.2 Diagrama Entidade-Relacionamento (DER)

```mermaid
erDiagram
    USUARIOS ||--o{ BABAS : "registra / administra"
    USUARIOS ||--o{ LOGS_SEGURANCA : "gera auditoria"
    BABAS ||--|{ BABA_TIMES : "possui"
    BABAS ||--|{ BABA_PARTIDA : "agenda"
    
    USUARIOS {
        int id PK
        string nome
        string email
        string senha
        enum nivel
        enum status
        string codigo_recuperacao
        datetime codigo_expira_em
        timestamp criado_em
    }

    JOGADORES {
        string id PK
        string nome
        string apelido
        string posicao
        string posicao_secundaria
        string perna
        string categoria
        string origem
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

    BABAS {
        int id PK
        date data_baba
        int num_times
        int tamanho_time
        string modo_goleiro
        decimal diferenca_ovr
        int criado_por FK
        timestamp criado_em
    }

    BABA_TIMES {
        int id PK
        int baba_id FK
        string nome_time
        decimal media_ovr
        decimal media_titulares
        json jogadores_json
        json reservas_json
    }

    BABA_PARTIDA {
        int id PK
        int baba_id FK
        int numero_partida
        string time_a
        string time_b
        string goleiro_a
        string goleiro_b
        json detalhes_json
    }

    LOGS_SEGURANCA {
        int id PK
        string acao
        string email
        string ip
        boolean sucesso
        string mensagem
        timestamp criado_em
    }
```

### 4.3 Modelo Lógico e Dicionário de Dados das 6 Tabelas
1. **`usuarios`**: Armazena as contas de organizadores com senhas BCRYPT, nível de autorização (`admin`, `organizador`) e campos de recuperação de senha temporária.
2. **`jogadores`**: Cadastro mestre dos atletas com os 6 atributos FUT (RIT, FIN, PAS, DRI, DEF, FIS), perna dominante, Overalls e contadores de rodízio.
3. **`babas`**: Registro mestre de cada sessão de sorteio com data, número de equipes e métricas de discrepância de OVR.
4. **`baba_times`**: Times formados vinculados ao baba pai, contendo composições de quadra e banco serializadas em JSON.
5. **`baba_partidas`**: Confrontos programados no rodízio com identificação de goleiros e histórico de trocas.
6. **`logs_seguranca`**: Trilha de auditoria em tempo real gravando IP de origem, data/hora e desfecho das tentativas de acesso.

---

<div style="page-break-after: always;"></div>

## 5. LÓGICA DE NEGÓCIO E ALGORITMOS DO SORTEIO INTELIGENTE

### 5.1 Algoritmo Snake-Draft com Otimização Combinatória 2-Opt Swaps
O algoritmo implementado em [sorteio.js](file:///c:/Users/Técnico/Desktop/chico%20bet/sorteio.js) realiza duas etapas de calibração matemática:
1. **Snake-Draft Inicial:** Distribui os jogadores ordenados por OVR em zigue-zague entre os baldes de titulares de cada equipe;
2. **Otimização Local 2-Opt (600 Iterações):** Executa permutações randômicas de pares de jogadores entre equipes distintas, avaliando uma função de custo multiobjetivo:

$$\text{Custo} = 0.6 \times \Delta\text{OVR}_{\text{titulares}} + 0.4 \times \Delta\text{OVR}_{\text{total}} + \text{Penalidade}_{\text{tática}}$$

Onde a penalidade tática assegura que nenhum time fique desprovido de zagueiros ou atacantes.

### 5.2 Formação Tática Oficial da Quadra do IFBA (1-2-2-1) e Vagas Abertas
A formação oficial é rigorosamente constituída por 6 slots táticos:
- **1 GOL:** `pos-gol` (Base do gol, destacado com moldura dourada);
- **2 ZAG:** `pos-zag-e` e `pos-zag-d` (Linha defensiva);
- **2 ALA:** `pos-ala-e` e `pos-ala-d` (Transição pelas beiradas);
- **1 ATA:** `pos-ata` (Comando ofensivo centralizado).

Quando uma equipe possui menos de 6 atletas em quadra (por exemplo, 4 ou 5 atletas em sorteios de contingente reduzido), a aplicação **mantém a estrutura tática completa** e desenha nos postos faltantes **slots tracejados de vaga aberta** (`.slot-photo.empty`), exibindo o nome da posição no centro (ex.: `ALA`) e a etiqueta inferior `Vago ALA`.

### 5.3 Tratamento Flexível de Goleiros (Três Modos Operacionais)
- **Modo Com Goleiro Fixo (`com`):** Aloca 1 goleiro natural do elenco por time. Excedentes com posição secundária de linha atuam na linha;
- **Modo Sem Goleiro Fixo (`sem-rodizio`):** O gol é revezado ciclicamente entre todos os jogadores de linha do próprio time a cada partida;
- **Modo Goleiro Externo (`sem-externo`):** O gol é confiado a goleiros convidados de fora da turma, deixando todos os atletas do elenco livres para atuar na linha.

### 5.4 Motor de Revezamento Individual
O motor calcula as substituições rodada a rodada respeitando a regra de ouro:
> *"Atleta convidado no banco de reservas reveza obrigatoriamente com outro atleta convidado em quadra. Caso não haja outro convidado no time, o revezamento é realizado com atleta fixo."*

---

<div style="page-break-after: always;"></div>

## 6. ELENCO OFICIAL INTEGRADO DA TURMA DE ADS (35 INTEGRANTES)

O elenco do sistema reflete fielmente os discentes matriculados no 4º semestre de ADS do IFBA Campus Eunápolis, acrescidos da docente avaliadora como Cartão Especial de Diretoria Técnica:

> 📌 **Origem dos Dados e Contexto de Testes:**  
> A lista de atletas abaixo foi extraída a partir da lista oficial de estudantes do SUAP (IFBA Eunápolis) para permitir testes em escala real do algoritmo combinatório e simulação realista de presença. Os desenvolvedores oficiais do software são os **5 discentes autores** (**Paulo Amaral, Victor Hugo, Kauan Bento, Francisco António e Yan Lacerda**), enquanto os demais estudantes compõem a base demonstrativa de dados esportivos.

| Nº | Nome Oficial do Atleta | Apelido | Pos. | OVR | Pé | Status |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| 1 | Ana Cristina Oliveira Linhares | Profª Cris Linhares | MEI/ATA | 85 | R | Mensalista (Docente) |
| 2 | Kauan Bento Cerqueira | Bento | ATA/ALA | 81 | L | Mensalista |
| 3 | Francisco Simão Escrita António | Chico Muralha | ZAG/ALA | 78 | R | Mensalista |
| 4 | Paulo César Barreto Amaral | Capitão Paulo | GOL/ZAG | 78 | R | Mensalista (Goleiro 1) |
| 5 | João Vitor Souza de Abreu | JV Artilheiro | ATA/ALA | 78 | R | Mensalista |
| 6 | Luís Roberto Barbosa Braga Almeida | Roberto Matador | ATA/ALA | 78 | R | Mensalista |
| 7 | Marcelo Oliveira Campos | Marcelo Brocador | ATA/ALA | 78 | R | Mensalista |
| 8 | Ricardo Germano Westfal Souza | Germano Foguete | ATA/ALA | 78 | R | Mensalista |
| 9 | Victor Hugo Santana Sousa | Victor | MEI/ALA | 77 | R | Mensalista |
| 10 | Ellen Cristina Ferreira Bispo | Ellen Goleadora | ATA/ALA | 76 | R | Mensalista |
| 11 | Ícaro Rodrigues Pacheco | Muralha Ícaro | GOL/ZAG | 76 | L | Mensalista (Goleiro 2) |
| 12 | Isaac Carvalho Paternostro | Isaac Maestro | MEI/ALA | 76 | R | Mensalista |
| 13 | Jhon Abner Santos Almeida | Luva de Ouro Abner | GOL/ZAG | 75 | R | Mensalista (Goleiro 3) |
| 14 | Lucas de Oliveira Figueiredo | Lucas Fig | ZAG/ALA | 75 | R | Mensalista |
| 15 | Marcelo Henrique Noronha Brito | Brito Xerife | ZAG/ALA | 75 | R | Mensalista |
| 16 | Yan Cristiano Oliveira Lacerda | Yan Flecha | ALA/MEI | 75 | LR | Mensalista |
| 17 | Alejandro de Lima Costa | Alejandro Raio | ALA/ATA | 74 | L | Convidado |
| 18 | Ana Beatriz de Andrade Casiano | Bia Domínio | MEI/ALA | 74 | R | Mensalista |
| 19 | Daniel da Silva Souza | Gato Daniel | GOL/ALA | 74 | R | Convidado (Goleiro 4) |
| 20 | Daniele Soares de Araujo | Dani Caneta | ALA/ATA | 74 | R | Mensalista |
| 21 | Guilherme Pereira Coelho | Coelho da Zaga | ZAG/ALA | 74 | R | Convidado |
| 22 | Ian Marcos Rocha Santos | Ian Visão | MEI/ALA | 74 | R | Mensalista |
| 23 | José Henrique Araújo Ravani | Ravani Tranca | ZAG/ALA | 74 | R | Mensalista |
| 24 | Luis Gustavo Silva Melo | Gustavo Pifador | ZAG/ALA | 74 | R | Mensalista |
| 25 | Maria Eduarda Lima Silveira | Duda Régua | ALA/MEI | 74 | R | Mensalista |
| 26 | Pedro Wandrey Barbosa Xavier | Pedro Bala | ALA/ATA | 74 | R | Mensalista |
| 27 | Raylla Bianka Ferreira Dias | Raylla Drible | ALA/ATA | 74 | L | Mensalista |
| 28 | Alaine Santos da Silva | Alaine Turbina | ALA/MEI | 73 | R | Convidado |
| 29 | Eduardo Moreira Santos Barreto | Dudu Seguro | ZAG/ALA | 73 | R | Convidado |
| 30 | Jefferson Conceição dos Santos | Jeff Cadência | MEI/ALA | 73 | R | Convidado |
| 31 | João Batista Vieira Carvalho Júnior | JB Batista | ZAG/ALA | 73 | R | Mensalista |
| 32 | Jorvane Pereira dos Santos | Jorvane Motor | MEI/ALA | 73 | R | Mensalista |
| 33 | Karine Vitoria Rodrigues | Karine Classe | MEI/ALA | 73 | R | Convidado |
| 34 | Lucas Souza Santos | Lucas Souza | ALA/MEI | 73 | L | Mensalista |
| 35 | Queteli Tourinho de Oliveira | Queteli Veloz | ALA/MEI | 73 | R | Mensalista |

---

<div style="page-break-after: always;"></div>

## 7. INTERFACE GRÁFICA E TELAS REAIS DO SISTEMA (CAPTURAS REAIS)

As imagens a seguir substituem integralmente os antigos esboços conceituais da Etapa 1, comprovando a implementação funcional, a estética refinada estilo EA Sports FC / FUTBIN e a conformidade técnica da aplicação executada no servidor local:

### 7.1 Catálogo de Cartas FUT com Ordenação e Estrelas de Drible
O catálogo exibe os 35 atletas ordenados por padrão pelo maior Overall (`OVR 85` &rarr; `81` &rarr; `78` ...), munido de seletor dinâmico de ordenação e estrelas calculadas pelo atributo técnico de Drible (DRI):

![Catálogo de Cartas FUT com Ordenação](docs/screenshots/01_catalogo_cartas_fut.png)
*Figura 1 – Catálogo oficial de Cartas FUT com ordenação decrescente por OVR, estrelas dinâmicas de fintas e legenda explicativa.*

---

### 7.2 Lista de Presença e Painel de Configuração do Baba
Painel onde o organizador marca a presença dos atletas, seleciona o número de equipes (2 a 5 times), a modalidade de goleiro e a distribuição de excedentes:

![Setup de Presença e Configuração do Baba](docs/screenshots/05_setup_presenca_sorteio.png)
*Figura 2 – Tela de seleção de atletas confirmados, configuração da modalidade de goleiro e acionamento do algoritmo de sorteio.*

---

### 7.3 Prancheta Tática 1-2-2-1 com Slots Ativos e Destaque do Goleiro
Campo tático oficial do IFBA Eunápolis com a formação estrita 1-2-2-1, moldura dourada no goleiro (`.slot-gk`) e abas interativas de alternância entre as equipes:

![Campo Tático 1-2-2-1 com Goleiro](docs/screenshots/02_campo_tatico_1221.png)
*Figura 3 – Prancheta tática do Time A estruturada no formato oficial 1-2-2-1 (1 GOL, 2 ZAG, 2 ALA, 1 ATA) sem posições inexistentes.*

---

### 7.4 Comportamento Tático com Elenco Reduzido (Vagas Abertas Tracejadas)
Demonstração da solução de engenharia para times desfalcados: a formação 1-2-2-1 mantém suas 6 posições fixas, desenhando círculos tracejados elegantes nos postos vazios:

![Campo Tático com Vagas Vazias Tracejadas](docs/screenshots/03_campo_vagas_vazias_5jogadores.png)
*Figura 4 – Equipe atuando com 5 atletas em quadra: exibição da vaga aberta tracejada com a sigla ALA e a etiqueta 'Vago ALA'.*

---

### 7.5 Modo Sem Goleiro Fixo (Rodízio Interno no Gol)
Exibição do campo com o banner do rodízio no gol e a escalação do atleta sorteado para atuar debaixo das traves naquela partida específica:

![Campo Tático no Modo Rodízio Interno](docs/screenshots/04_campo_modo_rodizio_goleiro.png)
*Figura 5 – Campo tático no modo 'sem-rodizio', indicando o rodízio interno de goleiros entre os jogadores da própria equipe.*

---

### 7.6 Cronograma de Partidas do Rodízio com Detalhamento de Trocas
Grade de confrontos sequenciais da sessão com cards contendo atletas em quadra, atletas no banco e as tags semânticas de substituição:

![Cronograma de Partidas e Revezamento](docs/screenshots/06_cronograma_partidas_rodizio.png)
*Figura 6 – Cronograma sequencial de jogos gerado pelo motor de rodízio com escalações e tags de trocas de jogadores.*

---

<div style="page-break-after: always;"></div>

## 8. MECANISMOS DE VALIDAÇÃO, SEGURANÇA E RECUPERAÇÃO LOCAL

### 8.1 Autenticação Bcrypt e Controle de Sessão
- As senhas cadastradas são processadas via `password_hash($senha, PASSWORD_DEFAULT)` gerando hashes BCRYPT de 60 caracteres;
- As sessões utilizam cookies com flags de segurança `HttpOnly` ativadas para proteção contra ataques XSS;
- As credenciais de login são validadas de forma segura por `password_verify($senha, $hash)`.

### 8.2 Proteção contra Injeção SQL via Prepared Statements
Todas as transações de leitura, escrita, atualização e deleção utilizam consultas parametrizadas do driver PDO (`$pdo->prepare()`), com desativação deliberada de prepared statements emulados:
```php
$options = [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    PDO::ATTR_EMULATE_PREPARES => false,
];
```

### 8.3 Fluxo de Recuperação de Senha com Exibição Local (Ambiente de Testes)
Para permitir que discentes e avaliadores testem plenamente a recuperação de conta em ambiente local (sem servidor SMTP configurado):
1. O usuário digita o e-mail cadastrado na aba "Esqueci a Senha";
2. A API gera um código criptográfico de 6 dígitos via `random_int(100000, 999999)` e registra no MySQL com validade de 15 minutos;
3. Em ambiente local (`localhost` ou `127.0.0.1`), a API retorna o código diretamente no payload JSON com uma mensagem visual destacada, permitindo testar a redefinição de senha imediatamente;
4. Ao submeter a nova senha com o código correto, a API valida a expiração via SQL, grava o novo hash Bcrypt e invalida o código utilizado.

---

<div style="page-break-after: always;"></div>

## 9. RELATÓRIO E CASOS DE TESTES AUTOMATIZADOS

A integridade do sistema foi validada por meio de suítes de testes automatizados com **100% de aprovação**:

| Teste | Suíte / Módulo | Entrada / Condição Testada | Resultado Esperado | Status |
| :---: | :--- | :--- | :--- | :---: |
| **CT01** | `teste_api.php` | Conexão PDO MySQL na porta 3306 | Conexão ativa e 6 tabelas acessíveis | ✅ **PASSOU** |
| **CT02** | `teste_api.php` | Login `admin@chico.bet` + `admin123` | Sessão autenticada (HTTP 200 OK) | ✅ **PASSOU** |
| **CT03** | `teste_api.php` | Login com senha incorreta | Acesso negado e log registrado (HTTP 401) | ✅ **PASSOU** |
| **CT04** | `teste_api.php` | Cadastro com e-mail inválido (`sem_arroba`) | Rejeição por validação (HTTP 400) | ✅ **PASSOU** |
| **CT05** | `teste_api.php` | Cadastro com e-mail duplicado | Bloqueio por duplicidade (HTTP 409) | ✅ **PASSOU** |
| **CT06** | `teste_api.php` | Formulário com campos em branco | Erro semântico de campo obrigatório | ✅ **PASSOU** |
| **CT07** | `teste_api.php` | Redefinição de senha com hash | Senha atualizada no banco MySQL | ✅ **PASSOU** |
| **CT08** | `teste_api.php` | Inserção de atleta via API REST (POST) | Registro gravado na tabela `jogadores` | ✅ **PASSOU** |
| **CT09** | `teste_api.php` | Consulta de atleta por chave primária (GET)| Atributos e Overall retornados | ✅ **PASSOU** |
| **CT10** | `teste_api.php` | Atualização de notas e foto (PUT) | Registro modificado com sucesso | ✅ **PASSOU** |
| **CT11** | `teste_api.php` | Exclusão de registro de atleta (DELETE) | Atleta removido da tabela SQL | ✅ **PASSOU** |
| **CT12** | `teste-sorteio.js` | Alocação de 1 goleiro natural por equipe | Goleiros nos slots GOL de cada time | ✅ **PASSOU** |
| **CT13** | `teste-sorteio.js` | Prioridade para goleiros convidados | Times recebem goleiro de fora | ✅ **PASSOU** |
| **CT14** | `teste-sorteio.js` | Modo sem goleiro fixo (`sem-rodizio`) | Ciclo uniforme de rodízio interno | ✅ **PASSOU** |
| **CT15** | `teste-sorteio.js` | Limite de 24 atletas em quadra | Geração estrita de 4 times de 6 | ✅ **PASSOU** |
| **CT16** | `teste-sorteio.js` | Goleiro excedente atuando na linha | Atleta alocado conforme posição secundária | ✅ **PASSOU** |
| **CT17** | `teste-sorteio.js` | Rodízio com 4 e 5 equipes | Nenhuma equipe disputa partidas seguidas | ✅ **PASSOU** |
| **CT18** | `teste-sorteio.js` | Rodízio com 3 equipes | Repetição controlada com flag `jogamSeguidas` | ✅ **PASSOU** |
| **CT19** | `teste-sorteio.js` | Distribuição equilibrada de reservas | Diferença de médias de OVR minimizada | ✅ **PASSOU** |
| **CT20** | `teste-sorteio.js` | Fila de espera e contadores de ausência | Incremento de `jogosForaSeguidos` | ✅ **PASSOU** |
| **CT21** | `teste-sorteio.js` | Encaixe de posições oficiais 1-2-2-1 | Priorização: principal &rarr; secundária | ✅ **PASSOU** |
| **CT22** | `teste-sorteio.js` | Estresse: 30 sorteios com 28 atletas | Diferença média máxima de apenas 0.29 OVR | ✅ **PASSOU** |
| **CT23** | `teste-sorteio.js` | Regra de troca: Convidado ⇆ Convidado | Convidado no banco reveza com convidado | ✅ **PASSOU** |
| **CT24** | `teste-sorteio.js` | Regra de troca: Convidado ⇆ Fixo | Sem outro convidado, reveza com fixo | ✅ **PASSOU** |
| **CT25** | `teste_recuperacao` | Cadastro de usuário temporário | Inserção correta na tabela `usuarios` | ✅ **PASSOU** |
| **CT26** | `teste_recuperacao` | Solicitação de código local de 6 dígitos | Código numérico retornado na resposta | ✅ **PASSOU** |
| **CT27** | `teste_recuperacao` | Tentativa com código incorreto | Rejeição por código inválido (HTTP 400) | ✅ **PASSOU** |
| **CT28** | `teste_recuperacao` | Redefinição com código correto | Senha redefinida e hash gravado | ✅ **PASSOU** |
| **CT29** | `teste_recuperacao` | Login com a nova senha redefinida | Autenticação bem-sucedida (HTTP 200) | ✅ **PASSOU** |

---

<div style="page-break-after: always;"></div>

## 10. CHECKLIST DE USABILIDADE E ACESSIBILIDADE

- [x] **Responsividade Multiplataforma:** Leiaute fluido e utilizável tanto em celulares de 360px quanto em monitores Full HD (1080p).
- [x] **Aderência ao Padrão FIFA/FUT:** Cartas com design visual idêntico ao EA Sports FC, com bandeiras de nacionalidade, escudos de time e estatísticas oficiais.
- [x] **Prancheta Tática Adaptativa:** O campo desenha sempre os 6 slots fixos da formação 1-2-2-1, destacando vagas abertas com círculos tracejados quando faltam atletas.
- [x] **Feedback Visual Não Bloqueante:** Notificações toast estilizadas e modais esportivos substituindo os antiquados alertas nativos `alert()` e `confirm()`.
- [x] **Controle de Emojis:** Interface limpa sem emojis decorativos informais, preservando exclusivamente o ícone de luva (🧤) como identificador semântico de goleiros.
- [x] **Prevenção de Erros de Operação:** Botões de ação crítica com diálogo de confirmação prévio e verificação de integridade antes da exclusão.

---

<div style="page-break-after: always;"></div>

## 11. CONCLUSÃO E TRABALHOS FUTUROS

O projeto **Chico B.E.T** alcança sua versão final plenamente consolidado como uma aplicação web full-stack profissional, estável e testada. 

As recomendações pedagógicas da docente **Profª Ana Cristina Oliveira Linhares** foram cumpridas integralmente: a sigla B.E.T foi explicitada desde a primeira linha, os requisitos foram rigorosamente segregados em Funcionais e Não Funcionais, os rascunhos conceituais foram substituídos por capturas reais do sistema em execução, e a arquitetura foi documentada com precisão de engenharia de software.

Como evolução futura da solução, planeja-se:
1. **Transformação em PWA (Progressive Web App):** Habilitando instalação no celular e funcionamento offline durante as partidas na quadra poliesportiva;
2. **Módulo de Súmula Eletrônica ao Vivo:** Registro de gols, assistências e cartões em tempo real diretamente pelos mesários do baba;
3. **Ranking Histórico de Estatísticas (Hall da Fama da Turma):** Acúmulo de estatísticas temporada a temporada, gerando rankings de artilharia, melhor goleiro e premiações simbólicas.

---

## 12. REFERÊNCIAS BIBLIOGRÁFICAS

1. **PRESSMAN, Roger S.; MAXIM, Bruce R.** *Engenharia de Software: Uma Abordagem Profissional.* 8. ed. Porto Alegre: AMGH, 2016.
2. **SOMMERVILLE, Ian.** *Engenharia de Software.* 10. ed. São Paulo: Pearson Education do Brasil, 2019.
3. **W3C (World Wide Web Consortium).** *HTML5 & CSS3 Web Standards Recommendations.* Disponível em: <https://www.w3.org/>.
4. **PHP GROUP.** *PHP 8.2 Documentation & PDO Driver Manual.* Disponível em: <https://www.php.net/manual/pt_BR/>.
5. **ORACLE CORPORATION.** *MySQL 8.0 Reference Manual.* Disponível em: <https://dev.mysql.com/doc/>.
6. **EA SPORTS.** *EA Sports FC 25 Ultimate Team Ratings & Chemistry System.* Electronic Arts Inc., 2024.

---
**Instituto Federal de Educação, Ciência e Tecnologia da Bahia — Campus Eunápolis**  
*Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS)*  
*Eunápolis - BA, Novembro de 2026.*
