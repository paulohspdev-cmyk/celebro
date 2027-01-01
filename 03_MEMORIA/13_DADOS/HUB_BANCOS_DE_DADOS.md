---
tipo: hub
area: dados
dominio: "18_DADOS"
migrado_de: "14_INFRAESTRUTURA_TI/BANCOS_DE_DADOS"
status: rascunho
fonte:
  - "estrutura de navegação criada em 2026-12-28; sem conteúdo técnico próprio"
confianca: baixa
criado: 2026-12-28
atualizado: 2027-01-01
tags:
  - central_tecnica
  - hub
  - dados
  - infraestrutura_ti
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/18_DADOS/HUB_BANCOS_DE_DADOS.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Bancos de dados

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2026-12-28.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas.

**Caminho:** [[CENTRAL_TECNICA|Central técnica]] › Bancos de dados

## Escopo
Bancos relacionais e de séries temporais usados por supervisórios e aplicações.

## Subáreas (pastas filhas)
- [[HUB_POSTGRESQL|PostgreSQL]]
- [[HUB_SQLITE|SQLite]]
- [[HUB_INFLUXDB|InfluxDB]]
- [[HUB_TIMESCALEDB|TimescaleDB]] *(criado em 2026-12-28, integração global)*
- [[HUB_STREAMING_MENSAGERIA|Streaming e mensageria (Kafka, NATS, RabbitMQ)]] *(criado em 2026-12-28, integração global)*
- [[HUB_MYSQL_MARIADB|MySQL e MariaDB]] *(criado em 2027-01-01)*
- [[HUB_REDIS|Redis]] *(criado em 2027-01-01)*
- [[HUB_MONGODB|MongoDB]] *(criado em 2027-01-01)*

## Subtemas a desenvolver
- modelagem
- backup
- desempenho
- retenção

## Cobertura planejada (super lista de 2026-12-28)
Lista de assuntos a organizar neste domínio. Texto simples, sem links, para não inflar o grafo; vira hub só quando houver fonte ou uso real.
- Relacionais: PostgreSQL, MariaDB/MySQL, SQLite, MSSQL.
- Séries temporais e analítico: InfluxDB, TimescaleDB, QuestDB, ClickHouse, DuckDB.
- Outros: Redis, MongoDB, Neo4j; mensageria Kafka, RabbitMQ, NATS.
- Temas: ETL, históricos, Parquet, data lake, backup.

## Relações com outros temas
- [[HUB_SERIES_TEMPORAIS|Históricos e séries temporais]]
- [[HUB_SQL|SQL]]
- Relações entre domínios: ver *Mapa de relações entre domínios* (Central técnica).

## O que já existe no cofre
- Nada específico ainda.

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial (manuais, normas, notas de versão) a fornecer e ingerir. Ver *Fila de ingestão* e *Catálogo de fontes* nos mapas da Central técnica.

## Lacunas
- Sem fonte técnica no cofre; tema organizado para estudo e ingestão futura.

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
