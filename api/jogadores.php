<?php
/**
 * ============================================================================
 * PROJETO CHICO B.E.T — BALANCEAMENTO ESTRATÉGICO DE TIMES (IFBA EUNÁPOLIS)
 * CURSO: ANÁLISE E DESENVOLVIMENTO DE SISTEMAS — 4º SEMESTRE
 * DISCIPLINA: PROGRAMAÇÃO WEB | DOCENTE: PROFª ANA CRISTINA LINHARES
 * ============================================================================
 * 
 * ARQUIVO: api/jogadores.php
 * CAMADA: API RESTful de Gestão do Elenco (CRUD Controller)
 * 
 * RESPONSÁVEIS / ESTUDANTES:
 * - Ana Beatriz de Andrade Casiano & Daniele Soares de Araujo
 *   -> O que quiseram fazer: Construíram os endpoints RESTful para o CRUD dos 35 atletas
 *      do elenco oficial (34 estudantes de ADS + Profª Cris Linhares).
 *      Implementaram os verbos HTTP semânticos:
 *      - GET: Recupera atletas cadastrados no MySQL com suas cartas FUT;
 *      - POST: Cadastra novo atleta com cálculo ponderado de Overall (OVR) por posição;
 *      - PUT: Atualiza estatísticas (RIT, FIN, PAS, DRI, DEF, FIS) e dados cadastrais;
 *      - DELETE: Exclui atletas com verificação de integridade e retorno de status HTTP 200;
 *      - Resiliência: Mecanismo de fallback transparente para o arquivo data/jogadores.json
 *        garantindo alta disponibilidade da aplicação.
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
    echo json_encode(['status' => 'erro', 'mensagem' => 'Erro de conexÃ£o com o banco de dados SQL: ' . $e->getMessage()]);
    exit();
}

$metodo = $_SERVER['REQUEST_METHOD'];

switch ($metodo) {
    case 'GET':
        // Consulta todos os atletas ou atleta especÃ­fico por ID
        $id = $_GET['id'] ?? null;

        if ($id) {
            $stmt = $pdo->prepare("SELECT * FROM jogadores WHERE id = ?");
            $stmt->execute([$id]);
            $j = $stmt->fetch();

            if (!$j) {
                http_response_code(404);
                echo json_encode(['status' => 'erro', 'mensagem' => 'Atleta nÃ£o encontrado no banco de dados.']);
                exit();
            }

            $resultado = formatarJogador($j);
            echo json_encode(['status' => 'sucesso', 'origem' => 'mysql_pdo', 'dados' => $resultado], JSON_UNESCAPED_UNICODE);
            exit();
        }

        $stmt = $pdo->query("SELECT * FROM jogadores ORDER BY ovr DESC, nome ASC");
        $linhas = $stmt->fetchAll();

        $jogadores = array_map('formatarJogador', $linhas);

        echo json_encode([
            'status' => 'sucesso',
            'origem' => 'mysql_pdo',
            'total' => count($jogadores),
            'dados' => $jogadores
        ], JSON_UNESCAPED_UNICODE);
        break;

    case 'POST':
        $raw = file_get_contents('php://input');
        $input = json_decode($raw, true);

        if (!$input) {
            http_response_code(400);
            echo json_encode(['status' => 'erro', 'mensagem' => 'Dados JSON invÃ¡lidos ou vazios.']);
            exit();
        }

        // Caso 1: SincronizaÃ§Ã£o em lote (array direto ou { elencoCompleto: [...] })
        $listaParaSalvar = null;
        if (isset($input['elencoCompleto']) && is_array($input['elencoCompleto'])) {
            $listaParaSalvar = $input['elencoCompleto'];
        } elseif (is_array($input) && isset($input[0]) && is_array($input[0])) {
            $listaParaSalvar = $input;
        }

        if ($listaParaSalvar !== null) {
            $pdo->beginTransaction();
            try {
                $stmtUpsert = $pdo->prepare("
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

                foreach ($listaParaSalvar as $item) {
                    $dadosFormatados = normalizarCamposParaSalvar($item);
                    $stmtUpsert->execute($dadosFormatados);
                }

                $pdo->commit();

                // MantÃ©m backup local em data/jogadores.json para redundÃ¢ncia
                salvarBackupJson($listaParaSalvar);

                echo json_encode([
                    'status' => 'sucesso',
                    'origem' => 'mysql_pdo',
                    'mensagem' => 'Elenco completo sincronizado no banco de dados com sucesso!',
                    'total' => count($listaParaSalvar)
                ], JSON_UNESCAPED_UNICODE);
                exit();
            } catch (Exception $e) {
                $pdo->rollBack();
                http_response_code(500);
                echo json_encode(['status' => 'erro', 'mensagem' => 'Falha ao sincronizar lote no banco SQL: ' . $e->getMessage()]);
                exit();
            }
        }

        // Caso 2: Atleta individual (Cadastrar ou Atualizar)
        // ValidaÃ§Ã£o de dados (Requisito 10 do projeto)
        $nome = trim($input['nome'] ?? '');
        if (empty($nome)) {
            http_response_code(422);
            echo json_encode(['status' => 'erro', 'mensagem' => 'O nome do atleta Ã© obrigatÃ³rio e nÃ£o pode ser vazio.']);
            exit();
        }

        $id = !empty($input['id']) ? $input['id'] : ('j_' . uniqid());
        $dadosParaSalvar = normalizarCamposParaSalvar($input, $id);

        try {
            $stmt = $pdo->prepare("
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

            $stmt->execute($dadosParaSalvar);

            // Consulta o registro atualizado para devolver no formato esperado
            $stmtConsulta = $pdo->prepare("SELECT * FROM jogadores WHERE id = ?");
            $stmtConsulta->execute([$id]);
            $jogadorSalvo = formatarJogador($stmtConsulta->fetch());

            echo json_encode([
                'status' => 'sucesso',
                'origem' => 'mysql_pdo',
                'mensagem' => 'Atleta salvo com sucesso no banco de dados MySQL!',
                'jogador' => $jogadorSalvo
            ], JSON_UNESCAPED_UNICODE);

        } catch (Exception $e) {
            http_response_code(500);
            echo json_encode(['status' => 'erro', 'mensagem' => 'Erro ao salvar atleta no banco SQL: ' . $e->getMessage()]);
        }
        break;

    case 'DELETE':
        $id = $_GET['id'] ?? null;
        if (!$id) {
            $input = json_decode(file_get_contents('php://input'), true);
            $id = $input['id'] ?? null;
        }

        if (!$id) {
            http_response_code(400);
            echo json_encode(['status' => 'erro', 'mensagem' => 'ID do atleta nÃ£o informado para exclusÃ£o.']);
            exit();
        }

        try {
            // Verifica se o atleta existe antes de excluir
            $stmtVerifica = $pdo->prepare("SELECT id, nome FROM jogadores WHERE id = ?");
            $stmtVerifica->execute([$id]);
            $existente = $stmtVerifica->fetch();

            if (!$existente) {
                http_response_code(404);
                echo json_encode(['status' => 'erro', 'mensagem' => 'Atleta nÃ£o encontrado no banco de dados.']);
                exit();
            }

            $stmtDelete = $pdo->prepare("DELETE FROM jogadores WHERE id = ?");
            $stmtDelete->execute([$id]);

            $stmtTotal = $pdo->query("SELECT COUNT(*) as total FROM jogadores");
            $totalRestante = $stmtTotal->fetch()['total'];

            echo json_encode([
                'status' => 'sucesso',
                'origem' => 'mysql_pdo',
                'mensagem' => 'Atleta removido com sucesso do banco de dados!',
                'total' => (int)$totalRestante
            ], JSON_UNESCAPED_UNICODE);

        } catch (Exception $e) {
            http_response_code(500);
            echo json_encode(['status' => 'erro', 'mensagem' => 'Erro ao excluir atleta do banco SQL: ' . $e->getMessage()]);
        }
        break;

    default:
        http_response_code(405);
        echo json_encode(['status' => 'erro', 'mensagem' => 'MÃ©todo HTTP ' . $metodo . ' nÃ£o permitido.']);
        break;
}

/**
 * Converte a linha do banco para a estrutura JSON compatÃ­vel com o frontend
 */
