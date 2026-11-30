/**
 * auth.js — Gestão de Autenticação, Login, Cadastro e Sessão de Usuários
 * Projeto: Chico B.E.T (Balanceamento Estratégico de Times)
 * IFBA Campus Eunápolis (ADS, 4º Semestre)
 */

var UsuarioAuth = {
  usuarioAtual: null,

  iniciar: function() {
    this.vincularEventos();
    this.verificarSessao();
  },

  vincularEventos: function() {
    var self = this;
    var btnAbrir = document.getElementById("btn-auth-header");
    var modal = document.getElementById("modal-auth");
    var btnFechar = document.getElementById("auth-modal-fechar");
    var tabLogin = document.getElementById("tab-login-btn");
    var tabReg = document.getElementById("tab-reg-btn");
    var tabEsqueci = document.getElementById("tab-esqueci-btn");
    var formLogin = document.getElementById("form-login");
    var formReg = document.getElementById("form-registro");
    var formEsqueci = document.getElementById("form-esqueci");
    var btnLogout = document.getElementById("btn-logout-header");
    var btnSolicitarCod = document.getElementById("btn-solicitar-codigo");
    var btnAutofillCod = document.getElementById("btn-autofill-codigo");

    if (btnSolicitarCod) {
      btnSolicitarCod.addEventListener("click", function() {
        self.solicitarCodigoRecuperacao();
      });
    }

    if (btnAutofillCod) {
      btnAutofillCod.addEventListener("click", function() {
        var codDisplay = document.getElementById("codigo-gerado-display");
        var inputCod = document.getElementById("esqueci-codigo");
        if (codDisplay && inputCod) {
          inputCod.value = codDisplay.textContent.trim();
          var inputSenha = document.getElementById("esqueci-nova-senha");
          if (inputSenha) inputSenha.focus();
        }
      });
    }

    if (btnAbrir) {
      btnAbrir.addEventListener("click", function() {
        self.abrirModal("login");
      });
    }

    if (btnFechar) {
      btnFechar.addEventListener("click", function() {
        self.fecharModal();
      });
    }

    if (modal) {
      modal.addEventListener("click", function(e) {
        if (e.target === modal) self.fecharModal();
      });
    }

    if (tabLogin) {
      tabLogin.addEventListener("click", function() {
        self.alternarTab("login");
      });
    }

    if (tabReg) {
      tabReg.addEventListener("click", function() {
        self.alternarTab("registro");
      });
    }

    if (tabEsqueci) {
      tabEsqueci.addEventListener("click", function() {
        self.alternarTab("esqueci");
      });
    }

    if (formLogin) {
      formLogin.addEventListener("submit", function(e) {
        e.preventDefault();
        self.executarLogin();
      });
    }

    if (formReg) {
      formReg.addEventListener("submit", function(e) {
        e.preventDefault();
        self.executarRegistro();
      });
    }

    if (formEsqueci) {
      formEsqueci.addEventListener("submit", function(e) {
        e.preventDefault();
        self.executarEsqueci();
      });
    }

    if (btnLogout) {
      btnLogout.addEventListener("click", function() {
        self.executarLogout();
      });
    }
  },

  abrirModal: function(modo) {
    this.limparFeedback();
    this.alternarTab(modo || "login");
    var modal = document.getElementById("modal-auth");
    if (modal) modal.classList.add("active");
  },

  fecharModal: function() {
    var modal = document.getElementById("modal-auth");
    if (modal) modal.classList.remove("active");
    this.limparFeedback();
  },

  alternarTab: function(tab) {
    var tabLoginBtn = document.getElementById("tab-login-btn");
    var tabRegBtn = document.getElementById("tab-reg-btn");
    var tabEsqueciBtn = document.getElementById("tab-esqueci-btn");
    var paneLogin = document.getElementById("pane-auth-login");
    var paneReg = document.getElementById("pane-auth-registro");
    var paneEsqueci = document.getElementById("pane-auth-esqueci");

    this.limparFeedback();

    if (tabLoginBtn) tabLoginBtn.classList.remove("active");
    if (tabRegBtn) tabRegBtn.classList.remove("active");
    if (tabEsqueciBtn) tabEsqueciBtn.classList.remove("active");

    if (paneLogin) paneLogin.style.display = "none";
    if (paneReg) paneReg.style.display = "none";
    if (paneEsqueci) paneEsqueci.style.display = "none";

    if (tab === "login") {
      if (tabLoginBtn) tabLoginBtn.classList.add("active");
      if (paneLogin) paneLogin.style.display = "block";
    } else if (tab === "registro") {
      if (tabRegBtn) tabRegBtn.classList.add("active");
      if (paneReg) paneReg.style.display = "block";
    } else if (tab === "esqueci") {
      if (tabEsqueciBtn) tabEsqueciBtn.classList.add("active");
      if (paneEsqueci) paneEsqueci.style.display = "block";
    }
  },

  exibirFeedback: function(mensagem, tipo) {
    var el = document.getElementById("auth-feedback");
    if (!el) return;
    el.textContent = mensagem;
    el.className = "auth-feedback-box " + (tipo === "sucesso" ? "feedback-sucesso" : "feedback-erro");
    el.style.display = "block";
  },

  limparFeedback: function() {
    var el = document.getElementById("auth-feedback");
    if (el) {
      el.textContent = "";
      el.style.display = "none";
    }
  },

  executarLogin: function() {
    var self = this;
    var email = (document.getElementById("login-email").value || "").trim();
    var senha = (document.getElementById("login-senha").value || "").trim();

    // Validação de front-end
    if (!email || !senha) {
      self.exibirFeedback("Preencha todos os campos (e-mail e senha).", "erro");
      return;
    }

    if (!self.validarEmail(email)) {
      self.exibirFeedback("Informe um e-mail em formato válido (exemplo: usuario@dominio.com).", "erro");
      return;
    }

    fetch("api/auth.php?action=login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email: email, senha: senha })
    })
    .then(function(res) { return res.json().then(function(data) { return { ok: res.ok, data: data }; }); })
    .then(function(resp) {
      if (resp.ok && resp.data.status === "sucesso") {
        self.exibirFeedback("Acesso permitido! Bem-vindo.", "sucesso");
        self.usuarioAtual = resp.data.usuario;
        localStorage.setItem("chico_bet_user", JSON.stringify(resp.data.usuario));
        setTimeout(function() {
          self.fecharModal();
          self.atualizarUI();
          if (typeof notify === "function") notify("Login efetuado: " + resp.data.usuario.nome);
        }, 800);
      } else {
        self.exibirFeedback(resp.data.mensagem || "Credenciais inválidas.", "erro");
      }
    })
    .catch(function(err) {
      self.exibirFeedback("Erro ao comunicar com o servidor de autenticação.", "erro");
    });
  },

  executarRegistro: function() {
    var self = this;
    var nome = (document.getElementById("reg-nome").value || "").trim();
    var email = (document.getElementById("reg-email").value || "").trim();
    var senha = (document.getElementById("reg-senha").value || "").trim();

    // Validações locais (Front-end)
    if (!nome || !email || !senha) {
      self.exibirFeedback("Todos os campos são obrigatórios.", "erro");
      return;
    }

    if (!self.validarEmail(email)) {
      self.exibirFeedback("E-mail com formato inválido.", "erro");
      return;
    }

    if (senha.length < 6) {
      self.exibirFeedback("A senha deve conter no mínimo 6 caracteres.", "erro");
      return;
    }

    fetch("api/auth.php?action=register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ nome: nome, email: email, senha: senha })
    })
    .then(function(res) { return res.json().then(function(data) { return { ok: res.ok, data: data }; }); })
    .then(function(resp) {
      if (resp.ok && resp.data.status === "sucesso") {
        self.exibirFeedback("Cadastro realizado com sucesso! Faça seu login.", "sucesso");
        setTimeout(function() {
          self.alternarTab("login");
          document.getElementById("login-email").value = email;
          document.getElementById("login-senha").focus();
        }, 1200);
      } else {
        self.exibirFeedback(resp.data.mensagem || "Erro ao realizar cadastro.", "erro");
      }
    })
    .catch(function(err) {
      self.exibirFeedback("Erro ao comunicar com o servidor.", "erro");
    });
  },

  solicitarCodigoRecuperacao: function() {
    var self = this;
    var email = (document.getElementById("esqueci-email")?.value || "").trim();

    if (!email) {
      self.exibirFeedback("Digite o e-mail cadastrado para gerar o código.", "erro");
      document.getElementById("esqueci-email")?.focus();
      return;
    }

    if (!self.validarEmail(email)) {
      self.exibirFeedback("Informe um e-mail válido (exemplo: usuario@dominio.com).", "erro");
      return;
    }

    fetch("api/auth.php?action=request_recovery_code", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email: email })
    })
    .then(function(res) { return res.json().then(function(data) { return { ok: res.ok, data: data }; }); })
    .then(function(resp) {
      if (resp.ok && resp.data.status === "sucesso") {
        var boxCod = document.getElementById("box-codigo-local");
        var displayCod = document.getElementById("codigo-gerado-display");
        var boxCampos = document.getElementById("box-campos-nova-senha");
        var inputCod = document.getElementById("esqueci-codigo");

        if (displayCod) displayCod.textContent = resp.data.codigo || "000000";
        if (boxCod) boxCod.style.display = "block";
        if (boxCampos) boxCampos.style.display = "block";
        if (inputCod) {
          inputCod.value = resp.data.codigo || "";
          var inputSenha = document.getElementById("esqueci-nova-senha");
          if (inputSenha) inputSenha.focus();
        }

        self.exibirFeedback("Código de recuperação gerado com sucesso! Veja o código no banner acima.", "sucesso");
      } else {
        self.exibirFeedback(resp.data.mensagem || "Não foi possível gerar o código.", "erro");
      }
    })
    .catch(function(err) {
      self.exibirFeedback("Erro ao comunicar com o servidor de recuperação.", "erro");
    });
  },

  executarEsqueci: function() {
    var self = this;
    var email = (document.getElementById("esqueci-email")?.value || "").trim();
    var codigo = (document.getElementById("esqueci-codigo")?.value || "").trim();
    var novaSenha = (document.getElementById("esqueci-nova-senha")?.value || "").trim();

    if (!email) {
      self.exibirFeedback("Informe o e-mail cadastrado.", "erro");
      return;
    }

    if (!codigo) {
      self.exibirFeedback("Clique em 'Gerar Código' e informe o código de 6 dígitos.", "erro");
      return;
    }

    if (!novaSenha) {
      self.exibirFeedback("Digite a nova senha para sua conta.", "erro");
      return;
    }

    if (!self.validarEmail(email)) {
      self.exibirFeedback("E-mail em formato inválido.", "erro");
      return;
    }

    if (novaSenha.length < 6) {
      self.exibirFeedback("A nova senha deve ter no mínimo 6 dígitos.", "erro");
      return;
    }

    fetch("api/auth.php?action=reset_password_with_code", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email: email, codigo: codigo, novaSenha: novaSenha })
    })
    .then(function(res) { return res.json().then(function(data) { return { ok: res.ok, data: data }; }); })
    .then(function(resp) {
      if (resp.ok && resp.data.status === "sucesso") {
        self.exibirFeedback(resp.data.mensagem || "Senha redefinida com sucesso!", "sucesso");
        setTimeout(function() {
          self.alternarTab("login");
          var loginEmailEl = document.getElementById("login-email");
          if (loginEmailEl) loginEmailEl.value = email;
          var loginSenhaEl = document.getElementById("login-senha");
          if (loginSenhaEl) { loginSenhaEl.value = novaSenha; loginSenhaEl.focus(); }
        }, 1200);
      } else {
        self.exibirFeedback(resp.data.mensagem || "Erro ao redefinir senha.", "erro");
      }
    })
    .catch(function(err) {
      self.exibirFeedback("Erro ao comunicar com o servidor.", "erro");
    });
  },

  executarLogout: function() {
    var self = this;
    fetch("api/auth.php?action=logout", { method: "POST" })
    .finally(function() {
      self.usuarioAtual = null;
      localStorage.removeItem("chico_bet_user");
      self.atualizarUI();
      if (typeof notify === "function") notify("Sessão finalizada com sucesso.");
    });
  },

  verificarSessao: function() {
    var self = this;
    // Tenta carregar do storage primeiro
    var local = localStorage.getItem("chico_bet_user");
    if (local) {
      try { self.usuarioAtual = JSON.parse(local); } catch(e){}
    }

    // Valida com o backend
    fetch("api/auth.php?action=me")
      .then(function(r) { return r.json(); })
      .then(function(res) {
        if (res.status === "sucesso" && res.autenticado) {
          self.usuarioAtual = res.usuario;
          localStorage.setItem("chico_bet_user", JSON.stringify(res.usuario));
        } else if (!res.autenticado && !local) {
          self.usuarioAtual = null;
          localStorage.removeItem("chico_bet_user");
        }
        self.atualizarUI();
      })
      .catch(function() {
        self.atualizarUI();
      });
  },

  atualizarUI: function() {
    var btnEntrar = document.getElementById("btn-auth-header");
    var areaLogado = document.getElementById("auth-usuario-logado");
    var labelNome = document.getElementById("auth-nome-usuario");

    if (this.usuarioAtual) {
      if (btnEntrar) btnEntrar.style.display = "none";
      if (areaLogado) areaLogado.style.display = "inline-flex";
      if (labelNome) labelNome.textContent = this.usuarioAtual.nome.split(" ")[0];
    } else {
      if (btnEntrar) btnEntrar.style.display = "inline-flex";
      if (areaLogado) areaLogado.style.display = "none";
    }
  },

  validarEmail: function(email) {
    var re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
  }
};

document.addEventListener("DOMContentLoaded", function() {
  UsuarioAuth.iniciar();
});
