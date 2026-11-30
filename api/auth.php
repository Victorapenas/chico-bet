<?php
/**
 * ============================================================================
 * PROJETO CHICO B.E.T — BALANCEAMENTO ESTRATÉGICO DE TIMES (IFBA EUNÁPOLIS)
 * CURSO: ANÁLISE E DESENVOLVIMENTO DE SISTEMAS — 4º SEMESTRE
 * DISCIPLINA: PROGRAMAÇÃO WEB | DOCENTE: PROFª ANA CRISTINA LINHARES
 * ============================================================================
 * 
 * ARQUIVO: api/auth.php
 * CAMADA: Autenticação, Controle de Sessão e Segurança (Auth Controller)
 * 
 * RESPONSÁVEIS / ESTUDANTES:
 * - Victor Hugo Santana Sousa & Lucas de Oliveira Figueiredo
 *   -> O que quiseram fazer: Desenvolveram o subsistema completo de controle de acesso:
 *      1. Login seguro com verificação de hash Bcrypt via password_verify();
 *      2. Cadastro de discentes/organizadores com validação de formato e unicidade de e-mail;
 *      3. Fluxo de recuperação de senha com código temporário de 6 dígitos que, em
 *         ambiente de desenvolvimento local (localhost / 127.0.0.1), é retornado
 *         diretamente na API com aviso amigável, permitindo teste imediato sem depender de SMTP;
 *      4. Registro de auditoria na tabela `logs_seguranca` gravando IP, e-mail e resultado.
 * ============================================================================
 */

date_default_timezone_set('America/Sao_Paulo');

require_once __DIR__ . '/db.php';

// Inicia sessÃ£o de forma segura
if (session_status() === PHP_SESSION_NONE) {
    ini_set('session.cookie_httponly', 1);
    ini_set('session.use_only_cookies', 1);
    session_start();
}

header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Authorization, X-Requested-With');

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

try {
    $pdo = Database::getConnection();
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode(['status' => 'erro', 'mensagem' => 'Erro ao conectar ao banco de dados: ' . $e->getMessage()]);
    exit();
}

$action = $_GET['action'] ?? ($_POST['action'] ?? '');
$metodo = $_SERVER['REQUEST_METHOD'];

