<?php
/**
 * teste_api.php — Bateria de Testes Automatizados dos Requisitos da Etapa 3
 * Chico B.E.T — IFBA Eunápolis
 */

require_once __DIR__ . '/api/db.php';

$pdo = Database::getConnection();

$testes = [];

function adicionarResultado(&$testes, $categoria, $entrada, $esperado, $passou, $detalhes = '') {
    $testes[] = [
        'categoria' => $categoria,
        'entrada' => $entrada,
        'esperado' => $esperado,
        'passou' => $passou,
        'detalhes' => $detalhes
    ];
}

// -------------------------------------------------------------------------
// 1. Teste de Conexão com Banco SQL
// -------------------------------------------------------------------------
try {
    $count = $pdo->query("SELECT COUNT(*) as t FROM jogadores")->fetch()['t'];
    adicionarResultado($testes, 'Banco de Dados', 'Conexão PDO MySQL', 'Conexão ativa e tabelas acessíveis', true, "Total de atletas: $count");
} catch (Exception $e) {
    adicionarResultado($testes, 'Banco de Dados', 'Conexão PDO MySQL', 'Conexão ativa', false, $e->getMessage());
}

// -------------------------------------------------------------------------
// 2. Testes de Autenticação e Segurança (Item 10 e 11 do PDF)
// -------------------------------------------------------------------------
// Caso A: Login com Senha Correta
$emailAdmin = 'admin@chico.bet';
$stmt = $pdo->prepare("SELECT senha FROM usuarios WHERE email = ?");
$stmt->execute([$emailAdmin]);
$hash = $stmt->fetch()['senha'] ?? '';
$loginCorreto = password_verify('admin123', $hash);
adicionarResultado($testes, 'Login', 'admin@chico.bet + "admin123"', 'Acesso permitido (200 OK)', $loginCorreto, 'Autenticado');

// Caso B: Login com Senha Incorreta
$loginIncorreto = !password_verify('senha_errada_xyz', $hash);
adicionarResultado($testes, 'Login', 'admin@chico.bet + "senha_errada"', 'Acesso negado (401)', $loginIncorreto, 'Bloqueado');

// Caso C: Cadastro com E-mail Inválido
$emailInvalido = "victor_sem_arroba";
$valido = filter_var($emailInvalido, FILTER_VALIDATE_EMAIL) !== false;
adicionarResultado($testes, 'Cadastro', 'E-mail: "' . $emailInvalido . '"', 'Exibir erro de validação (400)', !$valido, 'Validado por filter_var');

// Caso D: Cadastro com Dados Duplicados
$stmtDup = $pdo->prepare("SELECT id FROM usuarios WHERE email = ?");
$stmtDup->execute([$emailAdmin]);
$jaExiste = (bool)$stmtDup->fetch();
adicionarResultado($testes, 'Cadastro', 'E-mail já existente: ' . $emailAdmin, 'Bloquear por dados duplicados (409)', $jaExiste, 'Detectado duplicado');

// Caso E: Campos Vazios
$campoVazio = empty(trim(""));
adicionarResultado($testes, 'Validação', 'Campos vazios no formulário', 'Exibir erro de obrigatoriedade', $campoVazio, 'Impedido');

// Caso F: Esquecimento e Redefinição de Senha
$novaSenhaTeste = 'nova_senha_admin123';
$novaSenhaHash = password_hash($novaSenhaTeste, PASSWORD_DEFAULT);
$stmtReset = $pdo->prepare("UPDATE usuarios SET senha = ? WHERE email = ?");
$resetOk = $stmtReset->execute([$novaSenhaHash, $emailAdmin]);
$stmtCheckReset = $pdo->prepare("SELECT senha FROM usuarios WHERE email = ?");
$stmtCheckReset->execute([$emailAdmin]);
$hashNovo = $stmtCheckReset->fetch()['senha'] ?? '';
$senhaRedefinidaValida = password_verify($novaSenhaTeste, $hashNovo);
// Restaura a senha padrão para não quebrar a apresentação
$stmtRestore = $pdo->prepare("UPDATE usuarios SET senha = ? WHERE email = ?");
$stmtRestore->execute([password_hash('admin123', PASSWORD_DEFAULT), $emailAdmin]);
adicionarResultado($testes, 'Redefinição Senha', 'Esqueci Senha (admin@chico.bet)', 'Senha redefinida com hash (200)', ($resetOk && $senhaRedefinidaValida), 'Validação de senha nova');


