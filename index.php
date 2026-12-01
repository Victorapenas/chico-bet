<?php
/**
 * index.php — Ponto de Entrada PHP do Chico B.E.T
 * IFBA Campus Eunápolis (ADS - 4º Semestre)
 *
 * Funciona no XAMPP (Apache) ou servidor embutido: php -S localhost:8000
 */

require_once __DIR__ . '/api/db.php';

$jogadoresIniciais = [];
try {
    $pdo = Database::getConnection();
    $stmt = $pdo->query("SELECT * FROM jogadores ORDER BY ovr DESC, nome ASC");
    while ($row = $stmt->fetch()) {
        $jogadoresIniciais[] = [
            'id' => $row['id'],
            'nome' => $row['nome'],
            'apelido' => $row['apelido'],
            'posicao' => $row['posicao'],
            'posicaoSecundaria' => $row['posicao_secundaria'],
            'perna' => $row['perna'],
            'status' => $row['status'],
            'categoria' => $row['categoria'],
            'origem' => $row['origem'],
            'pais' => $row['pais'],
            'bandeira' => $row['bandeira'],
            'time' => $row['time_origem'],
            'foto' => $row['foto'],
            'stats' => [
                'rit' => (int)$row['rit'],
                'fin' => (int)$row['fin'],
                'pas' => (int)$row['pas'],
                'dri' => (int)$row['dri'],
                'def' => (int)$row['def'],
                'fis' => (int)$row['fis']
            ],
            'ovr' => (int)$row['ovr'],
            'jogosForaSeguidos' => (int)$row['jogos_fora_seguidos'],
            'vezesNoGol' => (int)$row['vezes_no_gol']
        ];
    }
} catch (Exception $e) {
    $dataFile = __DIR__ . '/data/jogadores.json';
    if (file_exists($dataFile)) {
        $conteudo = file_get_contents($dataFile);
        $jogadoresIniciais = json_decode($conteudo, true) ?: [];
    }
}
?>
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Chico B.E.T — O Baba da Quadra do IFBA Eunápolis (PHP)</title>

  <!-- Tipografia: Inter (UI) e Rajdhani (display / números FIFA) -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Rajdhani:wght@600;700;800&display=swap" rel="stylesheet">

  <!-- CSS Modular -->
  <link rel="stylesheet" href="css/variaveis.css">
  <link rel="stylesheet" href="css/base.css">
  <link rel="stylesheet" href="css/componentes.css">
  <link rel="stylesheet" href="css/cartas-fut.css">
  <link rel="stylesheet" href="css/sorteio.css?v=2">
  <link rel="stylesheet" href="css/responsivo.css">
  <script>
    // Injeção de dados sincronizados diretamente pelo PHP
    window.ELENCO_PHP = <?php echo json_encode($jogadoresIniciais, JSON_UNESCAPED_UNICODE); ?>;
    window.BACKEND_PHP_ATIVO = true;
  </script>
