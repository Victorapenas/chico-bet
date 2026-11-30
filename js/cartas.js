/**
 * cartas.js — Renderização das cartas estilo EA Sports FC / FUTBIN
 *
 * Cada carta exibe:
 * - OVR e Posição no canto superior esquerdo
 * - Foto recortada (ou placeholder neutro com iniciais)
 * - Nome do atleta em caixa alta
 * - 6 atributos oficiais PT-BR: RIT, FIN, PAS, DRI, DEF, FIS
 * - Badges de Nacionalidade (Bandeira do Brasil ou Angola), Cidade de Origem e Escudo IFBA
 * - Barra meta no rodapé com Perna dominante e OVR
 */

var filtroPosicao = "TODOS";
var filtroBusca = "";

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

  var html = "";
  for (var i = 0; i < lista.length; i++) {
    html += montarCartaHTML(lista[i]);
  }
  grid.innerHTML = html;
}

function montarCartaHTML(j) {
  var tier = tierDaCarta(j.ovr);
  var temFoto = j.foto && j.foto.trim() !== "";
  var s = j.stats;

  var bandeira = htmlBandeira(j.bandeira);
  var escudo = htmlEscudoTime(j.time);
  var origem = j.origem || "Eunápolis";
  var pernaLabel = j.perna === "L" ? "L" : (j.perna === "LR" ? "LR" : "R");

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
      '<div class="stat-item"><span class="stat-num">' + s.rit + '</span><span class="stat-abbr">RIT</span></div>' +
      '<div class="stat-item"><span class="stat-num">' + s.dri + '</span><span class="stat-abbr">DRI</span></div>' +
      '<div class="stat-item"><span class="stat-num">' + s.fin + '</span><span class="stat-abbr">FIN</span></div>' +
      '<div class="stat-item"><span class="stat-num">' + s.def + '</span><span class="stat-abbr">DEF</span></div>' +
      '<div class="stat-item"><span class="stat-num">' + s.pas + '</span><span class="stat-abbr">PAS</span></div>' +
      '<div class="stat-item"><span class="stat-num">' + s.fis + '</span><span class="stat-abbr">FIS</span></div>' +
    '</div>' +
    '<div class="card-badges-row">' +
      bandeira +
      '<span class="card-origin-tag" title="Origem: ' + origem + '">' + origem + '</span>' +
      escudo +
      '<span class="card-cat-badge cat-' + (j.categoria || 'mensalista') + '">' + (j.categoria === 'convidado' ? 'Conv.' : 'Mensal.') + '</span>' +
    '</div>' +
    '<div class="card-meta-pill">' +
      '<span class="meta-foot">' + pernaLabel + '</span>' +
      '<span>4★</span>' +
      '<span class="meta-ovr-tag">' + j.ovr + '</span>' +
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

  // 1. Atualiza elenco local e LocalStorage
  var lista = carregarJogadores().filter(function(j) { return j.id !== id; });
  guardarJogadores(lista);

  // 2. Executa exclusão no banco de dados relacional MySQL via API REST
  if (typeof window !== "undefined" && window.location.protocol.startsWith("http")) {
    fetch("api/jogadores.php?id=" + encodeURIComponent(id), {
      method: "DELETE"
    }).catch(function(err) {
      console.warn("Aviso ao remover via API:", err);
    });
  }

  fecharModalExclusao();
  renderizarCartas();
  if (typeof renderizarPresenca === "function") renderizarPresenca();
  atualizarDashboard();
  notify("Atleta " + nome + " removido com sucesso.");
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
