CREATE TABLE IF NOT EXISTS registros_validos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    data_movimento DATE NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    descricao TEXT,
    valor DECIMAL(10, 2) NOT NULL CHECK (valor > 0),
    tipo VARCHAR(10) NOT NULL CHECK (tipo IN ('entrada', 'saida')),
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS logs_rejeitados (
    id INT AUTO_INCREMENT PRIMARY KEY,
    dados_originais TEXT NOT NULL,
    motivo_rejeicao VARCHAR(255) NOT NULL,
    registrado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);