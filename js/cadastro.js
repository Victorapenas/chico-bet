/**
 * cadastro.js — Formulário e Modal de Criação e Edição de Atletas
 * Chico B.E.T — IFBA Eunápolis
 */

var idEmEdicao = null;
var fotoTempBase64 = "";
var processandoFoto = false;

/**
 * Redimensiona e comprime qualquer imagem no navegador antes de gerar Base64.
 * Garante alta nitidez na carta FUT (até 600px, qualidade inicial 0.88)
 * e teto rígido de tamanho (~350 KB em Base64) para nunca estourar limites do PHP/MySQL.
 */
function comprimirImagemParaBase64(file) {
  return new Promise(function(resolve, reject) {
    if (!file || !file.type || file.type.indexOf("image/") !== 0) {
      reject(new Error("Selecione um arquivo de imagem válido (JPG, PNG ou WebP)."));
      return;
    }

    var MAX_BASE64_CHARS = 350000; // ~350 KB em Base64 (~260 KB binário) — muito abaixo dos limites do MySQL/PHP
    var tentativasDimensao = [
      { maxDim: 600, qualidades: [0.88, 0.82, 0.75, 0.68, 0.60] },
      { maxDim: 420, qualidades: [0.80, 0.72, 0.64, 0.55] },
      { maxDim: 300, qualidades: [0.55] }
    ];

    var objectUrl = (typeof URL !== "undefined" && URL.createObjectURL) ? URL.createObjectURL(file) : null;
    var img = new Image();

    function limparUrl() {
      if (objectUrl && URL.revokeObjectURL) {
        try { URL.revokeObjectURL(objectUrl); } catch (e) {}
      }
    }

    img.onload = function() {
      try {
        var origW = img.naturalWidth || img.width;
        var origH = img.naturalHeight || img.height;
        if (!origW || !origH) {
          limparUrl();
          reject(new Error("Não foi possível ler as dimensões da imagem."));
          return;
        }

        // Testa suporte a WebP (melhor compressão e mantém transparência de PNGs)
        var testCanvas = document.createElement("canvas");
        testCanvas.width = 1;
        testCanvas.height = 1;
        var suportaWebp = testCanvas.toDataURL("image/webp").indexOf("data:image/webp") === 0;
        var mimeType = suportaWebp ? "image/webp" : "image/jpeg";

        var melhorResultado = "";

        for (var d = 0; d < tentativasDimensao.length; d++) {
          var cfg = tentativasDimensao[d];
          var escala = Math.min(1, cfg.maxDim / Math.max(origW, origH));
          var largura = Math.max(1, Math.round(origW * escala));
          var altura = Math.max(1, Math.round(origH * escala));

          var canvas = document.createElement("canvas");
          canvas.width = largura;
          canvas.height = altura;
          var ctx = canvas.getContext("2d");

          if (!suportaWebp) {
            // Fundo escuro neutro para PNG transparente quando em fallback JPEG
            ctx.fillStyle = "#18181b";
            ctx.fillRect(0, 0, largura, altura);
          }

          ctx.imageSmoothingEnabled = true;
          ctx.imageSmoothingQuality = "high";
          ctx.drawImage(img, 0, 0, largura, altura);

          for (var q = 0; q < cfg.qualidades.length; q++) {
            var dataUrl = canvas.toDataURL(mimeType, cfg.qualidades[q]);
            melhorResultado = dataUrl;
            if (dataUrl.length <= MAX_BASE64_CHARS) {
              limparUrl();
              resolve(dataUrl);
              return;
            }
          }
        }

        limparUrl();
        resolve(melhorResultado);
      } catch (err) {
        limparUrl();
        reject(err);
      }
    };

    img.onerror = function() {
      limparUrl();
      reject(new Error("Não foi possível carregar a imagem selecionada. Tente JPG, PNG ou WebP."));
    };

    if (objectUrl) {
      img.src = objectUrl;
    } else {
      var reader = new FileReader();
      reader.onload = function(evt) { img.src = evt.target.result; };
      reader.onerror = function() { reject(new Error("Erro ao ler o arquivo de imagem.")); };
      reader.readAsDataURL(file);
    }
  });
}

