<?php
/**
 * ============================================================================
 * PROJETO CHICO B.E.T — BALANCEAMENTO ESTRATÉGICO DE TIMES (IFBA EUNÁPOLIS)
 * CURSO: ANÁLISE E DESENVOLVIMENTO DE SISTEMAS — 4º SEMESTRE
 * DISCIPLINA: PROGRAMAÇÃO WEB | DOCENTE: PROFª ANA CRISTINA LINHARES
 * ============================================================================
 * 
 * ARQUIVO: api/baba.php
 * CAMADA: Histórico de Babas e Persistência de Partidas (Session & Match Controller)
 * 
 * RESPONSÁVEIS / ESTUDANTES:
 * - Ana Beatriz de Andrade Casiano & Daniele Soares de Araujo
 *   -> O que quiseram fazer: Criaram a persistência atômica das sessões de baba no MySQL.
 *      Na rota POST, abrem transação atômica (PDO::beginTransaction) para gravar de forma
 *      íntegra a sessão na tabela `babas`, cada uma das equipes na tabela `baba_times` e
 *      o cronograma de confrontos do rodízio na tabela `baba_partidas`.
 *      Na rota GET, disponibilizam o histórico consolidado de confrontos e métricas.
 * ============================================================================
 */

require_once __DIR__ . '/db.php';

header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Access-Control-Allow-Headers, Authorization, X-Requested-With');

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

try {
    $pdo = Database::getConnection();
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode(['status' => 'erro', 'mensagem' => 'Erro ao conectar ao banco SQL: ' . $e->getMessage()]);
    exit();
}

$metodo = $_SERVER['REQUEST_METHOD'];

if ($metodo === 'GET') {
    try {
        $stmt = $pdo->query("SELECT * FROM babas ORDER BY id DESC LIMIT 20");
        $babas = $stmt->fetchAll();

        $historico = [];
        foreach ($babas as $b) {
            $babaId = $b['id'];

            // Busca os times desse baba
            $stmtTimes = $pdo->prepare("SELECT * FROM baba_times WHERE baba_id = ?");
            $stmtTimes->execute([$babaId]);
            $times = [];
            while ($t = $stmtTimes->fetch()) {
                $times[] = [
                    'nome' => $t['nome_time'],
                    'mediaOVR' => (float)$t['media_ovr'],
                    'mediaTitulares' => (float)$t['media_titulares'],
                    'jogadores' => json_decode($t['jogadores_json'], true) ?: [],
                    'reservas' => json_decode($t['reservas_json'], true) ?: []
                ];
            }

            // Busca as partidas
            $stmtPartidas = $pdo->prepare("SELECT * FROM baba_partidas WHERE baba_id = ? ORDER BY numero_partida ASC");
            $stmtPartidas->execute([$babaId]);
            $partidas = [];
            while ($p = $stmtPartidas->fetch()) {
                $partidas[] = [
                    'numero' => (int)$p['numero_partida'],
                    'timeA' => $p['time_a'],
                    'timeB' => $p['time_b'],
                    'goleiroA' => $p['goleiro_a'],
                    'goleiroB' => $p['goleiro_b'],
                    'detalhes' => json_decode($p['detalhes_json'], true)
                ];
            }

            $historico[] = [
                'id' => $b['id'],
                'data' => date('d/m/Y H:i', strtotime($b['criado_em'])),
                'numTimes' => (int)$b['num_times'],
                'modoGoleiro' => $b['modo_goleiro'],
                'diferencaOVR' => (float)$b['diferenca_ovr'],
                'diferencaTitulares' => (float)$b['diferenca_titulares'],
                'times' => $times,
                'partidas' => $partidas
            ];
        }

        echo json_encode([
            'status' => 'sucesso',
            'origem' => 'mysql_pdo',
            'total' => count($historico),
            'historico' => $historico
        ], JSON_UNESCAPED_UNICODE);
        exit();

    } catch (Exception $e) {
        http_response_code(500);
        echo json_encode(['status' => 'erro', 'mensagem' => 'Erro ao carregar histÃ³rico: ' . $e->getMessage()]);
        exit();
    }
}

