# Pipeline de Validação e Monitoramento de Transações (Python + SQL)

Projeto prático em **Python** e **SQL** para leitura de arquivos CSV, validação de regras de negócio, separação entre registros válidos e rejeitados e geração de resumo analítico.

## Objetivo

Demonstrar na prática a integração entre Python e SQL aplicada à qualidade de dados: persistir registros válidos em `registros_validos` e registrar inconsistências em `logs_rejeitados` para auditoria, sem interromper o processamento.

## Arquitetura do Projeto

- `data/movimentacoes.csv`: amostra de dados com registros válidos e linhas inválidas propositais.
- `sql/schema.sql`: definição das tabelas e restrições de integridade (`CHECK`, `NOT NULL`).
- `sql/consultas_analise.sql`: consultas SQL para análise por tipo, categoria e motivos de rejeição.
- `src/validator.py`: regras de validação de data (`AAAA-MM-DD`), categoria, tipo e valor numérico.
- `src/database.py`: conexão SQLite, criação de tabelas e inserção de registros válidos/rejeitados.
- `src/main.py`: fluxo principal do pipeline e exibição do resumo no terminal.
- `tests/test_validator.py`: testes unitários automatizados com `pytest`.

## Como Executar

1. Na raiz do projeto, execute o pipeline:
   ```bash
   python -m src.main