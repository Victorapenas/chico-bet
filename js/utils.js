/**
 * utils.js — Funções utilitárias (cálculo de OVR, storage, bandeiras e escudos)
 *
 * Padrão EA Sports FC / FUTBIN:
 * - OVR ponderado por posição
 * - Bandeiras de nacionalidade (Brasil e Angola)
 * - Escudo da equipe / campus (IFBA Eunápolis)
 */

// 1. Calcula o Overall (OVR) ponderado por posição (1 a 99)
function calcularOVR(posicao, stats) {
  var r = parseInt(stats.rit) || 60;
  var f = parseInt(stats.fin) || 60;
  var p = parseInt(stats.pas) || 60;
  var d = parseInt(stats.dri) || 60;
  var e = parseInt(stats.def) || 60;
  var s = parseInt(stats.fis) || 60;

  var media = 0;

  if (posicao === "GOL") {
    media = (e * 0.40) + (s * 0.30) + (p * 0.15) + (r * 0.15);
  } else if (posicao === "ZAG") {
    media = (e * 0.35) + (s * 0.25) + (r * 0.15) + (p * 0.15) + (d * 0.10);
  } else if (posicao === "ATA") {
    media = (f * 0.35) + (r * 0.25) + (d * 0.20) + (s * 0.10) + (p * 0.10);
  } else {
    // MEI ou ALA
    media = (p * 0.25) + (d * 0.25) + (r * 0.20) + (f * 0.15) + (e * 0.15);
  }

  return Math.round(media);
}

// 2. Tier da carta
function tierDaCarta(ovr) {
  if (ovr >= 75) return "";           // Gold Rare (padrão)
  if (ovr >= 65) return "card-silver";
  return "card-bronze";
}

// 3. Bandeiras vetoriais nítidas estilo FUTBIN (Brasil e Angola)
function htmlBandeira(codigoPais) {
  if (codigoPais === "AO") {
    // Bandeira de Angola: metade vermelha, metade preta com símbolo amarelo
    return '<span class="card-flag" title="Angola" style="background: linear-gradient(180deg, #c8102e 50%, #000 50%);"></span>';
  }
  // Padrão: Bandeira do Brasil
  return '<span class="card-flag" title="Brasil" style="background: #009c3b; position:relative;"><span style="position:absolute; inset:2px; background:#ffdf00; clip-path:polygon(50% 0%, 100% 50%, 50% 100%, 0% 50%);"></span></span>';
}

// 4. Escudo da Equipe / IFBA estilo FUTBIN
function htmlEscudoTime(nomeTime) {
  return '<span class="card-club-badge" title="' + (nomeTime || 'IFBA') + '">IFBA</span>';
}

// Cache em memória dos jogadores (sincronizado com o banco MySQL)
var _jogadoresMemoria = null;

function backendJogadoresAtivo() {
  return typeof window !== "undefined" && (window.BACKEND_PHP_ATIVO || window.location.protocol.startsWith("http"));
}

function atualizarCacheLocalJogadores(lista) {
  var copia = Array.isArray(lista) ? lista.slice() : [];
  _jogadoresMemoria = copia;
  try {
    localStorage.setItem(CHAVE_DADOS, JSON.stringify(copia));
  } catch (err) {
    console.warn("Aviso ao atualizar cache no LocalStorage:", err);
  }
  return copia;
}

// 5. Carregar jogadores priorizando o banco MySQL (window.ELENCO_PHP) sobre o LocalStorage
function carregarJogadores() {
  if (Array.isArray(_jogadoresMemoria)) {
    return _jogadoresMemoria.slice();
  }

  // Quando servido pelo PHP, o banco MySQL (window.ELENCO_PHP) é a fonte da verdade
  if (typeof window !== "undefined" && window.BACKEND_PHP_ATIVO && Array.isArray(window.ELENCO_PHP)) {
    return atualizarCacheLocalJogadores(window.ELENCO_PHP).slice();
  }

  var json = localStorage.getItem(CHAVE_DADOS);
  if (!json) {
    var base = (typeof window !== "undefined" && window.ELENCO_PHP && window.ELENCO_PHP.length > 0)
      ? window.ELENCO_PHP
      : ELENCO_PADRAO;
    return atualizarCacheLocalJogadores(base).slice();
  }
  try {
    var parsed = JSON.parse(json);
    if (Array.isArray(parsed)) {
      _jogadoresMemoria = parsed;
      return parsed.slice();
    }
  } catch (e) {}

  return atualizarCacheLocalJogadores(ELENCO_PADRAO).slice();
}

