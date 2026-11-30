/**
 * ============================================================================
 * PROJETO CHICO B.E.T — BALANCEAMENTO ESTRATÉGICO DE TIMES (IFBA EUNÁPOLIS)
 * CURSO: ANÁLISE E DESENVOLVIMENTO DE SISTEMAS — 4º SEMESTRE
 * DISCIPLINA: PROGRAMAÇÃO WEB | DOCENTE: PROFª ANA CRISTINA LINHARES
 * ============================================================================
 * 
 * ARQUIVO: js/sorteio-ui.js
 * CAMADA: Interface do Usuário, Renderização Tática e Controle do Sorteio (UI Layer)
 * 
 * RESPONSÁVEIS / ESTUDANTES:
 * - Kauan Bento Cerqueira (Designer de Interface & Experiência do Usuário - UI/UX)
 *   -> O que quis fazer: Projetou o campo tático 1-2-2-1 responsivo, os slots de jogadores
 *      com fotos e badges de posição, o destaque visual dourado do goleiro e a exibição
 *      elegante de vagas abertas (círculos tracejados) quando o time joga com elenco reduzido.
 * 
 * - Yan Cristiano Oliveira Lacerda (Interatividade DOM, Controles & Escala de Revezamento)
 *   -> O que quis fazer: Implementou os seletores dinâmicos de time e de partida/rodada no campo,
 *      os accordions colapsáveis de substituições por equipe, o compartilhamento da escalação
 *      formatada no WhatsApp e os disparadores de confirmação de presença do elenco.
 * 
 * PADRÃO ARQUITETURAL:
 * - Separação Estrita de Responsabilidades: Não calcula sorteio; consome a API do motor Sorteio
 *   e manipula o DOM do navegador de forma reativa e modular.
 * ============================================================================
 */

var confirmadosIds = new Set();
var goleirosDeForaList = [];
var resultadoAtual = null;
var partidasAtuais = [];
var timeAtivoCampo = 0;
var rodadaAtivaCampo = 0;
var sorteioAtualUid = null;
var sorteioAtualDataSalvo = null;
var cronogramaMinimizado = false;

var STORAGE_KEY_HISTORICO_SORTEIOS = "chico_bet_historico_sorteios";
var MAX_HISTORICO_SORTEIOS = 20;
var historicoMemoriaCache = null;
var localStorageHistoricoFalhou = false;

function iniciarSorteio() {
  var btnTodos = document.getElementById("btn-marcar-todos");
  var btnNenhum = document.getElementById("btn-desmarcar-todos");
  var btnSortear = document.getElementById("btn-executar-sorteio");
  var btnRefazer = document.getElementById("btn-refazer-sorteio");
  var btnWhats = document.getElementById("btn-whats");
  var btnFecharBaba = document.getElementById("btn-fechar-baba");
  var btnToggleCronograma = document.getElementById("btn-toggle-cronograma");
  var btnAddGkFora = document.getElementById("btn-add-gk-fora");

  var cfgModoGoleiro = document.getElementById("cfg-modo-goleiro");
  var cfgNumTimes = document.getElementById("cfg-num-times");
  var cfgTamanho = document.getElementById("cfg-tamanho-time");
  var cfgExcedente = document.getElementById("cfg-excedente");

  if (btnTodos) {
    btnTodos.addEventListener("click", function() {
      carregarJogadores().forEach(function(j) { confirmadosIds.add(j.id); });
      renderizarPresenca();
    });
  }

  if (btnNenhum) {
    btnNenhum.addEventListener("click", function() {
      confirmadosIds.clear();
      renderizarPresenca();
    });
  }

  if (btnAddGkFora) {
    btnAddGkFora.addEventListener("click", adicionarGoleiroDeFora);
  }

  if (cfgModoGoleiro) {
    cfgModoGoleiro.addEventListener("change", function() {
      var box = document.getElementById("box-goleiros-fora");
      if (box) {
        if (cfgModoGoleiro.value === "sem-externo") {
          box.style.border = "1px solid #3b82f6";
          box.style.padding = "10px";
          box.style.borderRadius = "6px";
        } else {
          box.style.border = "none";
          box.style.borderTop = "1px solid var(--border)";
          box.style.padding = "12px 0 0 0";
        }
      }
      renderizarPresenca();
    });
  }

  if (cfgNumTimes) cfgNumTimes.addEventListener("change", renderizarPresenca);
  if (cfgTamanho) cfgTamanho.addEventListener("change", renderizarPresenca);
  if (cfgExcedente) cfgExcedente.addEventListener("change", renderizarPresenca);

  if (btnSortear) btnSortear.addEventListener("click", executarSorteio);
  if (btnRefazer) btnRefazer.addEventListener("click", executarSorteio);
  if (btnWhats) btnWhats.addEventListener("click", compartilharWhatsApp);
  if (btnFecharBaba) btnFecharBaba.addEventListener("click", fecharBabaAtual);
  if (btnToggleCronograma) btnToggleCronograma.addEventListener("click", toggleCronogramaPartidas);

  // Inicializa marcando todos os atletas presentes
  carregarJogadores().forEach(function(j) { confirmadosIds.add(j.id); });

  // Ajusta quantidade de times inicial inteligentemente
  var totalInicial = confirmadosIds.size;
  if (cfgNumTimes) {
    if (totalInicial <= 15) {
      cfgNumTimes.value = "2";
    } else if (totalInicial <= 21) {
      cfgNumTimes.value = "3";
    } else {
      cfgNumTimes.value = "4";
    }
  }

  renderizarPresenca();
  atualizarAtalhosHistorico();
  sincronizarHistoricoComServidor();
}

window.aplicarSugestaoTimes = function(num) {
  var sel = document.getElementById("cfg-num-times");
  if (sel) {
    sel.value = String(num);
    renderizarPresenca();
  }
};

function renderizarPresenca() {
  var container = document.getElementById("lista-presenca");
  var countEl = document.getElementById("count-presentes");
  var prevEl = document.getElementById("count-previsao");
  if (!container) return;

  var jogadores = carregarJogadores();
  var total = confirmadosIds.size;

  var numTimes = parseInt(document.getElementById("cfg-num-times")?.value, 10) || 4;
  var tamanhoTime = parseInt(document.getElementById("cfg-tamanho-time")?.value, 10) || 6;
  var vagasTitulares = numTimes * tamanhoTime;
  var excedente = total > vagasTitulares ? (total - vagasTitulares) : 0;

  if (countEl) countEl.textContent = total;
  if (prevEl) {
    var infoExcedente = excedente > 0
      ? " &bull; <span style='color:var(--gold);'>+" + excedente + " excedente(s)</span>"
      : "";
    prevEl.innerHTML = numTimes + " Times de " + tamanhoTime + " (Vagas: " + vagasTitulares + ")" + infoExcedente;
  }

  // Sugestão Inteligente de Quantidade de Times
  var boxSugestao = document.getElementById("box-sugestao-times");
  if (boxSugestao) {
    var sugestaoIdeal = 2;
    if (total >= 22) sugestaoIdeal = 4;
    else if (total >= 16) sugestaoIdeal = 3;
    else sugestaoIdeal = 2;

    var porTime = numTimes > 0 ? (total / numTimes) : 0;

    if (porTime < 5 && total >= 8 && numTimes > sugestaoIdeal) {
      boxSugestao.innerHTML = '<div style="background:rgba(212,160,23,0.12); border:1px solid var(--gold); border-radius:6px; padding:12px; font-size:0.85rem; color:var(--text-white); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">' +
        '<div>' +
          '<strong style="color:var(--gold);">Sugestão Inteligente:</strong> Você tem <strong>' + total + ' atletas confirmados</strong>. Escolher ' + numTimes + ' times deixará apenas <strong>' + Math.floor(porTime) + ' a ' + Math.ceil(porTime) + ' jogadores por time</strong> na quadra.<br>' +
          '<span style="color:var(--text-gray); font-size:0.8rem;">O recomendado para ter jogo completo 6x6 na quadra é <strong>' + sugestaoIdeal + ' times</strong>.</span>' +
        '</div>' +
        '<button type="button" class="btn btn-primary btn-sm" onclick="aplicarSugestaoTimes(' + sugestaoIdeal + ')">Ajustar para ' + sugestaoIdeal + ' Times</button>' +
      '</div>';
      boxSugestao.style.display = "block";
    } else {
      boxSugestao.innerHTML = '<div style="background:rgba(34,197,94,0.1); border:1px solid rgba(34,197,94,0.3); border-radius:6px; padding:8px 12px; font-size:0.82rem; color:#86efac;">' +
        'Configuração adequada: ' + total + ' atletas divididos em ' + numTimes + ' times (~' + Math.round(porTime) + ' atletas por time).' +
      '</div>';
      boxSugestao.style.display = "block";
    }
  }

  var html = "";
  for (var i = 0; i < jogadores.length; i++) {
    var j = jogadores[i];
    var sel = confirmadosIds.has(j.id);
    var foto = urlFoto(j.foto);
    var cat = j.status || j.categoria || "mensalista";
    var catLabel = cat === "mensalista" ? "Mensalista" : "Convidado";
    var posSecLabel = j.posicaoSecundaria ? " / " + j.posicaoSecundaria : "";

    html += '<div class="check-item ' + (sel ? 'on' : '') + '" onclick="togglePresenca(\'' + j.id + '\')">' +
      '<div class="check-left">' +
        '<div class="check-box">' + (sel ? '&#10003;' : '') + '</div>' +
        '<img src="' + (foto || 'data:image/svg+xml;utf8,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 100 100\' fill=\'%23555b66\'><circle cx=\'50\' cy=\'35\' r=\'20\'/><path d=\'M18 85 C18 60 82 60 82 85 Z\'/></svg>') + '" class="check-avatar" alt="' + j.nome + '">' +
        '<div class="check-info">' +
          '<div class="check-name">' + j.nome + (j.apelido ? ' (' + j.apelido + ')' : '') + '</div>' +
          '<div class="check-meta">' +
            '<span class="pos-badge pos-' + j.posicao + '">' + j.posicao + posSecLabel + '</span>' +
            '<span class="badge-' + cat + '">' + catLabel + '</span>' +
            '<span>' + (j.origem || 'Eunápolis') + '</span>' +
          '</div>' +
        '</div>' +
      '</div>' +
      '<div class="check-ovr">' + j.ovr + '</div>' +
    '</div>';
  }
  container.innerHTML = html;
}

