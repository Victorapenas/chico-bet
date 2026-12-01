/**
 * ============================================================================
 * PROJETO CHICO B.E.T — BALANCEAMENTO ESTRATÉGICO DE TIMES (IFBA EUNÁPOLIS)
 * CURSO: ANÁLISE E DESENVOLVIMENTO DE SISTEMAS — 4º SEMESTRE
 * DISCIPLINA: PROGRAMAÇÃO WEB | DOCENTE: PROFª ANA CRISTINA LINHARES
 * ============================================================================
 * 
 * ARQUIVO: js/cartas.js
 * CAMADA: Visualização Gamificada de Cartas e Catálogo FUT (FUT Cards UI)
 * 
 * RESPONSÁVEIS / ESTUDANTES:
 * - Luís Roberto Barbosa Braga Almeida & Ellen Cristina Ferreira Bispo
 *   -> O que quiseram fazer: Desenvolveram o catálogo gamificado de cartas dos 35 atletas
 *      no padrão visual EA Sports FC / FUTBIN. Implementaram:
 *      1. Ordenação inteligente por padrão (Maior OVR primeiro) e opções de ordenação
 *         (Maior/Menor OVR, A-Z, Z-A, Posição e Fintas/Drible);
 *      2. Cálculo dinâmico das estrelas de Fintas/Drible (1★ a 5★) a partir do atributo DRI,
 *         dando significado técnico real e tooltip explicativo ao selo de habilidades;
 *      3. Badges de nacionalidade, cidade de origem, categoria e perna dominante;
 *      4. Modal de confirmação profissional para exclusão segura de atletas.
 * ============================================================================
 */

var filtroPosicao = "TODOS";
var filtroBusca = "";
var filtroOrdem = "ovr-desc"; // Padrão FUT: Maior OVR primeiro

/**
 * Calcula as estrelas de Fintas / Habilidade de Drible (1★ a 5★).
 * No EA Sports FC / FIFA Ultimate Team, as estrelas avaliam o repertório técnico
 * e drible do jogador, calculadas proporcionalmente ao atributo DRI (Drible):
 * - DRI >= 85: 5★ (Driblador de elite / Fintas de alto nível)
 * - DRI >= 75: 4★ (Fintas avançadas)
 * - DRI >= 60: 3★ (Fintas intermediárias)
 * - DRI >= 45: 2★ (Drible básico)
 * - DRI < 45:  1★ (Pouco drible)
 */
function calcularEstrelasFintas(stats, ovr) {
  var dri = (stats && typeof stats.dri === "number") ? stats.dri : (ovr || 70);
  if (dri >= 85) return 5;
  if (dri >= 75) return 4;
  if (dri >= 60) return 3;
  if (dri >= 45) return 2;
  return 1;
}

function iniciarCartas() {
  // Filtros por posição
  var pills = document.querySelectorAll(".filter-pill");
  for (var i = 0; i < pills.length; i++) {
    pills[i].addEventListener("click", function(e) {
      for (var j = 0; j < pills.length; j++) pills[j].classList.remove("active");
      e.target.classList.add("active");
      filtroPosicao = e.target.getAttribute("data-pos") || "TODOS";
      renderizarCartas();
    });
  }

  // Campo de busca
  var input = document.getElementById("busca-jogador");
  if (input) {
    input.addEventListener("input", function() {
      filtroBusca = input.value.toLowerCase().trim();
      renderizarCartas();
    });
  }

  // Seletor de ordenação de cartas
  var selectOrdem = document.getElementById("ordem-cartas");
  if (selectOrdem) {
    selectOrdem.addEventListener("change", function() {
      filtroOrdem = selectOrdem.value || "ovr-desc";
      renderizarCartas();
    });
  }

  renderizarCartas();
}