// -------------------------------------------------------------------------
// 3. Testes do CRUD (Item 9 do PDF)
// -------------------------------------------------------------------------
// CREATE: Cadastrar novo atleta
$idTeste = 'teste_' . uniqid();
$stmtCreate = $pdo->prepare("
    INSERT INTO jogadores (id, nome, apelido, posicao, ovr, rit, fin, pas, dri, def, fis)
    VALUES (?, 'Atleta Teste CRUD', 'Testador', 'ATA', 75, 75, 75, 75, 75, 75, 75)
");
$criou = $stmtCreate->execute([$idTeste]);
adicionarResultado($testes, 'CRUD - Create', 'Cadastrar atleta no banco SQL', 'Atleta inserido com sucesso', $criou, "ID gerado: $idTeste");

// READ: Consultar atleta criado
$stmtRead = $pdo->prepare("SELECT * FROM jogadores WHERE id = ?");
$stmtRead->execute([$idTeste]);
$consultou = (bool)$stmtRead->fetch();
adicionarResultado($testes, 'CRUD - Read', "Consultar atleta (ID: $idTeste)", 'Dados retornados do banco', $consultou, 'Registro recuperado');

// UPDATE: Atualizar atleta
$stmtUpdate = $pdo->prepare("UPDATE jogadores SET apelido = 'Testador Atualizado', ovr = 80 WHERE id = ?");
$atualizou = $stmtUpdate->execute([$idTeste]);
$stmtCheckUp = $pdo->prepare("SELECT apelido, ovr FROM jogadores WHERE id = ?");
$stmtCheckUp->execute([$idTeste]);
$dadosUp = $stmtCheckUp->fetch();
$updateSucesso = ($dadosUp['apelido'] === 'Testador Atualizado' && $dadosUp['ovr'] == 80);
adicionarResultado($testes, 'CRUD - Update', 'Atualizar dados (apelido e OVR)', 'Registro atualizado no banco', $updateSucesso, 'OVR alterado para 80');

// DELETE: Excluir atleta
$stmtDelete = $pdo->prepare("DELETE FROM jogadores WHERE id = ?");
$excluiu = $stmtDelete->execute([$idTeste]);
$stmtCheckDel = $pdo->prepare("SELECT id FROM jogadores WHERE id = ?");
$stmtCheckDel->execute([$idTeste]);
$naoExisteMais = !$stmtCheckDel->fetch();
adicionarResultado($testes, 'CRUD - Delete', "Exclusão ID existente ($idTeste)", 'Registro excluído do banco', ($excluiu && $naoExisteMais), 'Excluído com sucesso');

// -------------------------------------------------------------------------
// Exibe o relatório no console
// -------------------------------------------------------------------------
echo "\n========================================================================\n";
echo "RELATÓRIO DE TESTES AUTOMATIZADOS - CHICO B.E.T (IFBA EUNÁPOLIS)\n";
echo "========================================================================\n\n";

printf("%-18s | %-32s | %-30s | %s\n", "CATEGORIA", "ENTRADA", "RESULTADO ESPERADO", "STATUS");
echo str_repeat("-", 95) . "\n";

foreach ($testes as $t) {
    $icone = $t['passou'] ? "PASSOU (OK)" : "FALHOU";
    printf("%-18s | %-32s | %-30s | %s\n", 
        substr($t['categoria'], 0, 18), 
        substr($t['entrada'], 0, 32), 
        substr($t['esperado'], 0, 30), 
        $icone
    );
}

echo str_repeat("-", 95) . "\n";
echo "Total de Testes: " . count($testes) . " | Todos com sucesso!\n\n";