</head>
<body>

  <!-- Header / Barra Superior (estilo FUTBIN) -->
  <header class="site-header">
    <div class="container">
      <div class="header-inner">
        <a href="javascript:void(0)" class="logo" data-tela="inicio">
          <div class="logo-badge">CB</div>
          <div>
            <div class="logo-name">CHICO <span>B.E.T</span></div>
            <div class="logo-sub">IFBA CAMPUS EUNÁPOLIS &bull; PHP BACKEND</div>
          </div>
        </a>

        <nav style="display: flex; align-items: center; gap: 12px;">
          <ul class="main-nav">
            <li><button class="nav-btn active" data-tela="inicio">Início</button></li>
            <li><button class="nav-btn" data-tela="elenco">Elenco &amp; Cartas</button></li>
            <li><button class="nav-btn" data-tela="setup">Sortear Baba</button></li>
            <li><button class="nav-btn" data-tela="historico">Sorteios Salvos <span id="nav-historico-count" class="nav-count-badge" style="display:none;">0</span></button></li>
          </ul>

          <!-- Autenticação / Perfil -->
          <button class="btn btn-sm btn-secondary" id="btn-auth-header">Entrar</button>
          <div id="auth-usuario-logado" style="display:none;" class="auth-user-badge">
            <span>Olá, <strong id="auth-nome-usuario">Admin</strong></span>
            <button class="btn btn-ghost btn-sm" id="btn-logout-header" style="padding:2px 6px; font-size:0.75rem; border:none; color:var(--text-gray);" title="Sair do sistema">Sair</button>
          </div>
        </nav>
      </div>
    </div>
  </header>

  <!-- Conteúdo Principal SPA -->
  <main class="container">

    <!-- 1. TELA INICIAL (DASHBOARD) -->
    <section id="v-inicio" class="view active">
      <div class="hero">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px; margin-bottom: 6px;">
          <span style="font-size: 0.75rem; font-weight: 700; color: var(--gold); letter-spacing: 1px; text-transform: uppercase;">
            Plataforma de Sorteio Esportivo &bull; IFBA Eunápolis
          </span>
          <span style="background:rgba(78, 140, 255, 0.15); border:1px solid #4e8cff; color:#93c5fd; font-size:0.7rem; font-weight:700; padding:2px 8px; border-radius:4px;">
            PHP 8.2 + MySQL / PDO
          </span>
        </div>
        <h2>Gestão de Elenco &amp; Sorteio Balanceado de Equipes</h2>
        <p>
          Sistema para organização de partidas amadoras na quadra poliesportiva do IFBA Eunápolis.
          Forma equipes equilibradas por OVR, respeita posições principais e secundárias, oferece três modos de goleiro e gera rodízio automático de times.
        </p>
        <div class="hero-actions">
          <button class="btn btn-primary btn-lg" data-tela="setup">Sortear Times do Baba</button>
          <button class="btn btn-secondary btn-lg" data-tela="elenco">Ver Cartas do Elenco</button>
          <button class="btn btn-ghost btn-lg" id="btn-novo-jogador-hero">Cadastrar Atleta</button>
        </div>
      </div>

      <!-- Atalho do Último Sorteio Salvo -->
      <div id="dash-ultimo-sorteio" style="display:none; margin-bottom:20px;"></div>

      <!-- Informação da Quadra do IFBA -->
      <div class="info-bar">
        <strong>Regra da Quadra:</strong> Equipes configuráveis (3, 4, 5 times), limite de 24 atletas titulares em quadra. Excedente distribuído como reservas dos times ou fila de espera.
      </div>

      <!-- Métricas do Elenco -->
      <div class="stats-row">
        <div class="stat-box">
          <div class="stat-value" id="dash-total">0</div>
          <div class="stat-label">Atletas Cadastrados</div>
        </div>
        <div class="stat-box">
          <div class="stat-value" id="dash-media" style="color: var(--gold);">0</div>
          <div class="stat-label">Média Geral de Overall (OVR)</div>
        </div>
        <div class="stat-box">
          <div class="stat-value" id="dash-goleiros" style="color: var(--red);">0</div>
          <div class="stat-label">Goleiros no Elenco</div>
        </div>
        <div class="stat-box">
          <div class="stat-value" id="dash-linha" style="color: var(--green);">0</div>
          <div class="stat-label">Jogadores de Linha</div>
        </div>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 14px; flex-wrap: wrap; gap: 10px;">
        <button class="btn btn-ghost btn-sm" id="btn-reset-elenco">Restaurar Elenco Oficial do IFBA</button>
        <span style="font-size: 0.78rem; color: var(--text-dark);">Persistência via PHP + Banco de Dados MySQL (PDO)</span>
      </div>
    </section>

    <!-- 2. TELA DE ELENCO & CARTAS -->
    <section id="v-elenco" class="view">
      <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 14px; margin-bottom: 20px;">
        <div>
          <h2 style="font-family: var(--font-display); font-size: 1.8rem; font-weight: 800;">Catálogo de Cartas FUT</h2>
          <p style="color: var(--text-gray); font-size: 0.88rem;">Visualização no padrão EA Sports FC com atributos técnicos, nacionalidade e cidade de origem.</p>
        </div>
        <button class="btn btn-primary" id="btn-novo-jogador">Cadastrar Atleta</button>
      </div>

      <!-- Barra de Filtros, Ordenação e Busca -->
      <div class="toolbar">
        <div style="display: flex; gap: 12px; flex-wrap: wrap; align-items: center;">
          <div class="search-field" style="flex: 1; min-width: 240px;">
            <input type="text" id="busca-jogador" placeholder="Buscar atleta por nome ou apelido...">
          </div>
          <div class="sort-field" style="display: flex; align-items: center; gap: 8px;">
            <label for="ordem-cartas" style="font-size: 0.82rem; color: var(--text-gray); font-weight: 600; white-space: nowrap;">Ordenar por:</label>
            <select id="ordem-cartas" style="background: var(--bg-card); border: 1px solid var(--border); color: var(--text-white); padding: 8px 12px; border-radius: var(--radius-sm); font-size: 0.85rem; outline: none; cursor: pointer;">
              <option value="ovr-desc" selected>🏆 Maior OVR (Padrão FUT)</option>
              <option value="ovr-asc">🔻 Menor OVR</option>
              <option value="nome-asc">🔤 Nome (A - Z)</option>
              <option value="nome-desc">🔤 Nome (Z - A)</option>
              <option value="fintas-desc">★ Fintas / Drible (Mais Habilidosos)</option>
              <option value="posicao">⚽ Posição Tática (GOL - ATA)</option>
            </select>
          </div>
        </div>

        <div class="filter-row">
          <button class="filter-pill active" data-pos="TODOS">Todos</button>
          <button class="filter-pill" data-pos="MENSALISTA">Mensalistas</button>
          <button class="filter-pill" data-pos="CONVIDADO">Convidados</button>
          <button class="filter-pill" data-pos="GOL">Goleiros (GOL)</button>
          <button class="filter-pill" data-pos="ZAG">Zagueiros (ZAG)</button>
          <button class="filter-pill" data-pos="ALA">Alas (ALA)</button>
          <button class="filter-pill" data-pos="MEI">Meio-Campo (MEI)</button>
          <button class="filter-pill" data-pos="ATA">Atacantes (ATA)</button>
        </div>

        <div style="font-size: 0.78rem; color: var(--text-gray); background: rgba(255, 255, 255, 0.03); border: 1px solid var(--border); padding: 6px 12px; border-radius: 6px; display: flex; align-items: center; gap: 6px; flex-wrap: wrap;">
          <span style="color: var(--gold); font-weight: 700;">💡 Legenda das Cartas:</span>
          <span><strong>Pé:</strong> Perna Dominante (R = Destro, L = Canhoto) &bull; <strong>★ Fintas:</strong> Nível de habilidade de 1★ a 5★ (calculado pelo atributo Drible DRI) &bull; <strong>OVR:</strong> Pontuação Geral</span>
        </div>
      </div>

      <!-- Grade de Cartas -->
      <div class="cards-grid" id="grid-cartas">
        <!-- Renderizado dinamicamente via cartas.js -->
      </div>
    </section>

    <!-- 3. TELA DE SETUP E SORTEIO -->
    <section id="v-setup" class="view">
      <div class="setup-wrap">
        <div style="margin-bottom: 18px;">
          <h2 style="font-family: var(--font-display); font-size: 1.8rem; font-weight: 800;">Lista de Presença &amp; Sorteio</h2>
          <p style="color: var(--text-gray); font-size: 0.88rem;">Marque os jogadores presentes na quadra hoje e clique no botão para sortear os times.</p>
        </div>

        <!-- Atalho para Sorteios Salvos -->
        <div id="setup-atalho-salvos" class="setup-atalho-salvos" style="display:none;"></div>

        <!-- Painel de Configurações do Sorteio -->
        <div class="info-bar" style="background:var(--bg-card); border-left:4px solid var(--gold); padding:16px; margin-bottom:18px;">
          <div style="font-weight:700; font-size:0.95rem; color:var(--text-white); margin-bottom:12px;">
            Opções do Baba (Opcional)
          </div>

          <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:14px;">
            <!-- Quantidade de Times -->
            <div>
              <label class="form-label" for="cfg-num-times">Quantidade de Times:</label>
              <select id="cfg-num-times" class="form-input">
                <option value="2">2 Times</option>
                <option value="3">3 Times</option>
                <option value="4" selected>4 Times (Padrão 24)</option>
                <option value="5">5 Times</option>
                <option value="6">6 Times</option>
              </select>
            </div>

            <!-- Tamanho do Time -->
            <div>
              <label class="form-label" for="cfg-tamanho-time">Atletas por Time em Quadra:</label>
              <select id="cfg-tamanho-time" class="form-input">
                <option value="5">5 Atletas (1 Gol + 4 Linha)</option>
                <option value="6" selected>6 Atletas (1 Gol + 5 Linha - IFBA)</option>
                <option value="7">7 Atletas (FUT 7)</option>
              </select>
            </div>

            <!-- Modo de Goleiro -->
            <div>
              <label class="form-label" for="cfg-modo-goleiro">Modo de Goleiro:</label>
              <select id="cfg-modo-goleiro" class="form-input">
                <option value="com" selected>Com Goleiro (Goleiros fixos do elenco)</option>
                <option value="sem-rodizio">Sem Goleiro (Rodízio entre os jogadores do time)</option>
              </select>
            </div>

            <!-- Tratamento de Excedente -->
            <div>
              <label class="form-label" for="cfg-excedente">Jogadores Excedentes:</label>
              <select id="cfg-excedente" class="form-input">
                <option value="reservas" selected>Reservas dos Times (Todos jogam no revezamento)</option>
                <option value="fila">Fila de Espera (Prioridade por histórico)</option>
              </select>
            </div>
          </div>

          <!-- Sugestão Inteligente de Times baseada nos atletas presentes -->
          <div id="box-sugestao-times" style="margin-top:14px;"></div>
        </div>

        <div class="quick-bar">
          <div class="quick-count">
            <span>Confirmados: </span>
            <span class="count" id="count-presentes">0</span>
            <span id="count-previsao" style="font-size: 0.82rem; color: var(--text-gray); margin-left: 10px;"></span>
          </div>
          <div class="quick-actions">
            <button class="btn btn-secondary btn-sm" id="btn-marcar-todos">Marcar Todos</button>
            <button class="btn btn-ghost btn-sm" id="btn-desmarcar-todos">Desmarcar Todos</button>
          </div>
        </div>

        <!-- Lista de Presença -->
        <div class="check-list" id="lista-presenca">
          <!-- Renderizado dinamicamente -->
        </div>

        <div style="margin-top: 18px;">
          <button class="btn btn-primary btn-lg btn-block" id="btn-executar-sorteio">
            SORTEAR EQUIPES EQUILIBRADAS
          </button>
        </div>
      </div>
    </section>

    <!-- 4. TELA DE RESULTADOS & CAMPO TÁTICO ESTILO 7A0 -->
    <section id="v-resultado" class="view">
      <div class="results-wrap">
        <div class="result-bar">
          <div>
            <h2 style="font-family: var(--font-display); font-size: 1.8rem; font-weight: 800;">Resultado do Sorteio</h2>
            <div id="balance-status-text" style="font-size: 0.88rem; color: var(--text-gray); margin-top: 2px;"></div>
          </div>
          <div class="result-bar-actions">
            <button class="btn btn-secondary btn-sm" data-tela="setup">Voltar e Mudar Presença</button>
            <button class="btn btn-primary btn-sm" id="btn-refazer-sorteio">Sortear Novamente</button>
          </div>
        </div>

        <!-- Box de Avisos do Sorteio -->
        <div id="avisos-sorteio-wrap" style="margin-bottom:16px;"></div>

        <!-- Abas para alternar o time visível no campo -->
        <div class="field-tabs" id="field-tabs-wrap">
          <!-- Preenchido dinamicamente via sorteio-ui.js -->
        </div>

        <!-- Seletor de Rodada do Revezamento para visualização no campo -->
        <div id="field-rounds-wrap" class="field-round-selector"></div>

        <!-- CAMPO TÁTICO ESTILO 7A0 (7a0.com.br) -->
        <div class="pitch-wrap">
          <div class="pitch">
            <div class="pitch-midline"></div>
            <div class="pitch-circle"></div>
            <div class="pitch-spot"></div>
            <div class="pitch-area-top"></div>
            <div class="pitch-area-bot"></div>
            <div class="pitch-small-bot"></div>

            <!-- Slots dos atletas posicionados no campo -->
            <div id="pitch-slots"></div>
          </div>
        </div>

        <!-- Resumo dos Times em Cards (Titulares + Reservas) -->
        <h4 style="font-family: var(--font-display); font-size: 1.2rem; font-weight: 800; margin-bottom: 12px;">Escalação das Equipes</h4>
        <div class="teams-grid" id="teams-grid-wrap">
          <!-- Preenchido dinamicamente -->
        </div>

        <!-- Fila de Espera (se houver) -->
        <div id="fila-espera-wrap" style="margin-bottom:20px; display:none;"></div>

        <!-- Rodízio de Partidas do Baba -->
        <div class="bench-section" id="partidas-rodizio-wrap" style="margin-bottom:20px;">
          <div class="bench-head" id="cronograma-head" style="flex-wrap:wrap; gap:10px;">
            <div>
              <h4>Cronograma de Partidas &bull; Rodízio de Times Inteiros</h4>
              <span id="cronograma-subtitulo" style="font-size:0.8rem; color:var(--text-gray);">Descanso automático após cada partida</span>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-toggle-cronograma" aria-expanded="true">
              Minimizar &#9652;
            </button>
          </div>
          <div id="grid-partidas-geradas" style="display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:10px;"></div>
        </div>

        <!-- Ações do Rodapé -->
        <div class="result-footer" style="display:flex; gap:10px; justify-content:center; flex-wrap:wrap;">
          <button class="btn btn-primary btn-lg" id="btn-whats">Copiar e Compartilhar no WhatsApp</button>
          <button class="btn btn-secondary btn-lg" id="btn-fechar-baba" style="background:#0f766e; border-color:#14b8a6; color:#fff;">
            Salvar Sorteio
          </button>
          <button class="btn btn-secondary btn-lg" data-tela="historico">Ver Sorteios Salvos</button>
          <button class="btn btn-ghost btn-lg" data-tela="elenco">Ver Todas as Cartas</button>
        </div>
      </div>
    </section>

    <!-- 5. TELA DE SORTEIOS SALVOS (HISTÓRICO PERSISTENTE) -->
    <section id="v-historico" class="view">
      <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 14px; margin-bottom: 20px;">
        <div>
          <h2 style="font-family: var(--font-display); font-size: 1.8rem; font-weight: 800;">Sorteios Salvos</h2>
          <p style="color: var(--text-gray); font-size: 0.88rem;">Acesse e reabra qualquer sorteio salvo mesmo após sair da tela ou reiniciar o site.</p>
        </div>
        <button class="btn btn-primary" data-tela="setup">Novo Sorteio</button>
      </div>
      <div id="lista-sorteios-salvos" class="hist-list-wrap">
        <!-- Renderizado dinamicamente via sorteio-ui.js -->
      </div>
    </section>

  </main>

  <!-- MODAL DE CADASTRO E EDIÇÃO DE ATLETA -->
  <div class="modal-bg" id="modal-cadastro">
    <div class="modal-panel">
      <div class="modal-head">
        <h3 id="modal-titulo">Cadastrar Atleta</h3>
        <button class="modal-close" id="modal-fechar">&times;</button>
      </div>

      <form id="form-jogador">
        <!-- Foto / Upload -->
        <div class="photo-upload-area">
          <img src="" alt="Foto" class="photo-thumb" id="photo-preview">
          <div style="flex: 1;">
            <label class="form-label">Foto do Atleta:</label>
            <input type="file" id="player-photo" accept="image/*" class="form-input" style="padding: 4px;">
            <span style="font-size: 0.72rem; color: var(--text-dark);">Se não possuir foto, o sistema aplicará um placeholder neutro com as iniciais.</span>
          </div>
        </div>

        <!-- Dados Básicos -->
        <div class="form-grid">
          <div class="form-group">
            <label class="form-label" for="player-name-in">Nome Completo *</label>
            <input type="text" id="player-name-in" class="form-input" placeholder="Ex: Victor Hugo" required>
          </div>
          <div class="form-group">
            <label class="form-label" for="player-nick-in">Apelido na Quadra</label>
            <input type="text" id="player-nick-in" class="form-input" placeholder="Ex: Victor">
          </div>
        </div>

        <!-- Posições Principal e Secundária -->
        <div class="form-grid">
          <div class="form-group">
            <label class="form-label" for="player-pos">Posição Principal *</label>
            <select id="player-pos" class="form-input">
              <option value="GOL">Goleiro (GOL)</option>
              <option value="ZAG">Zagueiro (ZAG)</option>
              <option value="ALA">Ala / Lateral (ALA)</option>
              <option value="MEI" selected>Meio-Campo (MEI)</option>
              <option value="ATA">Atacante (ATA)</option>
            </select>
          </div>
          <div class="form-group">
            <label class="form-label" for="player-pos-sec">Posição Secundária (Opcional)</label>
            <select id="player-pos-sec" class="form-input">
              <option value="">Nenhuma / Apenas Principal</option>
              <option value="GOL">Goleiro (GOL)</option>
              <option value="ZAG">Zagueiro (ZAG)</option>
              <option value="ALA">Ala / Lateral (ALA)</option>
              <option value="MEI">Meio-Campo (MEI)</option>
              <option value="ATA">Atacante (ATA)</option>
            </select>
          </div>
        </div>

        <div class="form-grid">
          <div class="form-group">
            <label class="form-label" for="player-perna-in">Perna Dominante</label>
            <select id="player-perna-in" class="form-input">
              <option value="R">Destro (R)</option>
              <option value="L">Canhoto (L)</option>
              <option value="LR">Ambidestro (LR)</option>
            </select>
          </div>
          <div class="form-group">
            <label class="form-label" for="player-cat-in">Status no Baba</label>
            <select id="player-cat-in" class="form-input">
              <option value="mensalista" selected>Mensalista (Prioridade)</option>
              <option value="convidado">Convidado / Diarista</option>
            </select>
          </div>
        </div>

        <!-- Cidade de Origem e País -->
        <div class="form-grid">
          <div class="form-group">
            <label class="form-label" for="player-origem-in">Cidade Natal / Origem</label>
            <input type="text" id="player-origem-in" class="form-input" placeholder="Ex: Porto Seguro, Eunápolis, Luanda...">
          </div>
          <div class="form-group">
            <label class="form-label" for="player-pais-in">País / Nacionalidade</label>
            <select id="player-pais-in" class="form-input">
              <option value="BR" selected>Brasil (BR)</option>
              <option value="AO">Angola (AO)</option>
            </select>
          </div>
        </div>

        <!-- Atributos Oficiais EA Sports FC (Escala 1 a 99) -->
        <div class="attrs-panel">
          <div class="attrs-title">
            <span style="font-size: 0.85rem; font-weight: 700; color: var(--text-white); text-transform: uppercase;">
              Atributos Oficiais PT-BR (1 a 99)
            </span>
            <span class="ovr-live">
              OVR: <span id="modal-ovr-live">70</span>
            </span>
          </div>

          <div class="attr-row">
            <span class="attr-label">RIT (Ritmo)</span>
            <input type="range" min="30" max="99" value="70" class="attr-slider" id="attr-rit">
            <span class="attr-value" id="val-rit">70</span>
          </div>
          <div class="attr-row">
            <span class="attr-label">FIN (Chute)</span>
            <input type="range" min="30" max="99" value="70" class="attr-slider" id="attr-fin">
            <span class="attr-value" id="val-fin">70</span>
          </div>
          <div class="attr-row">
            <span class="attr-label">PAS (Passe)</span>
            <input type="range" min="30" max="99" value="70" class="attr-slider" id="attr-pas">
            <span class="attr-value" id="val-pas">70</span>
          </div>
          <div class="attr-row">
            <span class="attr-label">DRI (Drible)</span>
            <input type="range" min="30" max="99" value="70" class="attr-slider" id="attr-dri">
            <span class="attr-value" id="val-dri">70</span>
          </div>
          <div class="attr-row">
            <span class="attr-label">DEF (Defesa)</span>
            <input type="range" min="30" max="99" value="70" class="attr-slider" id="attr-def">
            <span class="attr-value" id="val-def">70</span>
          </div>
          <div class="attr-row">
            <span class="attr-label">FIS (Físico)</span>
            <input type="range" min="30" max="99" value="70" class="attr-slider" id="attr-fis">
            <span class="attr-value" id="val-fis">70</span>
          </div>
        </div>

        <div style="display: flex; justify-content: flex-end; gap: 8px;">
          <button type="button" class="btn btn-secondary" id="btn-cancelar-modal">Cancelar</button>
          <button type="submit" class="btn btn-primary">Salvar Atleta</button>
        </div>
      </form>
    </div>
  </div>

  <!-- Modal de Autenticação (Login & Cadastro) -->
  <div class="modal-bg" id="modal-auth">
    <div class="modal-panel" style="max-width: 440px;">
      <div class="modal-head">
        <h3 id="auth-modal-title">Acesso ao Sistema</h3>
        <button class="modal-close" id="auth-modal-fechar">&times;</button>
      </div>

      <!-- Abas de Login, Cadastro e Esqueci a Senha -->
      <div class="auth-tabs">
        <button type="button" class="auth-tab-btn active" id="tab-login-btn">Entrar</button>
        <button type="button" class="auth-tab-btn" id="tab-reg-btn">Criar Conta</button>
        <button type="button" class="auth-tab-btn" id="tab-esqueci-btn">Esqueci a Senha</button>
      </div>

      <!-- Caixa de Feedback/Alertas -->
      <div id="auth-feedback" class="auth-feedback-box"></div>

      <!-- Formulário de Login -->
      <div id="pane-auth-login">
        <form id="form-login">
          <div class="form-group">
            <label class="form-label" for="login-email">E-mail Cadastrado *</label>
            <input type="email" id="login-email" class="form-input" placeholder="ex: admin@chico.bet" required>
          </div>
          <div class="form-group">
            <label class="form-label" for="login-senha">Senha *</label>
            <input type="password" id="login-senha" class="form-input" placeholder="Sua senha secreta" required>
          </div>
          <div style="font-size: 0.78rem; color: var(--text-gray); margin-bottom: 14px;">
            Acesso administrador: <strong>admin@chico.bet</strong> / senha: <strong>admin123</strong>
          </div>
          <button type="submit" class="btn btn-primary btn-block">Entrar</button>
        </form>
      </div>

      <!-- Formulário de Registro -->
      <div id="pane-auth-registro" style="display: none;">
        <form id="form-registro">
          <div class="form-group">
            <label class="form-label" for="reg-nome">Nome Completo *</label>
            <input type="text" id="reg-nome" class="form-input" placeholder="Seu nome" required>
          </div>
          <div class="form-group">
            <label class="form-label" for="reg-email">E-mail *</label>
            <input type="email" id="reg-email" class="form-input" placeholder="seuemail@exemplo.com" required>
          </div>
          <div class="form-group">
            <label class="form-label" for="reg-senha">Senha (mínimo 6 dígitos) *</label>
            <input type="password" id="reg-senha" class="form-input" placeholder="Mínimo 6 caracteres" required>
          </div>
          <button type="submit" class="btn btn-primary btn-block">Cadastrar Usuário</button>
        </form>
      </div>

      <!-- Formulário de Esquecimento / Recuperação de Senha -->
      <div id="pane-auth-esqueci" style="display: none;">
        <form id="form-esqueci">
          <div class="form-group">
            <label class="form-label" for="esqueci-email">E-mail Cadastrado *</label>
            <div style="display: flex; gap: 8px;">
              <input type="email" id="esqueci-email" class="form-input" placeholder="Digite seu e-mail de acesso" required style="flex: 1;">
              <button type="button" class="btn btn-secondary" id="btn-solicitar-codigo" style="white-space: nowrap; font-size: 0.8rem;">
                Gerar Código
              </button>
            </div>
            <small style="color: var(--text-gray); font-size: 0.75rem; margin-top: 4px; display: block;">
              Em ambiente de desenvolvimento local, o código de recuperação é gerado e exibido diretamente nesta tela.
            </small>
          </div>

          <!-- Banner Local com o Código Simulado -->
          <div id="box-codigo-local" class="local-code-banner" style="display: none;">
            <div class="local-code-tag">Ambiente Local (Simulação de E-mail)</div>
            <p style="margin: 4px 0; font-size: 0.8rem; color: #cbd5e1;">Seu código de segurança foi gerado com sucesso:</p>
            <div class="local-code-val" id="codigo-gerado-display">------</div>
            <div>
              <button type="button" class="btn btn-ghost btn-sm" id="btn-autofill-codigo" style="font-size: 0.78rem;">
                Preencher Código Automaticamente
              </button>
            </div>
          </div>

          <!-- Campos de Confirmação do Código e Nova Senha -->
          <div id="box-campos-nova-senha" style="display: none;">
            <div class="form-group">
              <label class="form-label" for="esqueci-codigo">Código de Verificação (6 dígitos) *</label>
              <input type="text" id="esqueci-codigo" class="form-input" placeholder="Digite o código gerado" maxlength="6" required>
            </div>
            <div class="form-group">
              <label class="form-label" for="esqueci-nova-senha">Nova Senha (mínimo 6 dígitos) *</label>
              <input type="password" id="esqueci-nova-senha" class="form-input" placeholder="Digite sua nova senha secreta" required>
            </div>
            <button type="submit" class="btn btn-primary btn-block">Confirmar e Redefinir Senha</button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- Modal Profissional de Confirmação de Exclusão de Atleta -->
  <div class="modal-bg" id="modal-confirm-exclusao">
    <div class="modal-panel" style="max-width: 440px; border-color: rgba(239, 68, 68, 0.45);">
      <div class="modal-head" style="border-bottom-color: rgba(239, 68, 68, 0.2);">
        <div style="display: flex; align-items: center; gap: 10px;">
          <span style="display: inline-flex; align-items: center; justify-content: center; width: 28px; height: 28px; border-radius: 50%; background: rgba(239, 68, 68, 0.2); color: #ef4444; font-weight: 800;">!</span>
          <h3 style="margin: 0; font-size: 1.1rem; color: #fff;">Confirmar Exclusão</h3>
        </div>
        <button class="modal-close" id="btn-fechar-confirm-modal">&times;</button>
      </div>
      <div style="margin-bottom: 20px;">
        <p style="color: var(--text-gray); font-size: 0.88rem; margin-bottom: 14px;">
          Tem certeza de que deseja remover este atleta do elenco oficial do baba?
        </p>
        <div id="confirm-atleta-card" class="confirm-atleta-card">
          <!-- Card de prévia inserido dinamicamente via JS -->
        </div>
        <div style="background: rgba(239, 68, 68, 0.1); border-left: 3px solid #ef4444; padding: 8px 12px; font-size: 0.78rem; color: #fca5a5; border-radius: 4px;">
          Esta ação removerá o registro do banco de dados relacional e atualizará instantaneamente os cálculos táticos e de rodízio.
        </div>
      </div>
      <div style="display: flex; gap: 10px; justify-content: flex-end;">
        <button type="button" class="btn btn-secondary" id="btn-cancelar-exclusao">Cancelar</button>
        <button type="button" class="btn btn-danger" id="btn-executar-exclusao">Confirmar Exclusão</button>
      </div>
    </div>
  </div>

  <!-- Toast de Notificação -->
  <div class="toast" id="toast"></div>

  <!-- Footer Acadêmico -->
  <footer class="site-footer">
    <div class="container">
      <div style="margin-bottom: 4px;">
        <span class="footer-brand">Chico B.E.T</span> &bull; Projeto de Programação Web — Etapa 3 (Versão Final com Banco SQL)
      </div>
      <div>
        <strong>Instituto Federal da Bahia (IFBA) campus Eunápolis</strong> | ADS — 4º Semestre<br>
        Docente: Ana Cristina Linhares | Discentes: Victor Hugo, Paulo Amaral, Kauan Bento, Francisco António e Yan Lacerda.
      </div>
    </div>
  </footer>

  <!-- Scripts Modulares -->
  <script src="js/utils.js?v=2"></script>
  <script src="js/dados.js"></script>
  <script src="js/navegacao.js?v=2"></script>
  <script src="js/cartas.js?v=2"></script>
  <script src="js/cadastro.js?v=3"></script>
  <script src="sorteio.js"></script>
  <script src="js/sorteio-ui.js?v=8"></script>
  <script src="js/auth.js"></script>
  <script src="js/app.js?v=2"></script>
</body>
</html>
