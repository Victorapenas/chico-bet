<?php
/**
 * api/setup_db.php — Script de Inicialização, Migração e Seed do Banco de Dados
 * Chico B.E.T — IFBA Campus Eunápolis
 */

require_once __DIR__ . '/db.php';

header('Content-Type: application/json; charset=utf-8');

try {
    $pdo = Database::getConnection();

    // 1. Executa o script database.sql
    $sqlFile = __DIR__ . '/../database.sql';
    if (!file_exists($sqlFile)) {
        throw new Exception("Arquivo database.sql não encontrado.");
    }

    $sql = file_get_contents($sqlFile);
    $pdo->exec($sql);

    // 2. Cria usuário administrador padrão caso não exista
    $stmt = $pdo->prepare("SELECT id FROM usuarios WHERE email = ?");
    $stmt->execute(['admin@chico.bet']);
    $adminExistente = $stmt->fetch();

    if (!$adminExistente) {
        $senhaHash = password_hash('admin123', PASSWORD_DEFAULT);
        $insertAdmin = $pdo->prepare("INSERT INTO usuarios (nome, email, senha, nivel, status) VALUES (?, ?, ?, 'admin', 'ativo')");
        $insertAdmin->execute(['Administrador Chico BET', 'admin@chico.bet', $senhaHash]);
    }

    // 3. Migra os jogadores de data/jogadores.json caso a tabela esteja vazia ou incompleta
    $countStmt = $pdo->query("SELECT COUNT(*) as total FROM jogadores");
    $totalAtual = $countStmt->fetch()['total'];

    $jogadoresMigrados = 0;
    $dataFile = __DIR__ . '/../data/jogadores.json';
    if (file_exists($dataFile)) {
        $jogadoresJson = json_decode(file_get_contents($dataFile), true);
        if (is_array($jogadoresJson)) {
            $stmtInsert = $pdo->prepare("
                INSERT INTO jogadores (
                    id, nome, apelido, posicao, posicao_secundaria, perna, status, categoria,
                    origem, pais, bandeira, time_origem, foto,
                    rit, fin, pas, dri, def, fis, ovr, jogos_fora_seguidos, vezes_no_gol
                ) VALUES (
                    :id, :nome, :apelido, :posicao, :posicaoSecundaria, :perna, :status, :categoria,
                    :origem, :pais, :bandeira, :time, :foto,
                    :rit, :fin, :pas, :dri, :def, :fis, :ovr, :jogosForaSeguidos, :vezesNoGol
                ) ON DUPLICATE KEY UPDATE
                    nome = VALUES(nome),
                    apelido = VALUES(apelido),
                    posicao = VALUES(posicao),
                    posicao_secundaria = VALUES(posicao_secundaria),
                    perna = VALUES(perna),
                    status = VALUES(status),
                    categoria = VALUES(categoria),
                    origem = VALUES(origem),
                    pais = VALUES(pais),
                    bandeira = VALUES(bandeira),
                    time_origem = VALUES(time_origem),
                    foto = VALUES(foto),
                    rit = VALUES(rit),
                    fin = VALUES(fin),
                    pas = VALUES(pas),
                    dri = VALUES(dri),
                    def = VALUES(def),
                    fis = VALUES(fis),
                    ovr = VALUES(ovr),
                    jogos_fora_seguidos = VALUES(jogos_fora_seguidos),
                    vezes_no_gol = VALUES(vezes_no_gol)
            ");

            foreach ($jogadoresJson as $j) {
                $stats = $j['stats'] ?? ['rit' => 70, 'fin' => 70, 'pas' => 70, 'dri' => 70, 'def' => 70, 'fis' => 70];
                $stmtInsert->execute([
                    ':id' => $j['id'] ?? ('j_' . uniqid()),
                    ':nome' => $j['nome'] ?? 'Jogador',
                    ':apelido' => $j['apelido'] ?? ($j['nome'] ?? 'Jogador'),
                    ':posicao' => strtoupper($j['posicao'] ?? 'MEI'),
                    ':posicaoSecundaria' => !empty($j['posicaoSecundaria']) ? strtoupper($j['posicaoSecundaria']) : null,
                    ':perna' => $j['perna'] ?? 'R',
                    ':status' => $j['status'] ?? 'mensalista',
                    ':categoria' => $j['categoria'] ?? ($j['status'] ?? 'mensalista'),
                    ':origem' => $j['origem'] ?? 'Eunápolis',
                    ':pais' => $j['pais'] ?? 'Brasil',
                    ':bandeira' => $j['bandeira'] ?? 'BR',
                    ':time' => $j['time'] ?? 'IFBA Eunápolis',
                    ':foto' => $j['foto'] ?? '',
                    ':rit' => intval($stats['rit'] ?? 70),
                    ':fin' => intval($stats['fin'] ?? 70),
                    ':pas' => intval($stats['pas'] ?? 70),
                    ':dri' => intval($stats['dri'] ?? 70),
                    ':def' => intval($stats['def'] ?? 70),
                    ':fis' => intval($stats['fis'] ?? 70),
                    ':ovr' => intval($j['ovr'] ?? 70),
                    ':jogosForaSeguidos' => intval($j['jogosForaSeguidos'] ?? 0),
                    ':vezesNoGol' => intval($j['vezesNoGol'] ?? 0)
                ]);
                $jogadoresMigrados++;
            }
        }
    }

    $retorno = [
        'status' => 'sucesso',
        'mensagem' => 'Banco de dados chico_bet inicializado com sucesso!',
        'tabelas_criadas' => ['usuarios', 'jogadores', 'babas', 'baba_times', 'baba_partidas', 'logs_seguranca'],
        'admin_criado' => 'admin@chico.bet (senha: admin123)',
        'jogadores_migrados' => $jogadoresMigrados
    ];

    echo json_encode($retorno, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE);

} catch (Exception $e) {
    http_response_code(500);
    echo json_encode([
        'status' => 'erro',
        'mensagem' => 'Erro na inicialização do banco: ' . $e->getMessage()
    ], JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE);
}
