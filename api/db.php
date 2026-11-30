<?php
/**
 * api/db.php — Módulo Central de Conexão com Banco de Dados (PDO)
 * Projeto: Chico B.E.T (Balanceador de Equipes e Torneios)
 * IFBA Campus Eunápolis - ADS 4º Semestre
 */

class Database {
    private static $host = '127.0.0.1';
    private static $port = '3306';
    private static $dbName = 'chico_bet';
    private static $username = 'root';
    private static $password = '';
    private static $pdo = null;

    /**
     * Retorna a instância única de PDO (Singleton)
     */
    public static function getConnection() {
        if (self::$pdo === null) {
            $dsn = "mysql:host=" . self::$host . ";port=" . self::$port . ";dbname=" . self::$dbName . ";charset=utf8mb4";
            $options = [
                PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
                PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
                PDO::ATTR_EMULATE_PREPARES => false,
            ];

            try {
                self::$pdo = new PDO($dsn, self::$username, self::$password, $options);
            } catch (PDOException $e) {
                // Se o banco ainda não existe, tenta conectar sem dbname para permitir setup
                try {
                    $dsnBase = "mysql:host=" . self::$host . ";port=" . self::$port . ";charset=utf8mb4";
                    $pdoBase = new PDO($dsnBase, self::$username, self::$password, $options);
                    $pdoBase->exec("CREATE DATABASE IF NOT EXISTS `" . self::$dbName . "` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci");
                    self::$pdo = new PDO($dsn, self::$username, self::$password, $options);
                } catch (PDOException $ex) {
                    http_response_code(500);
                    echo json_encode([
                        'status' => 'erro',
                        'mensagem' => 'Falha na conexão com o banco de dados MySQL: ' . $ex->getMessage()
                    ], JSON_UNESCAPED_UNICODE);
                    exit();
                }
            }
        }

        return self::$pdo;
    }

    /**
     * Registra log de auditoria e segurança
     */
    public static function logSeguranca($acao, $email, $sucesso, $mensagem = '') {
        try {
            $pdo = self::getConnection();
            $ip = $_SERVER['REMOTE_ADDR'] ?? '127.0.0.1';
            $stmt = $pdo->prepare("INSERT INTO logs_seguranca (acao, email, ip, sucesso, mensagem) VALUES (?, ?, ?, ?, ?)");
            $stmt->execute([$acao, $email, $ip, $sucesso ? 1 : 0, $mensagem]);
        } catch (Exception $e) {
            // Log silencioso para não interromper fluxo principal
            error_log("Erro ao salvar log de segurança: " . $e->getMessage());
        }
    }
}
