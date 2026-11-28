-- consulta: resumo_tipo
SELECT
    tipo,
    COUNT(*) AS qtd_movimentos,
    ROUND(SUM(valor), 2) AS total_valor
FROM registros_validos
GROUP BY tipo;

-- consulta: gastos_categoria
SELECT
    categoria,
    COUNT(*) AS qtd_itens,
    ROUND(SUM(valor), 2) AS total_gasto
FROM registros_validos
WHERE tipo = 'saida'
GROUP BY categoria
ORDER BY total_gasto DESC;

-- consulta: motivos_rejeicao
SELECT
    motivo_rejeicao,
    COUNT(*) AS ocorrencias
FROM logs_rejeitados
GROUP BY motivo_rejeicao
ORDER BY ocorrencias DESC;