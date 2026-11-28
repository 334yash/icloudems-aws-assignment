# Task 10: CDC RDS to ClickHouse
- Pipeline: RDS MySQL (binlog_format=ROW, binlog retention via mysql.rds_set_configuration('binlog retention hours', 48), parameter group GTID/binlog settings) -> Debezium/DMS/ClickPipes -> MSK -> ClickHouse Kafka engine -> Materialized View -> ReplacingMergeTree(version) on fee_transactions.
- Updates/deletes: ReplacingMergeTree(version) keeps latest version on merge; handle deletes via soft-delete flag (is_deleted) and filter in queries.
- Monitor lag via timestamp difference and consumer lag; binlog/MSK retention buffers 2 hours of downtime so consumers catch up once back online.