function togglePresenca(id) {
  if (confirmadosIds.has(id)) {
    confirmadosIds.delete(id);
  } else {
    confirmadosIds.add(id);
  }
  renderizarPresenca();
}

function adicionarGoleiroDeFora() {
  var nomeEl = document.getElementById("input-gk-fora-nome");
  var ovrEl = document.getElementById("input-gk-fora-ovr");
  if (!nomeEl) return;

  var nome = nomeEl.value.trim();
  var ovr = parseInt(ovrEl?.value, 10) || 70;

  if (!nome) {
    alert("Informe o nome do goleiro convidado de fora.");
    return;
  }

  goleirosDeForaList.push({
    id: "gk_fora_" + Date.now(),
    nome: nome,
    apelido: nome,
    ovr: ovr,
    posicao: "GOL",
    posicaoSecundaria: null,
    status: "convidado"
  });

  nomeEl.value = "";
  renderizarTagsGoleirosFora();
  notify("Goleiro de fora adicionado: " + nome);
}

function removerGoleiroDeFora(index) {
  goleirosDeForaList.splice(index, 1);
  renderizarTagsGoleirosFora();
}

function renderizarTagsGoleirosFora() {
  var container = document.getElementById("lista-gks-fora-tags");
  if (!container) return;

  if (goleirosDeForaList.length === 0) {
    container.innerHTML = "<span style='font-size:0.75rem; color:var(--text-dark);'>Nenhum goleiro de fora adicionado.</span>";
    return;
  }

  var html = "";
  for (var i = 0; i < goleirosDeForaList.length; i++) {
    var gk = goleirosDeForaList[i];
    html += '<span class="gk-fora-tag">' +
      '🧤 ' + gk.nome + ' (' + gk.ovr + ' OVR)' +
      '<button type="button" onclick="removerGoleiroDeFora(' + i + ')" title="Remover">&times;</button>' +
    '</span>';
  }
  container.innerHTML = html;
}

/**
 * Executa o Sorteio chamando o módulo sorteio.js
 */
function executarSorteio() {
  var todos = carregarJogadores();
  var selecionados = todos.filter(function(j) { return confirmadosIds.has(j.id); });

  if (selecionados.length < 4) {
    alert("Selecione pelo menos 4 atletas para sortear as equipes!");
    return;
  }

  var numTimes = parseInt(document.getElementById("cfg-num-times")?.value, 10) || 4;
  var tamanhoTime = parseInt(document.getElementById("cfg-tamanho-time")?.value, 10) || 6;
  var modoGoleiro = document.getElementById("cfg-modo-goleiro")?.value || "com";
  var excedente = document.getElementById("cfg-excedente")?.value || "reservas";

  var config = {
    numTimes: numTimes,
    tamanhoTime: tamanhoTime,
    modoGoleiro: modoGoleiro,
    excedente: excedente,
    goleirosDeFora: goleirosDeForaList.slice()
  };

  try {
    resultadoAtual = Sorteio.sortearTimes(selecionados, config);
    partidasAtuais = Sorteio.gerarPartidas(resultadoAtual, 8);
    timeAtivoCampo = 0;
    rodadaAtivaCampo = 0;
    sorteioAtualUid = "sorteio_" + Date.now() + "_" + Math.random().toString(36).slice(2, 6);
    sorteioAtualDataSalvo = null;

    renderizarResultados();
    irPara("resultado");
    notify("Baba sorteado com sucesso e rodízio gerado!");
  } catch (err) {
    console.error("Erro ao sortear times:", err);
    alert("Erro ao realizar o sorteio: " + err.message);
  }
}