function iniciarCadastro() {
  var modal = document.getElementById("modal-cadastro");
  var btnNovo = document.getElementById("btn-novo-jogador");
  var btnNovoHero = document.getElementById("btn-novo-jogador-hero");
  var btnFechar = document.getElementById("modal-fechar");
  var btnCancelar = document.getElementById("btn-cancelar-modal");
  var form = document.getElementById("form-jogador");

  if (btnNovo) btnNovo.addEventListener("click", abrirModalNovo);
  if (btnNovoHero) btnNovoHero.addEventListener("click", abrirModalNovo);
  if (btnFechar) btnFechar.addEventListener("click", fecharModal);
  if (btnCancelar) btnCancelar.addEventListener("click", fecharModal);

  if (modal) {
    modal.addEventListener("click", function(e) {
      if (e.target === modal) fecharModal();
    });
  }

  // Sliders de atributos (escala 1 a 99)
  var attrs = ["rit", "fin", "pas", "dri", "def", "fis"];
  attrs.forEach(function(a) {
    var input = document.getElementById("attr-" + a);
    var display = document.getElementById("val-" + a);
    if (input && display) {
      input.addEventListener("input", function() {
        display.textContent = input.value;
        atualizarPrevisaoOVR();
      });
    }
  });

  var selectPos = document.getElementById("player-pos");
  if (selectPos) {
    selectPos.addEventListener("change", atualizarPrevisaoOVR);
  }

  // Upload de foto com compressão automática no navegador
  var inputFoto = document.getElementById("player-photo");
  if (inputFoto) {
    inputFoto.addEventListener("change", function(e) {
      var file = e.target.files[0];
      if (!file) return;

      var btnSubmit = document.querySelector("#form-jogador button[type='submit']");
      var textoOriginal = btnSubmit ? btnSubmit.textContent : "Salvar Atleta";
      processandoFoto = true;
      if (btnSubmit) {
        btnSubmit.disabled = true;
        btnSubmit.textContent = "Otimizando foto...";
      }

      comprimirImagemParaBase64(file)
        .then(function(base64Otimizada) {
          fotoTempBase64 = base64Otimizada;
          document.getElementById("photo-preview").src = fotoTempBase64;
        })
        .catch(function(err) {
          console.error("Erro ao otimizar foto:", err);
          alert(err && err.message ? err.message : "Erro ao processar a foto selecionada.");
          inputFoto.value = "";
        })
        .finally(function() {
          processandoFoto = false;
          if (btnSubmit) {
            btnSubmit.disabled = false;
            btnSubmit.textContent = textoOriginal;
          }
        });
    });
  }

  // Submissão do formulário
  if (form) {
    form.addEventListener("submit", function(e) {
      e.preventDefault();
      salvarJogador();
    });
  }
}

function atualizarPrevisaoOVR() {
  var pos = document.getElementById("player-pos").value;
  var stats = {
    rit: parseInt(document.getElementById("attr-rit").value) || 60,
    fin: parseInt(document.getElementById("attr-fin").value) || 60,
    pas: parseInt(document.getElementById("attr-pas").value) || 60,
    dri: parseInt(document.getElementById("attr-dri").value) || 60,
    def: parseInt(document.getElementById("attr-def").value) || 60,
    fis: parseInt(document.getElementById("attr-fis").value) || 60
  };

  var ovr = calcularOVR(pos, stats);
  var display = document.getElementById("modal-ovr-live");
  if (display) display.textContent = ovr;
}

function abrirModalNovo() {
  idEmEdicao = null;
  fotoTempBase64 = "";

  document.getElementById("modal-titulo").textContent = "Cadastrar Atleta";
  document.getElementById("form-jogador").reset();
  var posSecInput = document.getElementById("player-pos-sec");
  if (posSecInput) posSecInput.value = "";
  document.getElementById("photo-preview").src = "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' fill='%23555b66'><circle cx='50' cy='35' r='20'/><path d='M18 85 C18 60 82 60 82 85 Z'/></svg>";

  var attrs = ["rit", "fin", "pas", "dri", "def", "fis"];
  attrs.forEach(function(a) {
    document.getElementById("attr-" + a).value = 70;
    document.getElementById("val-" + a).textContent = "70";
  });

  atualizarPrevisaoOVR();
  document.getElementById("modal-cadastro").classList.add("active");
}

function editarJogador(id) {
  var lista = carregarJogadores();
  var j = lista.find(function(item) { return item.id === id; });
  if (!j) return;

  idEmEdicao = id;
  fotoTempBase64 = j.foto || "";

  document.getElementById("modal-titulo").textContent = "Editar: " + j.nome;
  document.getElementById("player-name-in").value = j.nome;
  document.getElementById("player-nick-in").value = j.apelido || "";
  document.getElementById("player-pos").value = j.posicao;

  var posSecInput = document.getElementById("player-pos-sec");
  if (posSecInput) {
    posSecInput.value = j.posicaoSecundaria || "";
  }

  document.getElementById("player-perna-in").value = j.perna || "R";
  document.getElementById("player-origem-in").value = j.origem || "Eunápolis";
  document.getElementById("player-pais-in").value = j.bandeira || "BR";
  var catInput = document.getElementById("player-cat-in");
  if (catInput) catInput.value = j.categoria || j.status || "mensalista";

  if (j.foto) {
    document.getElementById("photo-preview").src = j.foto;
  } else {
    document.getElementById("photo-preview").src = "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' fill='%23555b66'><circle cx='50' cy='35' r='20'/><path d='M18 85 C18 60 82 60 82 85 Z'/></svg>";
  }

  var attrs = ["rit", "fin", "pas", "dri", "def", "fis"];
  attrs.forEach(function(a) {
    var val = j.stats[a] || 60;
    document.getElementById("attr-" + a).value = val;
    document.getElementById("val-" + a).textContent = val;
  });

  atualizarPrevisaoOVR();
  document.getElementById("modal-cadastro").classList.add("active");
}