if ($metodo === 'POST') {
    $raw = file_get_contents('php://input');
    $input = json_decode($raw, true);

    if (!$input) {
        http_response_code(400);
        echo json_encode(['status' => 'erro', 'mensagem' => 'Dados JSON invÃ¡lidos']);
        exit();
    }

    $res = $input['resultado'] ?? $input;
    $times = $res['times'] ?? $input['times'] ?? [];
    $partidas = $input['partidas'] ?? $res['partidas'] ?? [];
    $numTimes = count($times);
    $diffOVR = floatval($res['diferencaOVR'] ?? $input['diferencaOVR'] ?? 0);
    $diffTit = floatval($res['diferencaTitulares'] ?? $input['diferencaTitulares'] ?? 0);
    $modoGoleiro = $res['modoGoleiro'] ?? $input['modoGoleiro'] ?? 'com';

    $pdo->beginTransaction();
    try {
        // 1. Insere o registro em babas
        $stmtBaba = $pdo->prepare("
            INSERT INTO babas (data_baba, num_times, modo_goleiro, diferenca_ovr, diferenca_titulares)
            VALUES (CURDATE(), ?, ?, ?, ?)
        ");
        $stmtBaba->execute([$numTimes, $modoGoleiro, $diffOVR, $diffTit]);
        $babaId = $pdo->lastInsertId();

        // 2. Insere os times
        $stmtTime = $pdo->prepare("
            INSERT INTO baba_times (baba_id, nome_time, media_ovr, media_titulares, jogadores_json, reservas_json)
            VALUES (?, ?, ?, ?, ?, ?)
        ");
        foreach ($times as $t) {
            $stmtTime->execute([
                $babaId,
                $t['nome'] ?? 'Time',
                floatval($t['mediaOVR'] ?? 0),
                floatval($t['mediaTitulares'] ?? 0),
                json_encode($t['jogadores'] ?? [], JSON_UNESCAPED_UNICODE),
                json_encode($t['reservas'] ?? [], JSON_UNESCAPED_UNICODE)
            ]);
        }

        // 3. Insere as partidas do rodÃ­zio
        $stmtPartida = $pdo->prepare("
            INSERT INTO baba_partidas (baba_id, numero_partida, time_a, time_b, goleiro_a, goleiro_b, detalhes_json)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ");
        $numPartida = 1;
        foreach ($partidas as $p) {
            $stmtPartida->execute([
                $babaId,
                $numPartida++,
                $p['timeA'] ?? ($p['time1'] ?? 'Time 1'),
                $p['timeB'] ?? ($p['time2'] ?? 'Time 2'),
                is_string($p['goleiroA'] ?? null) ? $p['goleiroA'] : json_encode($p['goleiroA'] ?? null),
                is_string($p['goleiroB'] ?? null) ? $p['goleiroB'] : json_encode($p['goleiroB'] ?? null),
                json_encode($p, JSON_UNESCAPED_UNICODE)
            ]);
        }

        // 4. Se veio elenco atualizado (contadores de fila e gol), atualiza os jogadores
        if (!empty($input['elencoAtualizado']) && is_array($input['elencoAtualizado'])) {
            $stmtUpdateContadores = $pdo->prepare("
                UPDATE jogadores 
                SET jogos_fora_seguidos = ?, vezes_no_gol = ?
                WHERE id = ?
            ");
            foreach ($input['elencoAtualizado'] as $j) {
                if (!empty($j['id'])) {
                    $stmtUpdateContadores->execute([
                        intval($j['jogosForaSeguidos'] ?? 0),
                        intval($j['vezesNoGol'] ?? 0),
                        $j['id']
                    ]);
                }
            }
        }

        $pdo->commit();

        echo json_encode([
            'status' => 'sucesso',
            'origem' => 'mysql_pdo',
            'mensagem' => 'Baba e rodÃ­zio salvos com sucesso no banco de dados!',
            'babaId' => $babaId
        ], JSON_UNESCAPED_UNICODE);
        exit();

    } catch (Exception $e) {
        $pdo->rollBack();
        http_response_code(500);
        echo json_encode(['status' => 'erro', 'mensagem' => 'Erro ao salvar baba no banco: ' . $e->getMessage()]);
        exit();
    }
}

http_response_code(405);
echo json_encode(['status' => 'erro', 'mensagem' => 'MÃ©todo nÃ£o permitido']);