function renderizarResultados() {
  if (!resultadoAtual) return;

  var statusText = document.getElementById("balance-status-text");
  var avisosContainer = document.getElementById("avisos-sorteio-wrap");
  var tabsContainer = document.getElementById("field-tabs-wrap");
  var roundsWrap = document.getElementById("field-rounds-wrap");
  var cardsContainer = document.getElementById("teams-grid-wrap");
  var filaContainer = document.getElementById("fila-espera-wrap");
  var partidasContainer = document.getElementById("grid-partidas-geradas");

  // 1. Resumo do Equilíbrio
  if (statusText) {
    var diffGeral = (resultadoAtual.diferencaOVR !== undefined ? resultadoAtual.diferencaOVR : (resultadoAtual.equilibrio ? resultadoAtual.equilibrio.diferencaGeral : 0)).toFixed(2);
    var diffTitulares = (resultadoAtual.diferencaTitulares !== undefined ? resultadoAtual.diferencaTitulares : (resultadoAtual.equilibrio ? resultadoAtual.equilibrio.diferencaTitulares : 0)).toFixed(2);
    var seloSalvo = sorteioAtualDataSalvo
      ? ' &bull; <span style="color:#5eead4; font-weight:700;">Salvo em ' + sorteioAtualDataSalvo + '</span>'
      : '';
    statusText.innerHTML = "<strong>Equilíbrio Técnico de OVR:</strong> Diferença geral de apenas <strong>" + diffGeral + " OVR</strong> (Titulares: " + diffTitulares + " OVR)." + seloSalvo;
  }

  // 2. Avisos do Sorteio
  if (avisosContainer) {
    if (resultadoAtual.avisos && resultadoAtual.avisos.length > 0) {
      var avHtml = '<div class="avisos-box">';
      resultadoAtual.avisos.forEach(function(av) {
        var tipo = "warn";
        var icone = "";
        if (av.indexOf("Goleiro") !== -1 || av.indexOf("goleiro") !== -1) {
          tipo = "info";
          icone = "🧤 ";
        }
        avHtml += '<div class="aviso-item ' + tipo + '">' +
          (icone ? '<span class="aviso-icone">' + icone + '</span>' : '') +
          '<div>' + av + '</div>' +
        '</div>';
      });
      avHtml += '</div>';
      avisosContainer.innerHTML = avHtml;
    } else {
      avisosContainer.innerHTML = "";
    }
  }

  // 3. Abas do Campo Tático
  if (tabsContainer) {
    var tabsHtml = "";
    for (var i = 0; i < resultadoAtual.times.length; i++) {
      var t = resultadoAtual.times[i];
      var isActive = (i === timeAtivoCampo);
      var mediaTab = t.mediaOVR !== undefined ? t.mediaOVR : (t.mediaGeral !== undefined ? t.mediaGeral : 0);
      tabsHtml += '<button class="field-tab ' + (isActive ? 'active' : '') + '" onclick="selecionarTimeCampo(' + i + ')">' +
        t.nome + ' (' + mediaTab + ' OVR)' +
      '</button>';
    }
    tabsContainer.innerHTML = tabsHtml;
  }

  // 3.1 Seletor de Rodada do Revezamento para o Time Ativo no Campo
  if (roundsWrap) {
    var timeSel = resultadoAtual.times[timeAtivoCampo];
    if (timeSel && timeSel.escalaRevezamento && timeSel.escalaRevezamento.length > 1 && timeSel.reservas && timeSel.reservas.length > 0) {
      var rHtml = '<span style="font-size:0.75rem; color:var(--text-gray); margin-right:4px;">Partida no Campo:</span>';
      timeSel.escalaRevezamento.forEach(function(r, rIdx) {
        var isRActive = (rIdx === rodadaAtivaCampo);
        var labelR = (rIdx === 0) ? '1ª Partida (Inicial)' : (rIdx + 1) + 'ª Partida (Trocas)';
        rHtml += '<button type="button" class="round-pill ' + (isRActive ? 'active' : '') + '" onclick="selecionarRodadaCampo(' + rIdx + ')">' +
          labelR +
        '</button>';
      });
      roundsWrap.innerHTML = rHtml;
      roundsWrap.style.display = "flex";
    } else {
      roundsWrap.innerHTML = "";
      roundsWrap.style.display = "none";
    }
  }

  // 4. Desenha Campo 7a0 para a rodada selecionada
  desenharCampo7a0(resultadoAtual.times[timeAtivoCampo], rodadaAtivaCampo);

  // 5. Grid de Times, Reservas e Escala de Revezamento
  if (cardsContainer) {
    var html = "";
    for (var j = 0; j < resultadoAtual.times.length; j++) {
      var time = resultadoAtual.times[j];
      var mediaTime = time.mediaOVR !== undefined ? time.mediaOVR : (time.mediaGeral !== undefined ? time.mediaGeral : 0);
      var mediaTit = time.mediaTitulares !== undefined ? time.mediaTitulares : mediaTime;
      var labelGoleiro = (time.goleiro && time.goleiro.nome) 
        ? ('Goleiro: ' + time.goleiro.nome) 
        : (time.goleiroTipo || (time.goleiro && time.goleiro.tipo === 'rodizio' ? 'Rodízio interno no time' : 'Goleiro escalado'));

      html += '<div class="team-box">' +
        '<div class="team-head">' +
          '<div>' +
            '<h4>' + time.nome + '</h4>' +
            '<div style="font-size:0.75rem; color:var(--text-gray);">' + labelGoleiro + '</div>' +
          '</div>' +
          '<div style="text-align:right;">' +
            '<span class="team-ovr">' + mediaTime + ' OVR</span>' +
            '<div style="font-size:0.7rem; color:var(--text-dark);">Titulares: ' + mediaTit + '</div>' +
          '</div>' +
        '</div>' +
        '<div class="team-list">';

      // Atletas do time (jogadores / titulares ordenados taticamente: GOL -> ZAG -> ALA -> ATA)
      var listaTitulares = (time.jogadores || time.titulares || []).slice();
      var ordemPos = { "GOL": 1, "ZAG": 2, "ALA": 3, "MEI": 3, "ATA": 4 };
      listaTitulares.sort(function(a, b) {
        return (ordemPos[a.papel || a.posicao] || 9) - (ordemPos[b.papel || b.posicao] || 9);
      });
      listaTitulares.forEach(function(atleta) {
        var encaixeClass = "encaixe-" + (atleta.encaixe || "principal");
        var encaixeText = atleta.encaixe === "secundaria" ? "Sec" : (atleta.encaixe === "fora" ? "Fora" : "Princ");
        var isGk = atleta.papel === "GOL";
        var cat = (atleta.status === "convidado" || atleta.categoria === "convidado") ? "Convidado" : "Fixo";
        var catClass = (atleta.status === "convidado" || atleta.categoria === "convidado") ? "badge-convidado" : "badge-mensalista";

        html += '<div class="team-row ' + (isGk ? 'gk' : '') + '">' +
          '<div>' +
            '<span class="pos-badge pos-' + (atleta.papel || atleta.posicao) + '" style="font-size:0.65rem; margin-right:6px;">' + (atleta.papel || atleta.posicao) + '</span>' +
            '<strong>' + atleta.nome + '</strong>' +
            '<span class="' + catClass + '" style="font-size:0.6rem; padding:1px 4px; margin-left:4px;">' + cat + '</span>' +
            '<span class="encaixe-badge ' + encaixeClass + '" style="margin-left:4px;">' + encaixeText + '</span>' +
          '</div>' +
          '<span class="team-row-ovr">' + atleta.ovr + '</span>' +
        '</div>';
      });

      html += '</div>';

      // Reservas do Time (se houver)
      if (time.reservas && time.reservas.length > 0) {
        html += '<div class="team-reservas-section">' +
          '<div class="team-reservas-title">Reservas do Time (' + time.reservas.length + ')</div>';
        time.reservas.forEach(function(res, idx) {
          var resCat = (res.status === "convidado" || res.categoria === "convidado") ? "Convidado" : "Fixo";
          var resCatClass = (res.status === "convidado" || res.categoria === "convidado") ? "badge-convidado" : "badge-mensalista";
          html += '<div class="team-row" style="font-size:0.8rem; opacity:0.9;">' +
            '<div>' +
              '<span style="color:var(--gold); font-weight:bold; margin-right:4px;">' + (idx + 1) + 'º</span>' +
              '<span>' + res.nome + ' (' + res.posicao + ')</span>' +
              '<span class="' + resCatClass + '" style="font-size:0.6rem; padding:1px 4px; margin-left:4px;">' + resCat + '</span>' +
            '</div>' +
            '<span style="font-weight:700; color:var(--gold);">' + res.ovr + '</span>' +
          '</div>';
        });
        html += '</div>';
      }

      // Escala de Revezamento Partida a Partida do Time
      if (time.escalaRevezamento && time.escalaRevezamento.length > 1 && time.reservas && time.reservas.length > 0) {
        html += '<div class="escala-revezamento-wrap">' +
          '<button type="button" class="escala-toggle-btn" onclick="toggleEscalaTime(' + j + ')">' +
            '<span>Escala de Revezamento (' + time.escalaRevezamento.length + ' Partidas)</span>' +
            '<span style="font-size:0.7rem; color:var(--gold);">Ver Trocas &#9662;</span>' +
          '</button>' +
          '<div class="escala-conteudo" id="escala-conteudo-' + j + '" style="display:none;">' +
            '<div style="font-size:0.7rem; color:var(--text-gray); margin-bottom:4px;">' +
              'Regra oficial: Convidado reveza com convidado; se não houver, com o fixo. Todos os atletas revezam.' +
            '</div>';

        time.escalaRevezamento.forEach(function(rod, rIdx) {
          html += '<div class="escala-rodada-card">' +
            '<div class="escala-rodada-head">' +
              '<span class="escala-rodada-title">Partida #' + rod.rodadaTime + ' do ' + time.nome + '</span>' +
              '<span style="color:var(--text-gray); font-size:0.7rem;">Média: ' + (rod.mediaQuadra || 0) + ' OVR</span>' +
            '</div>';

          if (rod.trocas && rod.trocas.length > 0) {
            html += '<div style="margin-bottom:4px;">';
            rod.trocas.forEach(function(tr) {
              var trClass = tr.tipo === 'convidado-convidado' ? 'troca-convidado' : (tr.tipo === 'fixo-fixo' ? 'troca-fixo' : 'troca-mista');
              var trLabel = tr.tipo === 'convidado-convidado' ? 'Convidado ⇆ Convidado' : (tr.tipo === 'fixo-fixo' ? 'Fixo ⇆ Fixo' : 'Convidado ⇆ Fixo');
              html += '<div class="troca-tag ' + trClass + '">' +
                '<span>&#8644;</span> ' + tr.descricao + ' <span style="opacity:0.8; font-size:0.65rem;">(' + trLabel + ')</span>' +
              '</div>';
            });
            html += '</div>';
          } else if (rIdx === 0) {
            html += '<div style="font-size:0.7rem; color:#86efac; margin-bottom:4px;">Escalação Inicial da 1ª Partida</div>';
          }

          var nomesQuadra = rod.emQuadra.map(function(q) {
            var catQ = (q.status === 'convidado' || q.categoria === 'convidado') ? 'C' : 'F';
            return q.nome.split(' ')[0] + ' (' + catQ + ')';
          }).join(', ');

          var nomesBanco = rod.noBanco.map(function(b) {
            var catB = (b.status === 'convidado' || b.categoria === 'convidado') ? 'C' : 'F';
            return b.nome.split(' ')[0] + ' (' + catB + ')';
          }).join(', ');

          html += '<div style="font-size:0.72rem; color:var(--text-white);">' +
            '<span class="badge-quadra-lista">Quadra:</span> ' + nomesQuadra + '<br>' +
            '<span class="badge-banco-lista">Banco:</span> ' + (nomesBanco || 'Nenhum') +
          '</div>' +
          '</div>';
        });

        html += '</div></div>';
      }

      html += '</div>';
    }
    cardsContainer.innerHTML = html;
  }

  // 6. Fila de Espera (quando excedente = 'fila')
  if (filaContainer) {
    if (resultadoAtual.espera && resultadoAtual.espera.length > 0) {
      filaContainer.style.display = "block";
      var filaHtml = '<div class="bench-section">' +
        '<div class="bench-head">' +
          '<h4>Fila de Espera Oficial (' + resultadoAtual.espera.length + ' Atletas)</h4>' +
          '<span style="font-size:0.8rem; color:var(--text-gray);">Entram primeiro no próximo baba</span>' +
        '</div><div class="bench-grid">';
      resultadoAtual.espera.forEach(function(esp, k) {
        filaHtml += '<div class="bench-item">' +
          '<div style="display:flex; align-items:center;">' +
            '<div class="bench-order">' + (k + 1) + '</div>' +
            '<div>' +
              '<strong>' + esp.nome + '</strong>' +
              '<div style="font-size:0.75rem; color:var(--text-dark);">' + esp.posicao + ' &bull; ' + (esp.status || 'convidado') + '</div>' +
            '</div>' +
          '</div>' +
          '<span style="font-family:var(--font-display); font-weight:800; color:var(--gold);">' + esp.ovr + ' OVR</span>' +
        '</div>';
      });
      filaHtml += '</div></div>';
      filaContainer.innerHTML = filaHtml;
    } else {
      filaContainer.style.display = "none";
      filaContainer.innerHTML = "";
    }
  }

  // 7. Rodízio de Partidas (com Escalação de Quadra, Banco e Substituições)
  if (partidasContainer && partidasAtuais && partidasAtuais.length > 0) {
    var pGridHtml = "";
    partidasAtuais.forEach(function(p) {
      var seguidasA = Array.isArray(p.jogamSeguidas) ? (p.jogamSeguidas.indexOf(p.timeA) !== -1) : !!p.jogamSeguidas;
      var seguidasB = Array.isArray(p.jogamSeguidas) ? (p.jogamSeguidas.indexOf(p.timeB) !== -1) : false;

      var gkA = p.goleiroTimeA || p.goleiroA || (p.goleiroObjA ? p.goleiroObjA.nome : 'Escalado');
      var gkB = p.goleiroTimeB || p.goleiroB || (p.goleiroObjB ? p.goleiroObjB.nome : 'Escalado');

      // Detalhamento de escalação de quadra, banco e substituições para esta partida
      var infoEscalaHtml = '<div class="partida-escalacao-bloco">';

      // Time A
      if (p.escalacaoA) {
        var quadraA = (p.escalacaoA.emQuadra || []).map(function(j) { return j.nome.split(' ')[0]; }).join(', ');
        var bancoA = (p.escalacaoA.noBanco || []).map(function(j) { return j.nome.split(' ')[0]; }).join(', ');
        infoEscalaHtml += '<div class="escalacao-linha">' +
          '<div><strong style="color:var(--text-white);">' + p.timeA + ':</strong> ' + quadraA + '</div>' +
          (bancoA ? '<div style="color:#fca5a5; font-size:0.68rem;">Banco: ' + bancoA + '</div>' : '') +
        '</div>';
        if (p.escalacaoA.trocas && p.escalacaoA.trocas.length > 0) {
          p.escalacaoA.trocas.forEach(function(tr) {
            var trClass = tr.tipo === 'convidado-convidado' ? 'troca-convidado' : (tr.tipo === 'fixo-fixo' ? 'troca-fixo' : 'troca-mista');
            infoEscalaHtml += '<div class="troca-tag ' + trClass + '" style="font-size:0.65rem; margin-top:2px;">' +
              '&#8644; ' + tr.descricao +
            '</div>';
          });
        }
      }

      // Time B
      if (p.escalacaoB) {
        var quadraB = (p.escalacaoB.emQuadra || []).map(function(j) { return j.nome.split(' ')[0]; }).join(', ');
        var bancoB = (p.escalacaoB.noBanco || []).map(function(j) { return j.nome.split(' ')[0]; }).join(', ');
        infoEscalaHtml += '<div class="escalacao-linha" style="margin-top:4px;">' +
          '<div><strong style="color:var(--text-white);">' + p.timeB + ':</strong> ' + quadraB + '</div>' +
          (bancoB ? '<div style="color:#fca5a5; font-size:0.68rem;">Banco: ' + bancoB + '</div>' : '') +
        '</div>';
        if (p.escalacaoB.trocas && p.escalacaoB.trocas.length > 0) {
          p.escalacaoB.trocas.forEach(function(tr) {
            var trClass = tr.tipo === 'convidado-convidado' ? 'troca-convidado' : (tr.tipo === 'fixo-fixo' ? 'troca-fixo' : 'troca-mista');
            infoEscalaHtml += '<div class="troca-tag ' + trClass + '" style="font-size:0.65rem; margin-top:2px;">' +
              '&#8644; ' + tr.descricao +
            '</div>';
          });
        }
      }

      infoEscalaHtml += '</div>';

      pGridHtml += '<div class="partida-card">' +
        '<div class="partida-head">' +
          '<span class="partida-numero">Partida #' + p.numero + '</span>' +
          '<span>Rodada de Rodízio</span>' +
        '</div>' +
        '<div class="partida-confronto">' +
          '<div class="partida-time-nome">' + p.timeA + (seguidasA ? ' <span class="badge-seguidas">2ª seguida</span>' : '') + '</div>' +
          '<span class="partida-vs">VS</span>' +
          '<div class="partida-time-nome">' + p.timeB + (seguidasB ? ' <span class="badge-seguidas">2ª seguida</span>' : '') + '</div>' +
        '</div>' +
        '<div class="partida-gk-info">' +
          '<div>🧤 <strong>' + p.timeA + ':</strong> ' + gkA + '</div>' +
          '<div>🧤 <strong>' + p.timeB + ':</strong> ' + gkB + '</div>' +
        '</div>' +
        infoEscalaHtml +
      '</div>';
    });
    partidasContainer.innerHTML = pGridHtml;
  }
  aplicarEstadoCronograma();
}

