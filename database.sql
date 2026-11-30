-- =====================================================================
-- Banco de Dados Oficial: Chico B.E.T (Balanceador de Equipes e Torneios)
-- Instituição: IFBA Campus Eunápolis - Curso ADS (4º Semestre)
-- Disciplina: Programação Web | Profª: Ana Cristina Linhares
-- =====================================================================

CREATE DATABASE IF NOT EXISTS `chico_bet` 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

USE `chico_bet`;

-- -----------------------------------------------------
-- 1. Tabela: usuarios (Autenticação, Autorização e Acesso)
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `usuarios` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `nome` VARCHAR(100) NOT NULL,
    `email` VARCHAR(120) NOT NULL UNIQUE,
    `senha` VARCHAR(255) NOT NULL,
    `nivel` ENUM('admin', 'organizador', 'espectador') NOT NULL DEFAULT 'admin',
    `status` ENUM('ativo', 'inativo') NOT NULL DEFAULT 'ativo',
    `codigo_recuperacao` VARCHAR(10) NULL,
    `codigo_expira_em` DATETIME NULL,
    `ultimo_acesso` DATETIME NULL,
    `criado_em` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `atualizado_em` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- -----------------------------------------------------
-- 2. Tabela: jogadores (Elenco, Atributos FUT e Estatísticas)
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `jogadores` (
    `id` VARCHAR(50) PRIMARY KEY,
    `nome` VARCHAR(100) NOT NULL,
    `apelido` VARCHAR(60) NOT NULL,
    `posicao` VARCHAR(10) NOT NULL DEFAULT 'MEI',
    `posicao_secundaria` VARCHAR(10) NULL,
    `perna` VARCHAR(5) NOT NULL DEFAULT 'R',
    `status` VARCHAR(20) NOT NULL DEFAULT 'mensalista',
    `categoria` VARCHAR(20) NOT NULL DEFAULT 'mensalista',
    `origem` VARCHAR(100) NOT NULL DEFAULT 'Eunápolis',
    `pais` VARCHAR(60) NOT NULL DEFAULT 'Brasil',
    `bandeira` VARCHAR(10) NOT NULL DEFAULT 'BR',
    `time_origem` VARCHAR(100) NOT NULL DEFAULT 'IFBA Eunápolis',
    `foto` VARCHAR(255) NULL,
    `rit` INT NOT NULL DEFAULT 70,
    `fin` INT NOT NULL DEFAULT 70,
    `pas` INT NOT NULL DEFAULT 70,
    `dri` INT NOT NULL DEFAULT 70,
    `def` INT NOT NULL DEFAULT 70,
    `fis` INT NOT NULL DEFAULT 70,
    `ovr` INT NOT NULL DEFAULT 70,
    `jogos_fora_seguidos` INT NOT NULL DEFAULT 0,
    `vezes_no_gol` INT NOT NULL DEFAULT 0,
    `criado_em` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `atualizado_em` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- -----------------------------------------------------
-- 3. Tabela: babas (Histórico dos Eventos/Sessões de Sorteio)
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `babas` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `data_baba` DATE NOT NULL,
    `num_times` INT NOT NULL DEFAULT 4,
    `tamanho_time` INT NOT NULL DEFAULT 6,
    `modo_goleiro` VARCHAR(30) NOT NULL DEFAULT 'com',
    `diferenca_ovr` DECIMAL(4,2) NOT NULL DEFAULT 0.00,
    `diferenca_titulares` DECIMAL(4,2) NOT NULL DEFAULT 0.00,
    `criado_por` INT NULL,
    `criado_em` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT `fk_babas_usuarios` 
        FOREIGN KEY (`criado_por`) 
        REFERENCES `usuarios` (`id`) 
        ON DELETE SET NULL 
        ON UPDATE CASCADE
) ENGINE=InnoDB;

-- -----------------------------------------------------
-- 4. Tabela: baba_times (Times formados em cada Baba)
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `baba_times` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `baba_id` INT NOT NULL,
    `nome_time` VARCHAR(60) NOT NULL,
    `media_ovr` DECIMAL(4,2) NOT NULL DEFAULT 0.00,
    `media_titulares` DECIMAL(4,2) NOT NULL DEFAULT 0.00,
    `cor_colete` VARCHAR(30) NULL,
    `jogadores_json` TEXT NULL,
    `reservas_json` TEXT NULL,
    CONSTRAINT `fk_babatimes_babas` 
        FOREIGN KEY (`baba_id`) 
        REFERENCES `babas` (`id`) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
) ENGINE=InnoDB;

-- -----------------------------------------------------
-- 5. Tabela: baba_partidas (Rodízio de Partidas da Sessão)
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `baba_partidas` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `baba_id` INT NOT NULL,
    `numero_partida` INT NOT NULL,
    `time_a` VARCHAR(60) NOT NULL,
    `time_b` VARCHAR(60) NOT NULL,
    `goleiro_a` VARCHAR(100) NULL,
    `goleiro_b` VARCHAR(100) NULL,
    `detalhes_json` TEXT NULL,
    `criado_em` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT `fk_partidas_babas` 
        FOREIGN KEY (`baba_id`) 
        REFERENCES `babas` (`id`) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
) ENGINE=InnoDB;

-- -----------------------------------------------------
-- 6. Tabela: logs_seguranca (Auditoria de Acesso e Tentativas)
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `logs_seguranca` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `acao` VARCHAR(50) NOT NULL,
    `email` VARCHAR(120) NULL,
    `ip` VARCHAR(45) NOT NULL,
    `sucesso` TINYINT(1) NOT NULL DEFAULT 1,
    `mensagem` VARCHAR(255) NULL,
    `criado_em` TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;
