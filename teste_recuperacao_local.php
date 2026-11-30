<?php
/**
 * teste_recuperacao_local.php — Validação completa do fluxo de Cadastro e Recuperação de Senha com Código Local
 */

require_once __DIR__ . '/api/db.php';
$pdo = Database::getConnection();

echo "========================================================================\n";
echo "TESTE DO FLUXO DE CADASTRO E RECUPERAÇÃO DE SENHA (AMBIENTE LOCAL)\n";
echo "========================================================================\n\n";

$emailTeste = 'aluno_teste_' . uniqid() . '@ifba.edu.br';
$senhaInicial = 'senha_inicial_123';
$novaSenha = 'senha_redefinida_456';
$nomeTeste = 'Discente Teste IFBA';

// 1. Teste de Criação de Conta (Registro)
echo "[1] Testando Criação de Conta (Registro)...\n";
$ch = curl_init('http://127.0.0.1:8080/api/auth.php?action=register');
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_POST, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode([
    'nome' => $nomeTeste,
    'email' => $emailTeste,
    'senha' => $senhaInicial
]));
curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
$resp = curl_exec($ch);
$code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

$dataReg = json_decode($resp, true);
if ($code === 200 && ($dataReg['status'] ?? '') === 'sucesso') {
    echo "  -> Sucesso: Usuário cadastrado com ID " . ($dataReg['usuario']['id'] ?? '') . "\n";
} else {
    echo "  -> Falha no cadastro: $resp (HTTP $code)\n";
    exit(1);
}

// 2. Teste de Login com a Senha Inicial
echo "\n[2] Testando Login com a Senha Inicial...\n";
$ch = curl_init('http://127.0.0.1:8080/api/auth.php?action=login');
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_POST, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode([
    'email' => $emailTeste,
    'senha' => $senhaInicial
]));
curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
$resp = curl_exec($ch);
$code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

$dataLogin = json_decode($resp, true);
if ($code === 200 && ($dataLogin['status'] ?? '') === 'sucesso') {
    echo "  -> Sucesso: Login efetuado com a senha inicial!\n";
} else {
    echo "  -> Falha no login: $resp (HTTP $code)\n";
    exit(1);
}

// 3. Teste de Solicitação de Código de Recuperação (Ambiente Local)
echo "\n[3] Testando Solicitação de Código em Ambiente Local...\n";
$ch = curl_init('http://127.0.0.1:8080/api/auth.php?action=request_recovery_code');
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_POST, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode(['email' => $emailTeste]));
curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
$resp = curl_exec($ch);
$code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

$dataCode = json_decode($resp, true);
$codigoGerado = $dataCode['codigo'] ?? '';
if ($code === 200 && !empty($codigoGerado) && strlen($codigoGerado) === 6) {
    echo "  -> Sucesso: Código de 6 dígitos gerado e retornado para exibição na tela!\n";
    echo "  -> Código retornado na resposta local: [$codigoGerado]\n";
    echo "  -> Mensagem de aviso local: " . ($dataCode['aviso'] ?? '') . "\n";
} else {
    echo "  -> Falha ao solicitar código: $resp (HTTP $code)\n";
    exit(1);
}

// 4. Teste de Tentativa com Código Incorreto (Segurança)
echo "\n[4] Testando Bloqueio com Código Incorreto (Segurança)...\n";
$ch = curl_init('http://127.0.0.1:8080/api/auth.php?action=reset_password_with_code');
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_POST, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode([
    'email' => $emailTeste,
    'codigo' => '999999', // Código falso
    'novaSenha' => $novaSenha
]));
curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
$resp = curl_exec($ch);
$code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

$dataFake = json_decode($resp, true);
if ($code === 400 && ($dataFake['codigo'] ?? '') === 'CODIGO_INCORRETO') {
    echo "  -> Sucesso: Tentativa com código incorreto foi barrada corretamente!\n";
} else {
    echo "  -> Falha de segurança: Aceitou código incorreto ou erro inesperado: $resp (HTTP $code)\n";
    exit(1);
}

// 5. Teste de Redefinição com o Código Correto
echo "\n[5] Testando Redefinição com o Código Correto Gerado...\n";
$ch = curl_init('http://127.0.0.1:8080/api/auth.php?action=reset_password_with_code');
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_POST, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode([
    'email' => $emailTeste,
    'codigo' => $codigoGerado,
    'novaSenha' => $novaSenha
]));
curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
$resp = curl_exec($ch);
$code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

$dataReset = json_decode($resp, true);
if ($code === 200 && ($dataReset['status'] ?? '') === 'sucesso') {
    echo "  -> Sucesso: Senha redefinida no MySQL via hash BCRYPT!\n";
} else {
    echo "  -> Falha na redefinição: $resp (HTTP $code)\n";
    exit(1);
}

// 6. Teste de Login com a Nova Senha Redefinida
echo "\n[6] Testando Login com a Nova Senha Redefinida...\n";
$ch = curl_init('http://127.0.0.1:8080/api/auth.php?action=login');
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_POST, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode([
    'email' => $emailTeste,
    'senha' => $novaSenha
]));
curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
$resp = curl_exec($ch);
$code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

$dataNewLogin = json_decode($resp, true);
if ($code === 200 && ($dataNewLogin['status'] ?? '') === 'sucesso') {
    echo "  -> Sucesso: Login realizado com a nova senha redefinida!\n";
} else {
    echo "  -> Falha no login pós-redefinição: $resp (HTTP $code)\n";
    exit(1);
}

// 7. Limpeza do usuário de teste
$pdo->prepare("DELETE FROM usuarios WHERE email = ?")->execute([$emailTeste]);
echo "\n[7] Usuário de teste limpo com sucesso do banco de dados.\n";

echo "\n========================================================================\n";
echo "TODOS OS 7 PASSOS DO FLUXO DE AUTENTICAÇÃO LOCAL PASSARAM COM 100% DE SUCESSO!\n";
echo "========================================================================\n";