function aplicarEstadoCronograma() {
  var grid = document.getElementById("grid-partidas-geradas");
  var head = document.getElementById("cronograma-head");
  var btn = document.getElementById("btn-toggle-cronograma");
  var totalPartidas = Array.isArray(partidasAtuais) ? partidasAtuais.length : 0;

  if (grid) {
    grid.style.display = cronogramaMinimizado ? "none" : "grid";
  }
  if (head) {
    head.style.marginBottom = cronogramaMinimizado ? "0" : "";
    head.style.paddingBottom = cronogramaMinimizado ? "0" : "";
    head.style.borderBottom = cronogramaMinimizado ? "none" : "";
  }
  if (btn) {
    btn.setAttribute("aria-expanded", cronogramaMinimizado ? "false" : "true");
    btn.innerHTML = cronogramaMinimizado
      ? ("Expandir" + (totalPartidas > 0 ? " (" + totalPartidas + " partidas)" : "") + " &#9662;")
      : "Minimizar &#9652;";
  }
}

function toggleCronogramaPartidas() {
  cronogramaMinimizado = !cronogramaMinimizado;
  aplicarEstadoCronograma();
}

window.selecionarTimeCampo = function(indice) {
  timeAtivoCampo = indice;
  rodadaAtivaCampo = 0;
  renderizarResultados();
};

window.selecionarRodadaCampo = function(rIndex) {
  rodadaAtivaCampo = rIndex;
  renderizarResultados();
};

window.toggleEscalaTime = function(tIdx) {
  var el = document.getElementById("escala-conteudo-" + tIdx);
  if (el) {
    el.style.display = (el.style.display === "none" || !el.style.display) ? "flex" : "none";
  }
};

/**
 * Desenha os atletas do time no Campo Tático — Formação ESTRITA 1-2-2-1
 * 1 GOL | 2 ZAG | 2 ALA | 1 ATA  —  Sem slots vazios, sem MEI.
 */