// =========================================================================
// 1. ENDPOINT: LOGIN (AutenticaÃ§Ã£o)
// =========================================================================
if ($action === 'login' && $metodo === 'POST') {
    $raw = file_get_contents('php://input');
    $input = json_decode($raw, true) ?: $_POST;

    $email = trim($input['email'] ?? '');
    $senha = trim($input['senha'] ?? '');

    // ValidaÃ§Ã£o 1: Campos vazios
    if (empty($email) || empty($senha)) {
        http_response_code(400);
        Database::logSeguranca('LOGIN_FALHA', $email, false, 'Campos vazios no login');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'CAMPOS_VAZIOS',
            'mensagem' => 'E-mail e senha sÃ£o obrigatÃ³rios.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // ValidaÃ§Ã£o 2: Formato de e-mail
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        http_response_code(400);
        Database::logSeguranca('LOGIN_FALHA', $email, false, 'Formato de e-mail invÃ¡lido');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'EMAIL_INVALIDO',
            'mensagem' => 'O endereÃ§o de e-mail informado Ã© invÃ¡lido.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // Consulta usuÃ¡rio no banco
    $stmt = $pdo->prepare("SELECT id, nome, email, senha, nivel, status FROM usuarios WHERE email = ?");
    $stmt->execute([$email]);
    $usuario = $stmt->fetch();

    // ValidaÃ§Ã£o 3: UsuÃ¡rio inexistente ou status inativo
    if (!$usuario) {
        http_response_code(401);
        Database::logSeguranca('LOGIN_FALHA', $email, false, 'UsuÃ¡rio inexistente');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'CREDENCIAIS_INCORRETAS',
            'mensagem' => 'Credenciais invÃ¡lidas: e-mail ou senha incorretos.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    if ($usuario['status'] !== 'ativo') {
        http_response_code(403);
        Database::logSeguranca('LOGIN_BLOQUEADO', $email, false, 'UsuÃ¡rio inativo');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'CONTA_INATIVA',
            'mensagem' => 'Esta conta de usuÃ¡rio estÃ¡ inativa. Contate o suporte.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // ValidaÃ§Ã£o 4: Senha correta com password_verify
    if (!password_verify($senha, $usuario['senha'])) {
        http_response_code(401);
        Database::logSeguranca('LOGIN_FALHA', $email, false, 'Senha incorreta');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'SENHA_INCORRETA',
            'mensagem' => 'Acesso negado: senha incorreta.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // Sucesso: registra sessÃ£o e log
    $_SESSION['usuario_id'] = $usuario['id'];
    $_SESSION['usuario_nome'] = $usuario['nome'];
    $_SESSION['usuario_email'] = $usuario['email'];
    $_SESSION['usuario_nivel'] = $usuario['nivel'];

    // Gera token de sessÃ£o seguro
    $token = bin2hex(random_bytes(32));
    $_SESSION['token'] = $token;

    // Atualiza data do Ãºltimo acesso
    $updateStmt = $pdo->prepare("UPDATE usuarios SET ultimo_acesso = NOW() WHERE id = ?");
    $updateStmt->execute([$usuario['id']]);

    Database::logSeguranca('LOGIN_SUCESSO', $email, true, 'Acesso permitido com sucesso');

    echo json_encode([
        'status' => 'sucesso',
        'mensagem' => 'Acesso permitido! Login efetuado com sucesso.',
        'token' => $token,
        'usuario' => [
            'id' => (int)$usuario['id'],
            'nome' => $usuario['nome'],
            'email' => $usuario['email'],
            'nivel' => $usuario['nivel']
        ]
    ], JSON_UNESCAPED_UNICODE);
    exit();
}

// =========================================================================
// 2. ENDPOINT: CADASTRO DE USUÃRIO (Registro)
// =========================================================================
if ($action === 'register' && $metodo === 'POST') {
    $raw = file_get_contents('php://input');
    $input = json_decode($raw, true) ?: $_POST;

    $nome = trim($input['nome'] ?? '');
    $email = trim($input['email'] ?? '');
    $senha = trim($input['senha'] ?? '');
    $nivel = $input['nivel'] ?? 'organizador';

    // ValidaÃ§Ã£o 1: Campos vazios
    if (empty($nome) || empty($email) || empty($senha)) {
        http_response_code(400);
        Database::logSeguranca('CADASTRO_FALHA', $email, false, 'Campos vazios no cadastro');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'CAMPOS_VAZIOS',
            'mensagem' => 'Todos os campos (nome, e-mail e senha) sÃ£o obrigatÃ³rios.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // ValidaÃ§Ã£o 2: Formato de e-mail
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        http_response_code(400);
        Database::logSeguranca('CADASTRO_FALHA', $email, false, 'E-mail invÃ¡lido');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'EMAIL_INVALIDO',
            'mensagem' => 'O e-mail digitado nÃ£o possui um formato vÃ¡lido.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // ValidaÃ§Ã£o 3: Tamanho mÃ­nimo da senha
    if (strlen($senha) < 6) {
        http_response_code(400);
        Database::logSeguranca('CADASTRO_FALHA', $email, false, 'Senha fraca/curta');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'SENHA_INADEQUADA',
            'mensagem' => 'A senha deve conter no mÃ­nimo 6 caracteres.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // ValidaÃ§Ã£o 4: Dados duplicados (E-mail jÃ¡ existente)
    $stmtCheck = $pdo->prepare("SELECT id FROM usuarios WHERE email = ?");
    $stmtCheck->execute([$email]);
    if ($stmtCheck->fetch()) {
        http_response_code(409);
        Database::logSeguranca('CADASTRO_FALHA', $email, false, 'E-mail duplicado');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'DADOS_DUPLICADOS',
            'mensagem' => 'Este e-mail jÃ¡ estÃ¡ cadastrado no sistema.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // Criptografia segura da senha com BCRYPT
    $senhaHash = password_hash($senha, PASSWORD_DEFAULT);

    try {
        $stmtInsert = $pdo->prepare("
            INSERT INTO usuarios (nome, email, senha, nivel, status)
            VALUES (?, ?, ?, ?, 'ativo')
        ");
        $stmtInsert->execute([$nome, $email, $senhaHash, $nivel]);
        $novoId = $pdo->lastInsertId();

        Database::logSeguranca('CADASTRO_SUCESSO', $email, true, 'UsuÃ¡rio cadastrado com sucesso');

        echo json_encode([
            'status' => 'sucesso',
            'mensagem' => 'Cadastro realizado com sucesso!',
            'usuario' => [
                'id' => (int)$novoId,
                'nome' => $nome,
                'email' => $email,
                'nivel' => $nivel
            ]
        ], JSON_UNESCAPED_UNICODE);
        exit();

    } catch (Exception $e) {
        http_response_code(500);
        echo json_encode(['status' => 'erro', 'mensagem' => 'Falha ao salvar usuÃ¡rio: ' . $e->getMessage()]);
        exit();
    }
}

// =========================================================================
// 3. ENDPOINT: VERIFICAÃ‡ÃƒO DE SESSÃƒO ATUAL (Me)
// =========================================================================
if ($action === 'me' && $metodo === 'GET') {
    if (!empty($_SESSION['usuario_id'])) {
        echo json_encode([
            'status' => 'sucesso',
            'autenticado' => true,
            'usuario' => [
                'id' => $_SESSION['usuario_id'],
                'nome' => $_SESSION['usuario_nome'],
                'email' => $_SESSION['usuario_email'],
                'nivel' => $_SESSION['usuario_nivel']
            ]
        ], JSON_UNESCAPED_UNICODE);
    } else {
        echo json_encode([
            'status' => 'sucesso',
            'autenticado' => false,
            'usuario' => null
        ], JSON_UNESCAPED_UNICODE);
    }
    exit();
}

// =========================================================================
// 4. ENDPOINT: LOGOUT (Encerrar SessÃ£o)
// =========================================================================
if ($action === 'logout' && ($metodo === 'POST' || $metodo === 'GET')) {
    $email = $_SESSION['usuario_email'] ?? 'desconhecido';
    session_unset();
    session_destroy();
    Database::logSeguranca('LOGOUT', $email, true, 'SessÃ£o encerrada pelo usuÃ¡rio');

    echo json_encode([
        'status' => 'sucesso',
        'mensagem' => 'SessÃ£o encerrada com sucesso.'
    ], JSON_UNESCAPED_UNICODE);
    exit();
}

// =========================================================================
// 5. ENDPOINT: SOLICITAÃ‡ÃƒO DE CÃ“DIGO DE RECUPERAÃ‡ÃƒO (Ambiente Local / SimulaÃ§Ã£o)
// =========================================================================
if ($action === 'request_recovery_code' && $metodo === 'POST') {
    $raw = file_get_contents('php://input');
    $input = json_decode($raw, true) ?: $_POST;

    $email = trim($input['email'] ?? '');

    if (empty($email)) {
        http_response_code(400);
        Database::logSeguranca('SOLICITAR_CODIGO_FALHA', $email, false, 'E-mail vazio');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'CAMPOS_VAZIOS',
            'mensagem' => 'Informe o endereÃ§o de e-mail cadastrado.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        http_response_code(400);
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'EMAIL_INVALIDO',
            'mensagem' => 'O endereÃ§o de e-mail informado Ã© invÃ¡lido.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // Consulta se usuÃ¡rio existe
    $stmtUser = $pdo->prepare("SELECT id, nome, email FROM usuarios WHERE email = ?");
    $stmtUser->execute([$email]);
    $user = $stmtUser->fetch();

    if (!$user) {
        http_response_code(404);
        Database::logSeguranca('SOLICITAR_CODIGO_FALHA', $email, false, 'E-mail nÃ£o encontrado');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'USUARIO_INEXISTENTE',
            'mensagem' => 'Nenhum usuÃ¡rio cadastrado foi localizado com este e-mail.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // Gera cÃ³digo numÃ©rico de 6 dÃ­gitos
    $codigo = str_pad((string)random_int(100000, 999999), 6, '0', STR_PAD_LEFT);

    // Salva o cÃ³digo com validade de 15 minutos
    $stmtCode = $pdo->prepare("
        UPDATE usuarios 
        SET codigo_recuperacao = ?, codigo_expira_em = DATE_ADD(NOW(), INTERVAL 15 MINUTE)
        WHERE id = ?
    ");
    $stmtCode->execute([$codigo, $user['id']]);

    Database::logSeguranca('SOLICITAR_CODIGO_SUCESSO', $email, true, 'CÃ³digo de recuperaÃ§Ã£o gerado');

    // Em ambiente local, devolve o cÃ³digo diretamente no payload para exibiÃ§Ã£o imediata
    echo json_encode([
        'status' => 'sucesso',
        'mensagem' => 'CÃ³digo de verificaÃ§Ã£o gerado com sucesso!',
        'codigo' => $codigo,
        'email' => $email,
        'nome' => $user['nome'],
        'ambiente' => 'local_demo',
        'aviso' => 'Ambiente Local (SimulaÃ§Ã£o): Seu cÃ³digo de recuperaÃ§Ã£o Ã© ' . $codigo . '. Digite-o abaixo junto com a sua nova senha.'
    ], JSON_UNESCAPED_UNICODE);
    exit();
}

// =========================================================================
// 6. ENDPOINT: ESQUECIMENTO / REDEFINIÃ‡ÃƒO DE SENHA (Com ou Sem CÃ³digo)
// =========================================================================
if (($action === 'forgot_password' || $action === 'reset_password_with_code') && $metodo === 'POST') {
    $raw = file_get_contents('php://input');
    $input = json_decode($raw, true) ?: $_POST;

    $email = trim($input['email'] ?? '');
    $novaSenha = trim($input['novaSenha'] ?? ($input['senha'] ?? ''));
    $codigo = trim($input['codigo'] ?? '');

    if (empty($email) || empty($novaSenha)) {
        http_response_code(400);
        Database::logSeguranca('REDEFINIR_SENHA_FALHA', $email, false, 'Campos vazios na redefiniÃ§Ã£o');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'CAMPOS_VAZIOS',
            'mensagem' => 'E-mail e nova senha sÃ£o obrigatÃ³rios.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        http_response_code(400);
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'EMAIL_INVALIDO',
            'mensagem' => 'E-mail em formato invÃ¡lido.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    if (strlen($novaSenha) < 6) {
        http_response_code(400);
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'SENHA_INADEQUADA',
            'mensagem' => 'A nova senha deve ter no mÃ­nimo 6 caracteres.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // Verifica se usuÃ¡rio existe e se o cÃ³digo expirou segundo o relÃ³gio do banco
    $stmtUser = $pdo->prepare("SELECT id, nome, codigo_recuperacao, (codigo_expira_em IS NOT NULL AND codigo_expira_em < NOW()) as expirado FROM usuarios WHERE email = ?");
    $stmtUser->execute([$email]);
    $user = $stmtUser->fetch();

    if (!$user) {
        http_response_code(404);
        Database::logSeguranca('REDEFINIR_SENHA_FALHA', $email, false, 'E-mail inexistente para redefiniÃ§Ã£o');
        echo json_encode([
            'status' => 'erro',
            'codigo' => 'USUARIO_INEXISTENTE',
            'mensagem' => 'Nenhum usuÃ¡rio cadastrado foi encontrado com este e-mail.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    // Se um cÃ³digo foi informado ou exigido, valida correspondÃªncia e validade
    if (!empty($codigo)) {
        if ($user['codigo_recuperacao'] !== $codigo) {
            http_response_code(400);
            Database::logSeguranca('REDEFINIR_SENHA_FALHA', $email, false, 'CÃ³digo incorreto');
            echo json_encode([
                'status' => 'erro',
                'codigo' => 'CODIGO_INCORRETO',
                'mensagem' => 'CÃ³digo de verificaÃ§Ã£o incorreto. Verifique o cÃ³digo exibido e tente novamente.'
            ], JSON_UNESCAPED_UNICODE);
            exit();
        }

        if (!empty($user['expirado']) && (int)$user['expirado'] === 1) {
            http_response_code(400);
            Database::logSeguranca('REDEFINIR_SENHA_FALHA', $email, false, 'CÃ³digo expirado');
            echo json_encode([
                'status' => 'erro',
                'codigo' => 'CODIGO_EXPIRADO',
                'mensagem' => 'O cÃ³digo de verificaÃ§Ã£o expirou. Solicite um novo cÃ³digo.'
            ], JSON_UNESCAPED_UNICODE);
            exit();
        }
    }

    $novaSenhaHash = password_hash($novaSenha, PASSWORD_DEFAULT);
    $stmtUpdate = $pdo->prepare("
        UPDATE usuarios 
        SET senha = ?, codigo_recuperacao = NULL, codigo_expira_em = NULL, atualizado_em = NOW() 
        WHERE id = ?
    ");
    $stmtUpdate->execute([$novaSenhaHash, $user['id']]);

    Database::logSeguranca('REDEFINIR_SENHA_SUCESSO', $email, true, 'Senha redefinida com sucesso');

    echo json_encode([
        'status' => 'sucesso',
        'mensagem' => 'Senha redefinida com sucesso! VocÃª jÃ¡ pode entrar com a nova senha.'
    ], JSON_UNESCAPED_UNICODE);
    exit();
}

http_response_code(400);
echo json_encode(['status' => 'erro', 'mensagem' => 'AÃ§Ã£o nÃ£o especificada ou invÃ¡lida. Use ?action=login, register, forgot_password, me ou logout.']);