// 5.1. Sincroniza a lista de jogadores diretamente do MySQL (GET api/jogadores.php)
function sincronizarJogadoresDoBanco() {
  if (!backendJogadoresAtivo()) {
    return Promise.resolve(carregarJogadores());
  }

  return fetch("api/jogadores.php", {
    method: "GET",
    cache: "no-store"
  })
    .then(function(res) {
      return res.json().then(function(data) {
        return { ok: res.ok, data: data };
      });
    })
    .then(function(resp) {
      if (resp.ok && resp.data && resp.data.status === "sucesso" && Array.isArray(resp.data.dados)) {
        return atualizarCacheLocalJogadores(resp.data.dados).slice();
      }
      return carregarJogadores();
    })
    .catch(function(err) {
      console.warn("Aviso ao sincronizar jogadores do banco MySQL:", err);
      return carregarJogadores();
    });
}

// 5.2. Salva (cria ou atualiza) um atleta individual diretamente no MySQL (POST api/jogadores.php)
function salvarJogadorNoBanco(jogador) {
  return fetch("api/jogadores.php", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(jogador)
  })
    .then(function(res) {
      return res.text().then(function(texto) {
        var data = null;
        try {
          data = JSON.parse(texto);
        } catch (e) {
          throw new Error("Resposta inválida do servidor (HTTP " + res.status + ").");
        }
        if (!res.ok || !data || data.status !== "sucesso") {
          throw new Error((data && data.mensagem) ? data.mensagem : ("Erro ao salvar no banco (HTTP " + res.status + ")."));
        }
        return data;
      });
    });
}

// 5.3. Exclui um atleta diretamente no MySQL (DELETE api/jogadores.php?id=...)
function excluirJogadorNoBanco(id) {
  return fetch("api/jogadores.php?id=" + encodeURIComponent(id), {
    method: "DELETE"
  })
    .then(function(res) {
      return res.text().then(function(texto) {
        var data = null;
        try {
          data = JSON.parse(texto);
        } catch (e) {
          throw new Error("Resposta inválida do servidor (HTTP " + res.status + ").");
        }
        if (!res.ok || !data || data.status !== "sucesso") {
          throw new Error((data && data.mensagem) ? data.mensagem : ("Erro ao excluir no banco (HTTP " + res.status + ")."));
        }
        return data;
      });
    });
}

// 6. Salvar lista em lote no cache local e sincronizar com o banco MySQL
function guardarJogadores(lista) {
  atualizarCacheLocalJogadores(lista);

  // Se o backend PHP estiver disponível, sincroniza em lote via API REST
  if (backendJogadoresAtivo()) {
    try {
      return fetch("api/jogadores.php", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(lista)
      })
        .then(function(res) {
          if (!res.ok) {
            console.error("Erro ao sincronizar elenco em lote no MySQL (HTTP " + res.status + ")");
          }
          return res.json().catch(function() { return null; });
        })
        .catch(function(err) {
          console.warn("Aviso ao sincronizar elenco com o banco:", err);
        });
    } catch (e) {
      console.warn("Aviso ao iniciar sincronização em lote:", e);
    }
  }
  return Promise.resolve(null);
}

// 7. Retorna foto ou placeholder
function urlFoto(caminho) {
  if (caminho && caminho.trim() !== "") return caminho;
  return "";
}

// 8. Iniciais do nome
function iniciais(nome) {
  return nome.split(" ").map(function(p) { return p[0]; }).slice(0, 2).join("").toUpperCase();
}

// 9. Toast
function notify(texto) {
  var el = document.getElementById("toast");
  if (!el) return;
  el.textContent = texto;
  el.className = "toast show";
  setTimeout(function() { el.className = "toast"; }, 3000);
}