function desenharCampo7a0(time, rodadaIndex) {
  var pitch = document.getElementById("pitch-slots");
  if (!pitch || !time) return;

  rodadaIndex = rodadaIndex || 0;

  /* 1. Fonte dos atletas */
  var pool = [];
  var reservasRodada = [];

  if (
    time.escalaRevezamento &&
    time.escalaRevezamento[rodadaIndex] &&
    Array.isArray(time.escalaRevezamento[rodadaIndex].emQuadra) &&
    time.escalaRevezamento[rodadaIndex].emQuadra.length > 0
  ) {
    pool = time.escalaRevezamento[rodadaIndex].emQuadra.map(function(j){ return Object.assign({}, j); });
    reservasRodada = (time.escalaRevezamento[rodadaIndex].noBanco || []).slice();
  } else {
    pool = (time.jogadores || time.titulares || []).map(function(j){ return Object.assign({}, j); });
    reservasRodada = (time.reservas || []).slice();
  }

  if (pool.length === 0) {
    pitch.innerHTML = '<div style="color:#aaa;text-align:center;padding:20px;">Nenhum atleta escalado.</div>';
    return;
  }

  function remDo(id) { pool = pool.filter(function(j){ return j.id !== id; }); }

  /* 2. GOL — 1 goleiro obrigatorio */
  var gol = pool.find(function(j){ return j.papel === "GOL"; }) ||
            pool.find(function(j){ return j.posicao === "GOL"; }) ||
            pool.find(function(j){ return j.posicaoSecundaria === "GOL"; });
  if (!gol) {
    gol = pool.slice().sort(function(a,b){
      return ((a.stats&&a.stats.fin)||a.ovr) - ((b.stats&&b.stats.fin)||b.ovr);
    })[0];
  }
  if (gol) {
    gol.papel = "GOL";
    gol.encaixe = gol.posicao==="GOL" ? "principal" : gol.posicaoSecundaria==="GOL" ? "secundaria" : "fora";
    remDo(gol.id);
  }

  /* 3. ATA — 1 centroavante */
  var ata = pool.find(function(j){ return j.papel === "ATA"; }) ||
            pool.find(function(j){ return j.posicao === "ATA"; }) ||
            pool.find(function(j){ return j.posicaoSecundaria === "ATA"; });
  if (!ata) {
    ata = pool.slice().sort(function(a,b){
      return ((b.stats&&b.stats.fin)||b.ovr) - ((a.stats&&a.stats.fin)||a.ovr);
    })[0];
  }
  if (ata) {
    ata.papel = "ATA";
    ata.encaixe = ata.posicao==="ATA" ? "principal" : ata.posicaoSecundaria==="ATA" ? "secundaria" : "fora";
    remDo(ata.id);
  }

  /* 4. ZAG — 2 zagueiros */
  var zags = [];
  // passo 1: posicao principal
  for (var zi=0; zi<pool.length && zags.length<2; zi++) {
    if (pool[zi].posicao === "ZAG") zags.push(pool[zi]);
  }
  // passo 2: posicao secundaria
  for (var zi2=0; zi2<pool.length && zags.length<2; zi2++) {
    if (pool[zi2].posicaoSecundaria === "ZAG" && !zags.some(function(z){ return z.id===pool[zi2].id; }))
      zags.push(pool[zi2]);
  }
  // fallback: maior DEF
  if (zags.length < 2) {
    var byDef = pool.filter(function(j){ return !zags.some(function(z){ return z.id===j.id; }); })
                    .sort(function(a,b){ return ((b.stats&&b.stats.def)||b.ovr)-((a.stats&&a.stats.def)||a.ovr); });
    while (zags.length<2 && byDef.length>0) zags.push(byDef.shift());
  }
  zags = zags.slice(0,2);
  zags.forEach(function(z){
    z.papel = "ZAG";
    z.encaixe = z.posicao==="ZAG" ? "principal" : z.posicaoSecundaria==="ZAG" ? "secundaria" : "fora";
    remDo(z.id);
  });
  if (zags.length===2 && zags[0].perna==="L" && zags[1].perna!=="L") { var tz=zags[0]; zags[0]=zags[1]; zags[1]=tz; }

  /* 5. ALA — 2 alas (restam no pool) */
  var alas = pool.slice(0,2);
  alas.forEach(function(a){
    a.papel = "ALA";
    a.encaixe = (a.posicao==="ALA"||a.posicao==="MEI") ? "principal" :
                (a.posicaoSecundaria==="ALA"||a.posicaoSecundaria==="MEI") ? "secundaria" : "fora";
  });
  if (alas.length===2 && alas[0].perna==="L" && alas[1].perna!=="L") { var ta=alas[0]; alas[0]=alas[1]; alas[1]=ta; }

  /* 6. Monta SEMPRE os 6 slots da formação oficial 1-2-2-1 (se faltar atleta, exibe vaga vazia) */
  var slots = [
    { a: gol,       c: "pos-gol",   lbl: "GOL" },
    { a: zags[0],   c: "pos-zag-e", lbl: "ZAG" },
    { a: zags[1],   c: "pos-zag-d", lbl: "ZAG" },
    { a: alas[0],   c: "pos-ala-e", lbl: "ALA" },
    { a: alas[1],   c: "pos-ala-d", lbl: "ALA" },
    { a: ata,       c: "pos-ata",   lbl: "ATA" }
  ];

  /* 7. Banner banco / rodizio */
  var modoGoleiro = (document.getElementById("cfg-modo-goleiro")||{}).value || "com";
  var html = "";
  if (modoGoleiro === "sem-rodizio") {
    html += '<div class="gk-rodizio-banner">Sem goleiro fixo &bull; Rodizio no gol a cada partida</div>';
  } else if (reservasRodada && reservasRodada.length > 0) {
    var nBanco = reservasRodada.map(function(r){
      return (r.apelido||r.nome.split(" ")[0]) + " (" + (r.papel||r.posicao||"BAN") + ")";
    }).join(", ");
    html += '<div class="gk-rodizio-banner" style="bottom:2%;font-size:0.7rem;">Partida #' +
            (rodadaIndex+1) + ' &bull; Banco: ' + nBanco + '</div>';
  }

  /* 8. Renderiza slots — com Atleta ou Vaga Vazia tracejada */
  for (var i=0; i<slots.length; i++) {
    var s = slots[i];
    var at = s.a;

    if (at) {
      var foto = urlFoto(at.foto);
      var isGk = s.lbl === "GOL";
      var eClass = "encaixe-" + (at.encaixe||"principal");

      html +=
        '<div class="slot ' + s.c + (isGk ? ' slot-gk' : '') + '">' +
          '<div class="slot-photo">' +
            (foto
              ? '<img src="' + foto + '" alt="' + (at.apelido||at.nome) + '">'
              : '<span style="color:#fff;font-size:0.85rem;font-weight:900;display:flex;align-items:center;justify-content:center;height:100%;">' + s.lbl + '</span>'
            ) +
          '</div>' +
          '<div class="slot-tag">' +
            (at.apelido||at.nome.split(" ")[0]) +
            '<span class="tag-ovr">' + at.ovr + '</span>' +
            '<span class="encaixe-badge ' + eClass + '">' + s.lbl + '</span>' +
          '</div>' +
        '</div>';
    } else {
      // Vaga aberta na formação oficial (para times reduzidos)
      html +=
        '<div class="slot ' + s.c + ' slot-vazio">' +
          '<div class="slot-photo empty">' +
            '<span style="color:rgba(255,255,255,0.7);font-size:0.75rem;font-weight:800;display:flex;align-items:center;justify-content:center;height:100%;">' + s.lbl + '</span>' +
          '</div>' +
          '<div class="slot-tag slot-tag-empty">' +
            '<span style="opacity:0.7;font-size:0.65rem;">Vago</span>' +
            '<span class="encaixe-badge" style="background:rgba(255,255,255,0.12);color:rgba(255,255,255,0.75);margin-left:3px;font-size:0.65rem;">' + s.lbl + '</span>' +
          '</div>' +
        '</div>';
    }
  }

  pitch.innerHTML = html;
}

/**
 * Formata data/hora local no padrão DD/MM/AAAA HH:MM
 */
function formatarDataHoraBR(dataObj) {
  var d = dataObj instanceof Date ? dataObj : new Date(dataObj);
  if (isNaN(d.getTime())) d = new Date();
  var pad = function(n) { return n < 10 ? "0" + n : String(n); };
  return pad(d.getDate()) + "/" + pad(d.getMonth() + 1) + "/" + d.getFullYear() + " " + pad(d.getHours()) + ":" + pad(d.getMinutes());
}

/**
 * Compacta um jogador para snapshot persistente, removendo fotos base64 gigantes
 * e mantendo apenas os campos necessários para renderizar campo, cards, rodízio e WhatsApp.
 * As fotos completas são re-hidratadas automaticamente do elenco ao reabrir o sorteio.
 */
function limparSnapshotJogador(j) {
  if (!j || typeof j !== "object") return j;
  var fotoSegura = "";
  if (typeof j.foto === "string" && j.foto.indexOf("data:") !== 0 && j.foto.length <= 300) {
    fotoSegura = j.foto;
  }
  return {
    id: j.id || "",
    nome: j.nome || "",
    apelido: j.apelido || "",
    posicao: j.posicao || "",
    posicaoSecundaria: j.posicaoSecundaria || "",
    papel: j.papel || j.posicao || "",
    encaixe: j.encaixe || "principal",
    status: j.status || j.categoria || "mensalista",
    categoria: j.categoria || j.status || "mensalista",
    ovr: j.ovr || 0,
    foto: fotoSegura
  };
}

/**
 * Sanitização recursiva profunda: garante que NENHUMA foto base64 gigante sobreviva
 * em qualquer nível (incluindo escalaRevezamento[].trocas[].sai/entra e partidas[].escalacaoA/B.trocas)
 */
function sanitizarProfundoParaSalvar(valor, profundidade) {
  profundidade = profundidade || 0;
  if (profundidade > 12 || valor === null || valor === undefined) return valor;
  if (typeof valor === "string") {
    if (valor.indexOf("data:") === 0 && valor.length > 500) return "";
    return valor;
  }
  if (typeof valor !== "object") return valor;
  if (Array.isArray(valor)) {
    return valor.map(function(item) {
      return sanitizarProfundoParaSalvar(item, profundidade + 1);
    });
  }
  // Se parece objeto de jogador (tem nome e posicao/ovr), compacta direto
  if (valor.nome && (valor.posicao !== undefined || valor.ovr !== undefined || valor.papel !== undefined)) {
    return limparSnapshotJogador(valor);
  }
  var out = {};
  Object.keys(valor).forEach(function(k) {
    if (k === "foto" && typeof valor[k] === "string" && (valor[k].indexOf("data:") === 0 || valor[k].length > 300)) {
      out[k] = "";
    } else {
      out[k] = sanitizarProfundoParaSalvar(valor[k], profundidade + 1);
    }
  });
  return out;
}

function limparSnapshotResultado(res) {
  return sanitizarProfundoParaSalvar(res, 0);
}

function limparSnapshotPartidas(partidas) {
  if (!Array.isArray(partidas)) return [];
  return sanitizarProfundoParaSalvar(partidas, 0);
}

/**
 * Re-hidrata fotos dos atletas a partir do elenco atual ao reabrir um sorteio salvo
 */
function hidratarSorteioSalvo(resultado, partidas) {
  var elenco = (typeof carregarJogadores === "function") ? carregarJogadores() : [];
  var mapaPorId = {};
  var mapaPorNome = {};
  elenco.forEach(function(j) {
    if (j.id) mapaPorId[j.id] = j;
    if (j.nome) mapaPorNome[j.nome.toLowerCase()] = j;
  });

  var completarJogador = function(at) {
    if (!at || typeof at !== "object") return at;
    var copia = Object.assign({}, at);
    if (!copia.foto) {
      var ref = (copia.id && mapaPorId[copia.id]) || (copia.nome && mapaPorNome[copia.nome.toLowerCase()]);
      if (ref && ref.foto) copia.foto = ref.foto;
    }
    return copia;
  };

  var resHidratado = Object.assign({}, resultado);
  resHidratado.times = (resHidratado.times || []).map(function(t) {
    var tc = Object.assign({}, t);
    if (Array.isArray(tc.jogadores)) tc.jogadores = tc.jogadores.map(completarJogador);
    if (Array.isArray(tc.titulares)) tc.titulares = tc.titulares.map(completarJogador);
    if (Array.isArray(tc.reservas)) tc.reservas = tc.reservas.map(completarJogador);
    if (tc.goleiro && typeof tc.goleiro === "object") tc.goleiro = completarJogador(tc.goleiro);
    if (!tc.goleiro) {
      var lista = tc.jogadores || tc.titulares || [];
      var gk = lista.find(function(a) { return (a.papel || a.posicao) === "GOL"; });
      if (gk) tc.goleiro = gk;
    }
    if (Array.isArray(tc.escalaRevezamento)) {
      tc.escalaRevezamento = tc.escalaRevezamento.map(function(rod) {
        var rc = Object.assign({}, rod);
        if (Array.isArray(rc.emQuadra)) rc.emQuadra = rc.emQuadra.map(completarJogador);
        if (Array.isArray(rc.noBanco)) rc.noBanco = rc.noBanco.map(completarJogador);
        return rc;
      });
    }
    return tc;
  });
  if (Array.isArray(resHidratado.espera)) {
    resHidratado.espera = resHidratado.espera.map(completarJogador);
  }

  return {
    resultado: resHidratado,
    partidas: Array.isArray(partidas) ? partidas.slice() : []
  };
}