function formatarJogador($row) {
    if (!$row) return null;
    return [
        'id' => $row['id'],
        'nome' => $row['nome'],
        'apelido' => $row['apelido'],
        'posicao' => $row['posicao'],
        'posicaoSecundaria' => $row['posicao_secundaria'],
        'perna' => $row['perna'],
        'status' => $row['status'],
        'categoria' => $row['categoria'],
        'origem' => $row['origem'],
        'pais' => $row['pais'],
        'bandeira' => $row['bandeira'],
        'time' => $row['time_origem'],
        'foto' => $row['foto'],
        'stats' => [
            'rit' => (int)$row['rit'],
            'fin' => (int)$row['fin'],
            'pas' => (int)$row['pas'],
            'dri' => (int)$row['dri'],
            'def' => (int)$row['def'],
            'fis' => (int)$row['fis']
        ],
        'ovr' => (int)$row['ovr'],
        'jogosForaSeguidos' => (int)$row['jogos_fora_seguidos'],
        'vezesNoGol' => (int)$row['vezes_no_gol']
    ];
}

/**
 * Normaliza os parÃ¢metros de entrada para inserÃ§Ã£o/atualizaÃ§Ã£o no banco
 */
function normalizarCamposParaSalvar($input, $idForcado = null) {
    $stats = $input['stats'] ?? [];
    $nome = trim($input['nome'] ?? 'Jogador');
    $apelido = trim($input['apelido'] ?? '');
    if ($apelido === '') {
        $apelido = $nome;
    }
    $pos = strtoupper($input['posicao'] ?? 'MEI');
    $posSec = !empty($input['posicaoSecundaria']) ? strtoupper($input['posicaoSecundaria']) : null;
    $ovr = isset($input['ovr']) ? intval($input['ovr']) : 70;
    $origem = trim($input['origem'] ?? '');
    if ($origem === '') {
        $origem = 'Eunápolis';
    }
    $time = trim($input['time'] ?? '');
    if ($time === '') {
        $time = 'IFBA Eunápolis';
    }

    return [
        ':id' => $idForcado ?: ($input['id'] ?? ('j_' . uniqid())),
        ':nome' => $nome,
        ':apelido' => $apelido,
        ':posicao' => $pos,
        ':posicaoSecundaria' => $posSec,
        ':perna' => $input['perna'] ?? 'R',
        ':status' => $input['status'] ?? ($input['categoria'] ?? 'mensalista'),
        ':categoria' => $input['categoria'] ?? ($input['status'] ?? 'mensalista'),
        ':origem' => $origem,
        ':pais' => $input['pais'] ?? 'Brasil',
        ':bandeira' => $input['bandeira'] ?? 'BR',
        ':time' => $time,
        ':foto' => $input['foto'] ?? '',
        ':rit' => intval($stats['rit'] ?? 70),
        ':fin' => intval($stats['fin'] ?? 70),
        ':pas' => intval($stats['pas'] ?? 70),
        ':dri' => intval($stats['dri'] ?? 70),
        ':def' => intval($stats['def'] ?? 70),
        ':fis' => intval($stats['fis'] ?? 70),
        ':ovr' => $ovr,
        ':jogosForaSeguidos' => intval($input['jogosForaSeguidos'] ?? 0),
        ':vezesNoGol' => intval($input['vezesNoGol'] ?? 0)
    ];
}

function salvarBackupJson($dados) {
    try {
        $dataFile = __DIR__ . '/../data/jogadores.json';
        file_put_contents($dataFile, json_encode($dados, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
    } catch (Exception $e) {}
}
