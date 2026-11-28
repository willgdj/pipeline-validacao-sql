-- 1. Resumo geral por tipo de movimentacao
SELECT
    tipo,
    COUNT(*) AS qtd_movimentos,
    ROUND(SUM(valor), 2) AS total_valor
FROM registros_validos
GROUP BY tipo;

-- 2. Gastos por categoria (apenas saidas), do maior para o menor
SELECT
    categoria,
    COUNT(*) AS qtd_itens,
    ROUND(SUM(valor), 2) AS total_gasto
FROM registros_validos
WHERE tipo = 'saida'
GROUP BY categoria
ORDER BY total_gasto DESC;

-- 3. Motivos mais frequentes de rejeicao nos logs
SELECT
    motivo_rejeicao,
    COUNT(*) AS ocorrencias
FROM logs_rejeitados
GROUP BY motivo_rejeicao
ORDER BY ocorrencias DESC;