function fecharModal() {
  document.getElementById("modal-cadastro").classList.remove("active");
  idEmEdicao = null;
  fotoTempBase64 = "";
  processandoFoto = false;
}

function salvarJogador() {
  if (processandoFoto) {
    notify("Aguarde a otimização da foto terminar...");
    return;
  }

  var nome = document.getElementById("player-name-in").value.trim();
  var apelido = document.getElementById("player-nick-in").value.trim();
  var posicao = document.getElementById("player-pos").value;
  var posSecEl = document.getElementById("player-pos-sec");
  var posicaoSecundaria = (posSecEl && posSecEl.value && posSecEl.value !== posicao) ? posSecEl.value : null;

  var perna = document.getElementById("player-perna-in").value;
  var origem = document.getElementById("player-origem-in").value.trim() || "Eunápolis";
  var bandeira = document.getElementById("player-pais-in").value;
  var categoria = document.getElementById("player-cat-in") ? document.getElementById("player-cat-in").value : "mensalista";
  var pais = bandeira === "AO" ? "Angola" : "Brasil";

  if (!nome) {
    alert("Informe o nome do jogador!");
    return;
  }

  var stats = {
    rit: parseInt(document.getElementById("attr-rit").value) || 60,
    fin: parseInt(document.getElementById("attr-fin").value) || 60,
    pas: parseInt(document.getElementById("attr-pas").value) || 60,
    dri: parseInt(document.getElementById("attr-dri").value) || 60,
    def: parseInt(document.getElementById("attr-def").value) || 60,
    fis: parseInt(document.getElementById("attr-fis").value) || 60
  };

  var ovr = calcularOVR(posicao, stats);
  var lista = carregarJogadores();
  var editando = !!idEmEdicao;
  var jogadorExistente = editando
    ? lista.find(function(j) { return j.id === idEmEdicao; })
    : null;

  var payload = {
    id: editando ? idEmEdicao : ("j-" + Date.now()),
    nome: nome,
    apelido: apelido || nome,
    posicao: posicao,
    posicaoSecundaria: posicaoSecundaria,
    perna: perna,
    origem: origem,
    bandeira: bandeira,
    pais: pais,
    categoria: categoria,
    status: categoria,
    time: (jogadorExistente && jogadorExistente.time) ? jogadorExistente.time : "IFBA Eunápolis",
    foto: fotoTempBase64 !== "" ? fotoTempBase64 : ((jogadorExistente && jogadorExistente.foto) ? jogadorExistente.foto : ""),
    stats: stats,
    ovr: ovr,
    vezesNoGol: (jogadorExistente && typeof jogadorExistente.vezesNoGol === "number") ? jogadorExistente.vezesNoGol : 0,
    jogosForaSeguidos: (jogadorExistente && typeof jogadorExistente.jogosForaSeguidos === "number") ? jogadorExistente.jogosForaSeguidos : 0
  };

  function concluirAtualizacaoUI(jogadorSalvo) {
    var listaAtual = carregarJogadores();
    if (editando) {
      var idx = listaAtual.findIndex(function(j) { return j.id === jogadorSalvo.id; });
      if (idx !== -1) {
        listaAtual[idx] = jogadorSalvo;
      } else {
        listaAtual.unshift(jogadorSalvo);
      }
      notify("Atleta " + jogadorSalvo.nome + " atualizado no banco de dados.");
    } else {
      listaAtual.unshift(jogadorSalvo);
      notify("Atleta " + jogadorSalvo.nome + " cadastrado no banco de dados.");
    }

    if (typeof atualizarCacheLocalJogadores === "function") {
      atualizarCacheLocalJogadores(listaAtual);
    } else {
      guardarJogadores(listaAtual);
    }

    fecharModal();
    renderizarCartas();
    if (typeof renderizarPresenca === "function") renderizarPresenca();
    atualizarDashboard();
  }

  // Persiste diretamente no banco de dados MySQL via API REST
  if (typeof backendJogadoresAtivo === "function" && backendJogadoresAtivo() && typeof salvarJogadorNoBanco === "function") {
    var btnSubmit = document.querySelector("#form-jogador button[type='submit']");
    var textoOriginal = btnSubmit ? btnSubmit.textContent : "Salvar Atleta";
    if (btnSubmit) {
      btnSubmit.disabled = true;
      btnSubmit.textContent = "Salvando...";
    }

    salvarJogadorNoBanco(payload)
      .then(function(resp) {
        var jogadorConfirmado = (resp && resp.jogador) ? resp.jogador : payload;
        concluirAtualizacaoUI(jogadorConfirmado);
      })
      .catch(function(err) {
        console.error("Erro ao salvar atleta no banco MySQL:", err);
        alert("Não foi possível salvar o atleta no banco de dados: " + (err && err.message ? err.message : "erro desconhecido"));
      })
      .finally(function() {
        if (btnSubmit) {
          btnSubmit.disabled = false;
          btnSubmit.textContent = textoOriginal;
        }
      });
    return;
  }

  // Fallback apenas quando aberto offline sem servidor PHP (file://)
  concluirAtualizacaoUI(payload);
}
