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
header('Access-Control-Allow-Methods: GET, POST, DELETE, OPTIONS');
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
                $detalhes = json_decode($p['detalhes_json'], true);
                $basePartida = [
                    'numero' => (int)$p['numero_partida'],
                    'timeA' => $p['time_a'],
                    'timeB' => $p['time_b'],
                    'goleiroA' => $p['goleiro_a'],
                    'goleiroB' => $p['goleiro_b'],
                    'detalhes' => $detalhes
                ];
                if (is_array($detalhes)) {
                    $partidas[] = array_merge($detalhes, $basePartida);
                } else {
                    $partidas[] = $basePartida;
                }
            }

            $historico[] = [
                'id' => (int)$b['id'],
                'babaId' => (int)$b['id'],
                'data' => date('d/m/Y H:i', strtotime($b['criado_em'])),
                'criadoEm' => $b['criado_em'],
                'numTimes' => (int)$b['num_times'],
                'tamanhoTime' => (int)($b['tamanho_time'] ?? 6),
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
        echo json_encode(['status' => 'erro', 'mensagem' => 'Erro ao carregar histórico: ' . $e->getMessage()]);
        exit();
    }
}

if ($metodo === 'POST') {
    $raw = file_get_contents('php://input');
    $input = json_decode($raw, true);

    if (!$input) {
        http_response_code(400);
        echo json_encode(['status' => 'erro', 'mensagem' => 'Dados JSON inválidos']);
        exit();
    }

    // Remove recursivamente fotos base64 grandes para nunca estourar TEXT ou max_allowed_packet
    $sanitizarJson = function ($valor) use (&$sanitizarJson) {
        if (is_string($valor)) {
            if (strpos($valor, 'data:') === 0 && strlen($valor) > 500) {
                return '';
            }
            return $valor;
        }
        if (is_array($valor)) {
            $limpo = [];
            foreach ($valor as $k => $v) {
                if ($k === 'foto' && is_string($v) && (strpos($v, 'data:') === 0 || strlen($v) > 300)) {
                    $limpo[$k] = '';
                } else {
                    $limpo[$k] = $sanitizarJson($v);
                }
            }
            return $limpo;
        }
        return $valor;
    };

    $res = $input['resultado'] ?? $input;
    $times = $sanitizarJson($res['times'] ?? $input['times'] ?? []);
    $partidas = $sanitizarJson($input['partidas'] ?? $res['partidas'] ?? []);
    $numTimes = count($times);
    $tamanhoTime = intval($res['tamanhoTime'] ?? ($input['tamanhoTime'] ?? 6));
    $diffOVR = min(99.99, max(0, floatval($res['diferencaOVR'] ?? ($res['equilibrio']['diferencaGeral'] ?? ($input['diferencaOVR'] ?? 0)))));
    $diffTit = min(99.99, max(0, floatval($res['diferencaTitulares'] ?? ($res['equilibrio']['diferencaTitulares'] ?? ($input['diferencaTitulares'] ?? 0)))));
    $modoGoleiro = substr(strval($res['modoGoleiro'] ?? $input['modoGoleiro'] ?? 'com'), 0, 30);

    $pdo->beginTransaction();
    try {
        // 1. Insere o registro em babas
        $stmtBaba = $pdo->prepare("
            INSERT INTO babas (data_baba, num_times, tamanho_time, modo_goleiro, diferenca_ovr, diferenca_titulares)
            VALUES (CURDATE(), ?, ?, ?, ?, ?)
        ");
        $stmtBaba->execute([$numTimes, $tamanhoTime, $modoGoleiro, $diffOVR, $diffTit]);
        $babaId = (int)$pdo->lastInsertId();

        // 2. Insere os times
        $stmtTime = $pdo->prepare("
            INSERT INTO baba_times (baba_id, nome_time, media_ovr, media_titulares, jogadores_json, reservas_json)
            VALUES (?, ?, ?, ?, ?, ?)
        ");
        foreach ($times as $t) {
            $jogadoresTime = $t['jogadores'] ?? ($t['titulares'] ?? []);
            $mediaOvr = min(99.99, max(0, floatval($t['mediaOVR'] ?? ($t['mediaGeral'] ?? 0))));
            $mediaTit = min(99.99, max(0, floatval($t['mediaTitulares'] ?? $mediaOvr)));
            $stmtTime->execute([
                $babaId,
                substr(strval($t['nome'] ?? 'Time'), 0, 60),
                $mediaOvr,
                $mediaTit,
                json_encode($jogadoresTime, JSON_UNESCAPED_UNICODE),
                json_encode($t['reservas'] ?? [], JSON_UNESCAPED_UNICODE)
            ]);
        }

        // 3. Insere as partidas do rodízio
        $stmtPartida = $pdo->prepare("
            INSERT INTO baba_partidas (baba_id, numero_partida, time_a, time_b, goleiro_a, goleiro_b, detalhes_json)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ");
        $numPartida = 1;
        foreach ($partidas as $p) {
            $gkA = $p['goleiroTimeA'] ?? ($p['goleiroA'] ?? (is_array($p['goleiroObjA'] ?? null) ? ($p['goleiroObjA']['nome'] ?? '') : ''));
            $gkB = $p['goleiroTimeB'] ?? ($p['goleiroB'] ?? (is_array($p['goleiroObjB'] ?? null) ? ($p['goleiroObjB']['nome'] ?? '') : ''));
            $gkAStr = is_string($gkA) ? $gkA : json_encode($gkA, JSON_UNESCAPED_UNICODE);
            $gkBStr = is_string($gkB) ? $gkB : json_encode($gkB, JSON_UNESCAPED_UNICODE);
            $stmtPartida->execute([
                $babaId,
                intval($p['numero'] ?? $numPartida),
                substr(strval($p['timeA'] ?? ($p['time1'] ?? 'Time 1')), 0, 60),
                substr(strval($p['timeB'] ?? ($p['time2'] ?? 'Time 2')), 0, 60),
                substr($gkAStr, 0, 100),
                substr($gkBStr, 0, 100),
                json_encode($p, JSON_UNESCAPED_UNICODE)
            ]);
            $numPartida++;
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
            'mensagem' => 'Sorteio salvo com sucesso no banco de dados!',
            'babaId' => $babaId
        ], JSON_UNESCAPED_UNICODE);
        exit();

    } catch (Exception $e) {
        $pdo->rollBack();
        http_response_code(500);
        echo json_encode(['status' => 'erro', 'mensagem' => 'Erro ao salvar sorteio no banco: ' . $e->getMessage()]);
        exit();
    }
}

if ($metodo === 'DELETE') {
    $raw = file_get_contents('php://input');
    $input = json_decode($raw, true);
    $id = intval($_GET['id'] ?? ($input['id'] ?? 0));

    if ($id <= 0) {
        http_response_code(400);
        echo json_encode(['status' => 'erro', 'mensagem' => 'ID do sorteio inválido']);
        exit();
    }

    try {
        $stmtDel = $pdo->prepare("DELETE FROM babas WHERE id = ?");
        $stmtDel->execute([$id]);
        echo json_encode([
            'status' => 'sucesso',
            'mensagem' => 'Sorteio excluído do histórico.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    } catch (Exception $e) {
        http_response_code(500);
        echo json_encode(['status' => 'erro', 'mensagem' => 'Erro ao excluir sorteio: ' . $e->getMessage()]);
        exit();
    }
}

http_response_code(405);
echo json_encode(['status' => 'erro', 'mensagem' => 'Método não permitido']);