/**
 * Lê o histórico de sorteios salvos do LocalStorage (com fallback em memória se LocalStorage estiver cheio)
 */
function carregarHistoricoSorteios() {
  if (localStorageHistoricoFalhou && Array.isArray(historicoMemoriaCache)) {
    return historicoMemoriaCache.slice();
  }
  try {
    var raw = localStorage.getItem(STORAGE_KEY_HISTORICO_SORTEIOS);
    if (raw) {
      var parsed = JSON.parse(raw);
      if (Array.isArray(parsed)) {
        historicoMemoriaCache = parsed;
        return parsed;
      }
    }
  } catch (e) {}
  return Array.isArray(historicoMemoriaCache) ? historicoMemoriaCache.slice() : [];
}

/**
 * Salva o histórico de sorteios no LocalStorage (mantendo até MAX_HISTORICO_SORTEIOS)
 */
function guardarHistoricoSorteios(lista) {
  var segura = Array.isArray(lista) ? lista.slice(0, MAX_HISTORICO_SORTEIOS) : [];
  historicoMemoriaCache = segura.slice();
  try {
    localStorage.setItem(STORAGE_KEY_HISTORICO_SORTEIOS, JSON.stringify(segura));
    localStorageHistoricoFalhou = false;
    return true;
  } catch (e) {
    // Se estourar cota, reduz mantendo os mais recentes
    while (segura.length > 1) {
      segura.pop();
      try {
        localStorage.setItem(STORAGE_KEY_HISTORICO_SORTEIOS, JSON.stringify(segura));
        historicoMemoriaCache = segura.slice();
        localStorageHistoricoFalhou = false;
        return true;
      } catch (e2) {}
    }
    // Última tentativa: salvar versão mínima sem escalas de revezamento detalhadas
    try {
      var minima = segura.map(function(reg) {
        var r = Object.assign({}, reg);
        if (r.resultado && Array.isArray(r.resultado.times)) {
          r.resultado = Object.assign({}, r.resultado, {
            times: r.resultado.times.map(function(t) {
              var tc = Object.assign({}, t);
              delete tc.escalaRevezamento;
              return tc;
            })
          });
        }
        return r;
      });
      localStorage.setItem(STORAGE_KEY_HISTORICO_SORTEIOS, JSON.stringify(minima));
      localStorageHistoricoFalhou = false;
      return true;
    } catch (e3) {
      localStorageHistoricoFalhou = true;
      console.warn("LocalStorage sem espaço para histórico; usando persistência via MySQL:", e3);
      return false;
    }
  }
}

/**
 * Normaliza um item vindo do MySQL (api/baba.php) para o formato local do histórico
 */
function converterRegistroApiParaLocal(item) {
  var times = Array.isArray(item.times) ? item.times : [];
  return {
    id: "db_" + item.id,
    babaId: Number(item.id),
    dataIso: item.criadoEm || new Date().toISOString(),
    dataFormatada: item.data || formatarDataHoraBR(item.criadoEm || new Date()),
    resultado: {
      times: times,
      espera: [],
      avisos: [],
      numTimes: Number(item.numTimes || times.length),
      tamanhoTime: Number(item.tamanhoTime || 6),
      modoGoleiro: item.modoGoleiro || "com",
      diferencaOVR: Number(item.diferencaOVR || 0),
      diferencaTitulares: Number(item.diferencaTitulares || 0)
    },
    partidas: Array.isArray(item.partidas) ? item.partidas : []
  };
}

/**
 * Sincroniza histórico com o banco MySQL via GET api/baba.php (quando disponível)
 */
function sincronizarHistoricoComServidor() {
  if (typeof fetch !== "function") return;
  try {
    fetch("api/baba.php", { method: "GET" })
      .then(function(resp) {
        if (!resp.ok) return null;
        return resp.json();
      })
      .then(function(dados) {
        if (!dados || dados.status !== "sucesso" || !Array.isArray(dados.historico)) return;
        var locais = carregarHistoricoSorteios();
        var babaIdsLocais = {};
        locais.forEach(function(r) {
          if (r.babaId) babaIdsLocais[Number(r.babaId)] = true;
        });

        var alterou = false;
        dados.historico.forEach(function(itemApi) {
          var bid = Number(itemApi.id);
          if (!babaIdsLocais[bid] && Array.isArray(itemApi.times) && itemApi.times.length > 0) {
            locais.push(converterRegistroApiParaLocal(itemApi));
            babaIdsLocais[bid] = true;
            alterou = true;
          }
        });

        if (alterou) {
          locais.sort(function(a, b) {
            var ta = new Date(a.dataIso || 0).getTime() || 0;
            var tb = new Date(b.dataIso || 0).getTime() || 0;
            return tb - ta;
          });
          guardarHistoricoSorteios(locais);
          atualizarAtalhosHistorico();
          renderizarHistoricoSorteios();
        }
      })
      .catch(function() {});
  } catch (e) {}
}

/**
 * Atualiza badges e atalhos de acesso rápido ao último sorteio salvo (Início, Setup e Navbar)
 */
function atualizarAtalhosHistorico() {
  var historico = carregarHistoricoSorteios();
  var total = historico.length;

  // Badge na barra de navegação
  var navBadge = document.getElementById("nav-historico-count");
  if (navBadge) {
    if (total > 0) {
      navBadge.textContent = String(total);
      navBadge.style.display = "inline-flex";
    } else {
      navBadge.style.display = "none";
    }
  }

  // Card de "Último Sorteio Salvo" na tela inicial
  var dashBox = document.getElementById("dash-ultimo-sorteio");
  if (dashBox) {
    if (total === 0) {
      dashBox.style.display = "none";
      dashBox.innerHTML = "";
    } else {
      var ultimo = historico[0];
      var times = (ultimo.resultado && ultimo.resultado.times) ? ultimo.resultado.times : [];
      var totalAtletas = times.reduce(function(acc, t) {
        return acc + (t.jogadores || t.titulares || []).length + (t.reservas || []).length;
      }, 0);
      var resumoTimes = times.map(function(t) {
        var media = t.mediaOVR !== undefined ? t.mediaOVR : (t.mediaGeral !== undefined ? t.mediaGeral : 0);
        return '<span class="hist-team-pill">' + t.nome + ' (' + media + ' OVR)</span>';
      }).join("");

      dashBox.style.display = "block";
      dashBox.innerHTML =
        '<div class="ultimo-sorteio-card">' +
          '<div class="ultimo-sorteio-info">' +
            '<div class="ultimo-sorteio-kicker">Último Sorteio Salvo &bull; ' + (ultimo.dataFormatada || '') + '</div>' +
            '<h4 style="margin:2px 0 6px 0; font-family:var(--font-display); font-size:1.15rem;">' +
              times.length + ' Times &bull; ' + totalAtletas + ' Atletas Escalados' +
            '</h4>' +
            '<div class="hist-teams-pills">' + resumoTimes + '</div>' +
          '</div>' +
          '<div class="ultimo-sorteio-actions">' +
            '<button type="button" class="btn btn-primary btn-sm" onclick="abrirUltimoSorteioSalvo()">Abrir Último Sorteio</button>' +
            '<button type="button" class="btn btn-secondary btn-sm" data-tela="historico">Ver Todos (' + total + ')</button>' +
          '</div>' +
        '</div>';
    }
  }

  // Barra de atalho na tela de Setup
  var setupBox = document.getElementById("setup-atalho-salvos");
  if (setupBox) {
    if (total === 0) {
      setupBox.style.display = "none";
      setupBox.innerHTML = "";
    } else {
      var ult = historico[0];
      setupBox.style.display = "flex";
      setupBox.innerHTML =
        '<div><strong>Sorteio salvo disponível:</strong> último salvo em ' + (ult.dataFormatada || '') + ' (' + total + ' no histórico)</div>' +
        '<div style="display:flex; gap:8px; flex-wrap:wrap;">' +
          '<button type="button" class="btn btn-primary btn-sm" onclick="abrirUltimoSorteioSalvo()">Abrir Último Sorteio</button>' +
          '<button type="button" class="btn btn-secondary btn-sm" data-tela="historico">Ver Histórico</button>' +
        '</div>';
    }
  }
}

/**
 * Renderiza a tela dedicada de "Sorteios Salvos" (#v-historico)
 */