function renderizarCartas() {
  var grid = document.getElementById("grid-cartas");
  if (!grid) return;

  var jogadores = carregarJogadores();

  // Filtragem
  var lista = jogadores.filter(function(j) {
    var okPos = false;
    if (filtroPosicao === "TODOS") {
      okPos = true;
    } else if (filtroPosicao === "MENSALISTA") {
      okPos = (j.categoria || "mensalista") === "mensalista";
    } else if (filtroPosicao === "CONVIDADO") {
      okPos = j.categoria === "convidado";
    } else {
      okPos = j.posicao === filtroPosicao;
    }

    var okNome = filtroBusca === "" ||
      j.nome.toLowerCase().indexOf(filtroBusca) !== -1 ||
      (j.apelido && j.apelido.toLowerCase().indexOf(filtroBusca) !== -1);
    return okPos && okNome;
  });

  if (lista.length === 0) {
    grid.innerHTML = '<div class="empty-state"><h4>Nenhum jogador encontrado</h4><p>Altere os filtros ou cadastre um novo atleta.</p></div>';
    return;
  }

  // Ordenação das cartas (Padrão: Maior OVR primeiro)
  lista.sort(function(a, b) {
    if (filtroOrdem === "ovr-desc") {
      return (b.ovr || 0) - (a.ovr || 0);
    } else if (filtroOrdem === "ovr-asc") {
      return (a.ovr || 0) - (b.ovr || 0);
    } else if (filtroOrdem === "nome-asc") {
      var nomeA = (a.apelido || a.nome || "").toLowerCase();
      var nomeB = (b.apelido || b.nome || "").toLowerCase();
      return nomeA.localeCompare(nomeB);
    } else if (filtroOrdem === "nome-desc") {
      var nomeA = (a.apelido || a.nome || "").toLowerCase();
      var nomeB = (b.apelido || b.nome || "").toLowerCase();
      return nomeB.localeCompare(nomeA);
    } else if (filtroOrdem === "fintas-desc") {
      var driA = (a.stats && typeof a.stats.dri === "number") ? a.stats.dri : a.ovr;
      var driB = (b.stats && typeof b.stats.dri === "number") ? b.stats.dri : b.ovr;
      if (driB !== driA) return driB - driA;
      return (b.ovr || 0) - (a.ovr || 0);
    } else if (filtroOrdem === "posicao") {
      var ordemPos = { "GOL": 1, "ZAG": 2, "ALA": 3, "MEI": 4, "ATA": 5 };
      var pA = ordemPos[a.posicao] || 99;
      var pB = ordemPos[b.posicao] || 99;
      if (pA !== pB) return pA - pB;
      return (b.ovr || 0) - (a.ovr || 0);
    }
    return (b.ovr || 0) - (a.ovr || 0);
  });

  var html = "";
  for (var i = 0; i < lista.length; i++) {
    html += montarCartaHTML(lista[i]);
  }
  grid.innerHTML = html;
}

function montarCartaHTML(j) {
  var tier = tierDaCarta(j.ovr);
  var temFoto = j.foto && j.foto.trim() !== "";
  var s = j.stats || {};

  var bandeira = htmlBandeira(j.bandeira);
  var escudo = htmlEscudoTime(j.time);
  var origem = j.origem || "Eunápolis";
  var pernaLabel = j.perna === "L" ? "L" : (j.perna === "LR" ? "LR" : "R");
  var pernaNome = j.perna === "L" ? "Canhoto (Pé Esquerdo)" : (j.perna === "LR" ? "Ambidestro (Ambos os Pés)" : "Destro (Pé Direito)");

  // Cálculo das estrelas com base no atributo de drible
  var estrelas = calcularEstrelasFintas(s, j.ovr);
  var driVal = typeof s.dri === "number" ? s.dri : j.ovr;

  return '<div class="fut-card ' + tier + '">' +
    '<div class="card-actions">' +
      '<button class="card-act-btn" onclick="editarJogador(\'' + j.id + '\')" title="Editar">&#9998;</button>' +
      '<button class="card-act-btn act-del" onclick="excluirJogador(\'' + j.id + '\')" title="Excluir">&times;</button>' +
    '</div>' +
    '<div class="card-rating">' +
      '<div class="card-ovr">' + j.ovr + '</div>' +
      '<div class="card-pos">' + j.posicao + (j.posicaoSecundaria ? '<span style="font-size:0.55rem; opacity:0.85; display:block; letter-spacing:0.5px;">/' + j.posicaoSecundaria + '</span>' : '') + '</div>' +
    '</div>' +
    '<div class="card-photo' + (temFoto ? '' : ' no-photo') + '"' +
      (temFoto ? '' : ' data-initials="' + iniciais(j.nome) + '"') + '>' +
      (temFoto ? '<img src="' + j.foto + '" alt="' + j.nome + '" loading="lazy">' : '') +
    '</div>' +
    '<div class="card-name">' +
      '<div class="card-player-name">' + (j.apelido || j.nome) + '</div>' +
    '</div>' +
    '<div class="card-stats">' +
      '<div class="stat-item"><span class="stat-num">' + (s.rit || 70) + '</span><span class="stat-abbr">RIT</span></div>' +
      '<div class="stat-item"><span class="stat-num">' + (s.dri || 70) + '</span><span class="stat-abbr">DRI</span></div>' +
      '<div class="stat-item"><span class="stat-num">' + (s.fin || 70) + '</span><span class="stat-abbr">FIN</span></div>' +
      '<div class="stat-item"><span class="stat-num">' + (s.def || 70) + '</span><span class="stat-abbr">DEF</span></div>' +
      '<div class="stat-item"><span class="stat-num">' + (s.pas || 70) + '</span><span class="stat-abbr">PAS</span></div>' +
      '<div class="stat-item"><span class="stat-num">' + (s.fis || 70) + '</span><span class="stat-abbr">FIS</span></div>' +
    '</div>' +
    '<div class="card-badges-row">' +
      bandeira +
      '<span class="card-origin-tag" title="Origem: ' + origem + '">' + origem + '</span>' +
      escudo +
      '<span class="card-cat-badge cat-' + (j.categoria || 'mensalista') + '">' + (j.categoria === 'convidado' ? 'Conv.' : 'Mensal.') + '</span>' +
    '</div>' +
    '<div class="card-meta-pill">' +
      '<span class="meta-foot" title="Perna Dominante: ' + pernaNome + '">Pé: ' + pernaLabel + '</span>' +
      '<span class="meta-skills" title="Fintas / Habilidade: ' + estrelas + ' estrelas (calculado pelo atributo Drible DRI ' + driVal + ')">' + estrelas + '★ Fintas</span>' +
      '<span class="meta-ovr-tag" title="Overall Geral: ' + j.ovr + '">' + j.ovr + ' OVR</span>' +
    '</div>' +
  '</div>';
}

