-- 1. Gasto total por titular no período e por mês
SELECT
    t.nome_titular,
    d.ano,
    d.mes,
    SUM(f.valor_brl) as gasto_total
FROM FATO_TRANSACAO f
JOIN DIM_TITULAR t ON f.id_titular = t.id_titular
JOIN DIM_DATA d ON f.id_data = d.id_data
GROUP BY t.nome_titular, d.ano, d.mes
ORDER BY t.nome_titular, d.ano, d.mes;

-- 2. Top 10 categorias em valor gasto
SELECT
    c.nome_categoria,
    SUM(f.valor_brl) as gasto_total
FROM FATO_TRANSACAO f
JOIN DIM_CATEGORIA c ON f.id_categoria = c.id_categoria
GROUP BY c.nome_categoria
ORDER BY gasto_total DESC
LIMIT 10;

-- 3. Evolução mensal do total gasto
SELECT
    d.ano,
    d.mes,
    SUM(f.valor_brl) as gasto_total
FROM FATO_TRANSACAO f
JOIN DIM_DATA d ON f.id_data = d.id_data
GROUP BY d.ano, d.mes
ORDER BY d.ano, d.mes;

-- 4. Quantidade de compras à vista vs parceladas
SELECT
    CASE
        WHEN f.total_parcelas = 1 THEN 'À Vista'
        ELSE 'Parcelado'
    END as tipo_compra,
    COUNT(f.id_transacao) as quantidade_compras
FROM FATO_TRANSACAO f
GROUP BY 
    CASE
        WHEN f.total_parcelas = 1 THEN 'À Vista'
        ELSE 'Parcelado'
    END;

-- 5. Dia da semana com maior volume de transações
SELECT
    d.dia_semana,
    COUNT(f.id_transacao) as quantidade_transacoes,
    SUM(f.valor_brl) as volume_gasto
FROM FATO_TRANSACAO f
JOIN DIM_DATA d ON f.id_data = d.id_data
GROUP BY d.dia_semana
ORDER BY quantidade_transacoes DESC
LIMIT 1;