function renderizarHistoricoSorteios() {
  var container = document.getElementById("lista-sorteios-salvos");
  if (!container) return;

  var historico = carregarHistoricoSorteios();
  atualizarAtalhosHistorico();

  if (historico.length === 0) {
    container.innerHTML =
      '<div class="hist-empty-box">' +
        '<h4>Nenhum sorteio salvo ainda</h4>' +
        '<p>Faça um sorteio e clique no botão <strong>Salvar Sorteio</strong> para poder reabrir os times a qualquer momento, mesmo após sair ou reiniciar o site.</p>' +
        '<button type="button" class="btn btn-primary" data-tela="setup">Ir para Sortear Baba</button>' +
      '</div>';
    return;
  }

  var html = "";
  historico.forEach(function(reg, idx) {
    var res = reg.resultado || {};
    var times = res.times || [];
    var diffGeral = Number(res.diferencaOVR !== undefined ? res.diferencaOVR : (res.equilibrio ? res.equilibrio.diferencaGeral : 0)).toFixed(2);
    var totalAtletas = times.reduce(function(acc, t) {
      return acc + (t.jogadores || t.titulares || []).length + (t.reservas || []).length;
    }, 0);

    var timesHtml = times.map(function(t) {
      var media = t.mediaOVR !== undefined ? t.mediaOVR : (t.mediaGeral !== undefined ? t.mediaGeral : 0);
      var titulares = (t.jogadores || t.titulares || []).map(function(a) {
        return '[' + (a.papel || a.posicao) + '] ' + a.nome;
      });
      var reservas = (t.reservas || []).map(function(r) {
        return '[' + (r.papel || r.posicao) + '] ' + r.nome;
      });
      return '<div class="hist-mini-team">' +
        '<div class="hist-mini-team-head"><strong>' + t.nome + '</strong><span>' + media + ' OVR</span></div>' +
        '<div class="hist-mini-team-list">' + titulares.join('<br>') + '</div>' +
        (reservas.length > 0 ? '<div class="hist-mini-team-res"><em>Reservas:</em><br>' + reservas.join('<br>') + '</div>' : '') +
      '</div>';
    }).join("");

    html +=
      '<div class="hist-card">' +
        '<div class="hist-card-head">' +
          '<div>' +
            '<div class="hist-card-title">' +
              (idx === 0 ? '<span class="hist-badge-latest">Mais Recente</span> ' : '') +
              'Sorteio de ' + (reg.dataFormatada || 'Data registrada') +
            '</div>' +
            '<div class="hist-card-meta">' +
              times.length + ' Times &bull; ' + totalAtletas + ' Atletas &bull; Diferença: ' + diffGeral + ' OVR' +
              (reg.babaId ? ' &bull; Sincronizado no MySQL #' + reg.babaId : ' &bull; Salvo no navegador') +
            '</div>' +
          '</div>' +
          '<div class="hist-card-actions">' +
            '<button type="button" class="btn btn-primary btn-sm" onclick="abrirSorteioSalvo(\'' + reg.id + '\')">Abrir no Campo</button>' +
            '<button type="button" class="btn btn-secondary btn-sm" onclick="compartilharSorteioSalvo(\'' + reg.id + '\')">WhatsApp</button>' +
            '<button type="button" class="btn btn-danger btn-sm" onclick="excluirSorteioSalvo(\'' + reg.id + '\')">Excluir</button>' +
          '</div>' +
        '</div>' +
        '<div class="hist-mini-teams-grid">' + timesHtml + '</div>' +
      '</div>';
  });

  container.innerHTML = html;
}

/**
 * Reabre um sorteio salvo na tela completa de resultados e campo tático 1-2-2-1
 */
window.abrirSorteioSalvo = function(id) {
  var historico = carregarHistoricoSorteios();
  var reg = historico.find(function(item) { return String(item.id) === String(id); });
  if (!reg || !reg.resultado) {
    notify("Sorteio salvo não encontrado.");
    return;
  }

  var hidratado = hidratarSorteioSalvo(reg.resultado, reg.partidas);
  resultadoAtual = hidratado.resultado;
  partidasAtuais = hidratado.partidas;
  timeAtivoCampo = 0;
  rodadaAtivaCampo = 0;
  sorteioAtualUid = reg.id;
  sorteioAtualDataSalvo = reg.dataFormatada || "";

  renderizarResultados();
  irPara("resultado");
  notify("Sorteio de " + (reg.dataFormatada || "histórico") + " carregado!");
};

window.abrirUltimoSorteioSalvo = function() {
  var historico = carregarHistoricoSorteios();
  if (historico.length === 0) {
    notify("Nenhum sorteio salvo encontrado.");
    return;
  }
  window.abrirSorteioSalvo(historico[0].id);
};

window.compartilharSorteioSalvo = function(id) {
  var historico = carregarHistoricoSorteios();
  var reg = historico.find(function(item) { return String(item.id) === String(id); });
  if (!reg || !reg.resultado) {
    notify("Sorteio salvo não encontrado.");
    return;
  }
  var hidratado = hidratarSorteioSalvo(reg.resultado, reg.partidas);
  resultadoAtual = hidratado.resultado;
  partidasAtuais = hidratado.partidas;
  compartilharWhatsApp();
};

window.excluirSorteioSalvo = function(id) {
  if (!confirm("Deseja remover este sorteio do histórico salvo?")) return;
  var historico = carregarHistoricoSorteios();
  var alvo = historico.find(function(item) { return String(item.id) === String(id); });
  var restante = historico.filter(function(item) { return String(item.id) !== String(id); });
  guardarHistoricoSorteios(restante);

  if (alvo && alvo.babaId && typeof fetch === "function") {
    fetch("api/baba.php?id=" + encodeURIComponent(alvo.babaId), { method: "DELETE" }).catch(function() {});
  }

  renderizarHistoricoSorteios();
  atualizarAtalhosHistorico();
  notify("Sorteio removido do histórico.");
};

/**
 * Salva o sorteio atual de forma persistente (LocalStorage + MySQL api/baba.php)
 * e atualiza contadores de rodízio dos atletas
 */
function fecharBabaAtual() {
  if (!resultadoAtual || !resultadoAtual.times || resultadoAtual.times.length === 0) {
    notify("Nenhum sorteio ativo para salvar.");
    return;
  }

  var historico = carregarHistoricoSorteios();
  var uid = sorteioAtualUid || ("sorteio_" + Date.now() + "_" + Math.random().toString(36).slice(2, 6));
  sorteioAtualUid = uid;

  var existenteIdx = historico.findIndex(function(item) { return String(item.id) === String(uid); });
  if (existenteIdx !== -1) {
    sorteioAtualDataSalvo = historico[existenteIdx].dataFormatada;
    feedbackBotaoTemporario("btn-fechar-baba", "Sorteio Já Salvo!");
    notify("Este sorteio já está salvo em 'Sorteios Salvos'!");
    return;
  }

  var agora = new Date();
  var dataFormatada = formatarDataHoraBR(agora);
  var elencoAtualizado = [];

  try {
    var elencoCompleto = carregarJogadores();
    elencoAtualizado = Sorteio.fecharBaba(elencoCompleto, resultadoAtual, partidasAtuais);
    guardarJogadores(elencoAtualizado);
  } catch (e) {
    console.warn("Aviso ao atualizar contadores do elenco:", e);
  }

  var snapshotResultado = limparSnapshotResultado(resultadoAtual);
  var snapshotPartidas = limparSnapshotPartidas(partidasAtuais);

  var registro = {
    id: uid,
    babaId: null,
    dataIso: agora.toISOString(),
    dataFormatada: dataFormatada,
    resultado: snapshotResultado,
    partidas: snapshotPartidas
  };

  historico.unshift(registro);
  var salvouLocal = guardarHistoricoSorteios(historico);
  sorteioAtualDataSalvo = dataFormatada;

  feedbackBotaoTemporario("btn-fechar-baba", "Sorteio Salvo!");
  if (salvouLocal) {
    notify("Sorteio salvo com sucesso! Acesse em 'Sorteios Salvos' mesmo após reiniciar o site.");
  } else {
    notify("Salvando sorteio no banco de dados...");
  }

  renderizarResultados();
  renderizarPresenca();
  atualizarDashboard();
  atualizarAtalhosHistorico();
  renderizarHistoricoSorteios();

  // Persiste também no banco MySQL via PHP (quando ativo)
  try {
    fetch("api/baba.php", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        data: agora.toISOString(),
        resultado: snapshotResultado,
        partidas: snapshotPartidas,
        elencoAtualizado: elencoAtualizado.map(function(j) {
          return {
            id: j.id,
            jogosForaSeguidos: j.jogosForaSeguidos || 0,
            vezesNoGol: j.vezesNoGol || 0
          };
        })
      })
    })
    .then(function(resp) {
      return resp.json().catch(function() { return null; });
    })
    .then(function(dados) {
      if (dados && dados.status === "sucesso" && dados.babaId) {
        var listaAtual = carregarHistoricoSorteios();
        var item = listaAtual.find(function(r) { return String(r.id) === String(uid); });
        if (item) {
          item.babaId = Number(dados.babaId);
          guardarHistoricoSorteios(listaAtual);
          renderizarHistoricoSorteios();
          atualizarAtalhosHistorico();
        }
        if (!salvouLocal) {
          notify("Sorteio salvo no banco de dados com sucesso!");
        }
      } else if (dados && dados.status === "erro") {
        console.error("Erro ao salvar sorteio no MySQL:", dados.mensagem);
        if (!salvouLocal) {
          notify("Erro ao salvar sorteio: " + dados.mensagem);
        }
      }
    })
    .catch(function(err) {
      console.warn("Aviso na sincronização com api/baba.php:", err);
    });
  } catch (e) {}
}

/**
 * Monta o texto plano formatado da escalação completa para WhatsApp
 */