// Variável para armazenar o atleta selecionado para exclusão
var atletaParaExcluir = null;

function excluirJogador(id) {
  var lista = carregarJogadores();
  var j = null;
  for (var i = 0; i < lista.length; i++) {
    if (lista[i].id === id) {
      j = lista[i];
      break;
    }
  }

  if (!j) return;
  atletaParaExcluir = j;

  var modal = document.getElementById("modal-confirm-exclusao");
  var cardPreview = document.getElementById("confirm-atleta-card");
  if (cardPreview) {
    var temFoto = j.foto && j.foto.trim() !== "";
    var fotoHtml = temFoto
      ? '<img src="' + j.foto + '" style="width: 48px; height: 48px; border-radius: 50%; object-fit: cover; border: 2px solid var(--gold);">'
      : '<div style="width: 48px; height: 48px; border-radius: 50%; background: #27272a; border: 2px dashed var(--gold); display: flex; align-items: center; justify-content: center; font-weight: bold; font-family: var(--font-display); color: var(--gold); font-size: 1.1rem;">' + iniciais(j.nome) + '</div>';

    cardPreview.innerHTML = fotoHtml +
      '<div style="flex: 1;">' +
        '<div style="font-weight: 700; color: #fff; font-size: 0.95rem;">' + j.nome + (j.apelido && j.apelido !== j.nome ? ' <span style="color: var(--gold);">("' + j.apelido + '")</span>' : '') + '</div>' +
        '<div style="font-size: 0.8rem; color: var(--text-gray); display: flex; gap: 8px; align-items: center; margin-top: 3px;">' +
          '<span class="pos-badge pos-' + j.posicao + '">' + j.posicao + '</span>' +
          '<span>OVR: <strong style="color: var(--gold);">' + j.ovr + '</strong></span>' +
          '&bull; <span>' + (j.origem || 'IFBA') + '</span>' +
        '</div>' +
      '</div>';
  }

  if (modal) modal.classList.add("active");
}

function fecharModalExclusao() {
  var modal = document.getElementById("modal-confirm-exclusao");
  if (modal) modal.classList.remove("active");
  atletaParaExcluir = null;
}

function confirmarExclusaoAtleta() {
  if (!atletaParaExcluir) return;
  var id = atletaParaExcluir.id;
  var nome = atletaParaExcluir.nome;

  function concluirExclusaoLocal() {
    var lista = carregarJogadores().filter(function(j) { return j.id !== id; });
    if (typeof atualizarCacheLocalJogadores === "function") {
      atualizarCacheLocalJogadores(lista);
    } else {
      guardarJogadores(lista);
    }

    fecharModalExclusao();
    renderizarCartas();
    if (typeof renderizarPresenca === "function") renderizarPresenca();
    atualizarDashboard();
    notify("Atleta " + nome + " removido do banco de dados.");
  }

  // Executa exclusão no banco de dados relacional MySQL via API REST antes de atualizar o cache local
  if (typeof backendJogadoresAtivo === "function" && backendJogadoresAtivo() && typeof excluirJogadorNoBanco === "function") {
    var btnConfirmar = document.getElementById("btn-executar-exclusao");
    var textoOriginal = btnConfirmar ? btnConfirmar.textContent : "Confirmar Exclusão";
    if (btnConfirmar) {
      btnConfirmar.disabled = true;
      btnConfirmar.textContent = "Excluindo...";
    }

    excluirJogadorNoBanco(id)
      .then(function() {
        concluirExclusaoLocal();
      })
      .catch(function(err) {
        console.error("Erro ao excluir atleta no banco MySQL:", err);
        alert("Não foi possível excluir o atleta do banco de dados: " + (err && err.message ? err.message : "erro desconhecido"));
      })
      .finally(function() {
        if (btnConfirmar) {
          btnConfirmar.disabled = false;
          btnConfirmar.textContent = textoOriginal;
        }
      });
    return;
  }

  concluirExclusaoLocal();
}

// Inicializa os manipuladores do modal de confirmação profissional
document.addEventListener("DOMContentLoaded", function() {
  var btnCancelar = document.getElementById("btn-cancelar-exclusao");
  var btnFecharX = document.getElementById("btn-fechar-confirm-modal");
  var btnConfirmar = document.getElementById("btn-executar-exclusao");
  var modal = document.getElementById("modal-confirm-exclusao");

  if (btnCancelar) btnCancelar.addEventListener("click", fecharModalExclusao);
  if (btnFecharX) btnFecharX.addEventListener("click", fecharModalExclusao);
  if (btnConfirmar) btnConfirmar.addEventListener("click", confirmarExclusaoAtleta);

  if (modal) {
    modal.addEventListener("click", function(e) {
      if (e.target === modal) fecharModalExclusao();
    });
  }
});