function gerarTextoEscalacaoWhatsApp() {
  if (!resultadoAtual || !resultadoAtual.times || resultadoAtual.times.length === 0) return "";

  var linhas = [];
  linhas.push("*CHICO B.E.T — ESCALAÇÃO DO BABA DO IFBA EUNÁPOLIS*");
  linhas.push("Módulo Inteligente por OVR & Posições");
  linhas.push("");

  var ordemPos = { "GOL": 1, "ZAG": 2, "ALA": 3, "MEI": 3, "ATA": 4 };

  resultadoAtual.times.forEach(function(t) {
    var mediaW = t.mediaOVR !== undefined ? t.mediaOVR : (t.mediaGeral !== undefined ? t.mediaGeral : 0);
    linhas.push("*" + t.nome.toUpperCase() + "* (Média: " + mediaW + " OVR)");

    var listaW = (t.jogadores || t.titulares || []).slice();
    listaW.sort(function(a, b) {
      return (ordemPos[a.papel || a.posicao] || 9) - (ordemPos[b.papel || b.posicao] || 9);
    });

    var temGolNaLista = listaW.some(function(at) { return (at.papel || at.posicao) === "GOL"; });
    if (!temGolNaLista && t.goleiro) {
      var labelGk = t.goleiro.nome ? t.goleiro.nome : (t.goleiro.tipo === "rodizio" ? "Rodízio interno no time" : "");
      if (labelGk) linhas.push("_Goleiro: " + labelGk + "_");
    }

    listaW.forEach(function(at) {
      var posAt = at.papel || at.posicao || "";
      var tag = posAt ? "[" + posAt + "] " : "";
      linhas.push(tag + at.nome + (at.ovr !== undefined ? " — " + at.ovr + " OVR" : ""));
    });

    if (t.reservas && t.reservas.length > 0) {
      linhas.push("_Reservas:_");
      t.reservas.forEach(function(r) {
        var posRes = r.papel || r.posicao || "";
        var tagRes = posRes ? "[" + posRes + "] " : "";
        linhas.push(tagRes + r.nome + (r.ovr !== undefined ? " — " + r.ovr + " OVR" : ""));
      });
    }
    linhas.push("");
  });

  if (resultadoAtual.espera && resultadoAtual.espera.length > 0) {
    linhas.push("*FILA DE ESPERA:*");
    resultadoAtual.espera.forEach(function(esp, idx) {
      linhas.push((idx + 1) + ". " + esp.nome + " (" + esp.posicao + ") — " + esp.ovr + " OVR");
    });
    linhas.push("");
  }

  if (partidasAtuais && partidasAtuais.length > 0) {
    linhas.push("*RODÍZIO DAS PRIMEIRAS PARTIDAS:*");
    for (var i = 0; i < Math.min(4, partidasAtuais.length); i++) {
      var p = partidasAtuais[i];
      var gkA = p.goleiroTimeA || p.goleiroA || (p.goleiroObjA ? p.goleiroObjA.nome : "Escalado");
      var gkB = p.goleiroTimeB || p.goleiroB || (p.goleiroObjB ? p.goleiroObjB.nome : "Escalado");
      linhas.push("Jogo " + p.numero + ": " + p.timeA + " (" + gkA + ") x " + p.timeB + " (" + gkB + ")");
    }
    linhas.push("");
  }

  linhas.push("Local: Quadra Poliesportiva do IFBA Eunápolis");
  return linhas.join("\n");
}

/**
 * Fallback síncrono de cópia para a área de transferência (funciona em HTTP/LAN e antes de abrir abas)
 */
function copiarTextoSincrono(texto) {
  try {
    var textarea = document.createElement("textarea");
    textarea.value = texto;
    textarea.setAttribute("readonly", "");
    textarea.style.position = "fixed";
    textarea.style.top = "0";
    textarea.style.left = "-9999px";
    textarea.style.opacity = "0";
    document.body.appendChild(textarea);
    textarea.focus({ preventScroll: true });
    textarea.select();
    textarea.setSelectionRange(0, texto.length);
    var sucesso = document.execCommand("copy");
    document.body.removeChild(textarea);
    return !!sucesso;
  } catch (e) {
    return false;
  }
}

/**
 * Feedback temporário no botão acionado
 */
function feedbackBotaoTemporario(btnId, textoTemporario) {
  var btn = document.getElementById(btnId);
  if (!btn) return;
  if (!btn.dataset.textoOriginal) {
    btn.dataset.textoOriginal = btn.textContent;
  }
  btn.textContent = textoTemporario;
  clearTimeout(btn._feedbackTimer);
  btn._feedbackTimer = setTimeout(function() {
    btn.textContent = btn.dataset.textoOriginal;
  }, 2500);
}

/**
 * Monta versão somente com times e reservas (sempre mantendo NOME COMPLETO e POSIÇÃO de todos)
 */
function gerarTextoTimesCompletosWhatsApp() {
  if (!resultadoAtual || !resultadoAtual.times || resultadoAtual.times.length === 0) return "";

  var linhas = [];
  linhas.push("*CHICO B.E.T — ESCALAÇÃO DOS TIMES*");
  linhas.push("");

  var ordemPos = { "GOL": 1, "ZAG": 2, "ALA": 3, "MEI": 3, "ATA": 4 };

  resultadoAtual.times.forEach(function(t) {
    var mediaW = t.mediaOVR !== undefined ? t.mediaOVR : (t.mediaGeral !== undefined ? t.mediaGeral : 0);
    linhas.push("*" + t.nome.toUpperCase() + "* (Média: " + mediaW + " OVR)");

    var listaW = (t.jogadores || t.titulares || []).slice();
    listaW.sort(function(a, b) {
      return (ordemPos[a.papel || a.posicao] || 9) - (ordemPos[b.papel || b.posicao] || 9);
    });

    var temGolNaLista = listaW.some(function(at) { return (at.papel || at.posicao) === "GOL"; });
    if (!temGolNaLista && t.goleiro) {
      var labelGk = t.goleiro.nome ? t.goleiro.nome : (t.goleiro.tipo === "rodizio" ? "Rodízio interno no time" : "");
      if (labelGk) linhas.push("_Goleiro: " + labelGk + "_");
    }

    listaW.forEach(function(at) {
      var posAt = at.papel || at.posicao || "";
      linhas.push((posAt ? "[" + posAt + "] " : "") + at.nome);
    });

    if (t.reservas && t.reservas.length > 0) {
      linhas.push("_Reservas:_");
      t.reservas.forEach(function(r) {
        var posRes = r.papel || r.posicao || "";
        linhas.push((posRes ? "[" + posRes + "] " : "") + r.nome);
      });
    }
    linhas.push("");
  });

  if (resultadoAtual.espera && resultadoAtual.espera.length > 0) {
    linhas.push("*FILA DE ESPERA:*");
    resultadoAtual.espera.forEach(function(esp, idx) {
      var posEsp = esp.papel || esp.posicao || "";
      linhas.push((idx + 1) + ". " + (posEsp ? "[" + posEsp + "] " : "") + esp.nome);
    });
  }

  return linhas.join("\n").trim();
}

/**
 * Seleciona o texto para a URL do WhatsApp preservando SEMPRE nome completo e posição de titulares e reservas
 */
function gerarTextoSeguroParaUrlWhatsApp(textoCompleto) {
  var LIMITE_ENCODED = 3800;
  if (encodeURIComponent(textoCompleto).length <= LIMITE_ENCODED) {
    return textoCompleto;
  }
  return gerarTextoTimesCompletosWhatsApp();
}

/**
 * Copiar Escalação Completa para Colar/Salvar no WhatsApp
 */
function copiarEscalacaoWhatsApp() {
  var texto = gerarTextoEscalacaoWhatsApp();
  if (!texto) {
    notify("Faça um sorteio primeiro para copiar os times.");
    return;
  }

  var concluirCopia = function(ok) {
    if (ok) {
      feedbackBotaoTemporario("btn-whats", "Escalação Copiada!");
      notify("Escalação copiada! Agora é só colar no WhatsApp (Ctrl+V).");
    } else {
      window.prompt("Copie a escalação abaixo (Ctrl+C) e cole no WhatsApp:", texto);
    }
  };

  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(texto).then(function() {
      concluirCopia(true);
    }).catch(function() {
      concluirCopia(copiarTextoSincrono(texto));
    });
  } else {
    concluirCopia(copiarTextoSincrono(texto));
  }
}

/**
 * Copia a escalação completa para a área de transferência E abre o WhatsApp para encaminhar/compartilhar
 */
function compartilharWhatsApp() {
  var textoCompleto = gerarTextoEscalacaoWhatsApp();
  if (!textoCompleto) {
    notify("Faça um sorteio primeiro para copiar e compartilhar os times.");
    return;
  }

  // 1. Copia a escalação completa de forma síncrona (antes de abrir nova aba)
  var copiado = copiarTextoSincrono(textoCompleto);
  if (!copiado && navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(textoCompleto).catch(function() {});
    copiado = true;
  }

  feedbackBotaoTemporario("btn-whats", "Copiado! Abrindo WhatsApp...");
  notify(copiado
    ? "Times copiados! Abrindo o WhatsApp (você também pode colar com Ctrl+V)."
    : "Abrindo o WhatsApp com os times...");

  // 2. Abre o WhatsApp com texto seguro dentro do limite de URL (evita bloqueio/falha no Windows e Mobile)
  var textoParaUrl = gerarTextoSeguroParaUrlWhatsApp(textoCompleto);
  var urlWhats = "https://wa.me/?text=" + encodeURIComponent(textoParaUrl);

  var novaAba = window.open(urlWhats, "_blank", "noopener,noreferrer");
  if (!novaAba) {
    var link = document.createElement("a");
    link.href = urlWhats;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  }
}
