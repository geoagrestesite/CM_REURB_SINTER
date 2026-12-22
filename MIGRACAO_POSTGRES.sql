-- CM REURB / SINTER — migração aditiva para PostgreSQL
-- Faça backup antes de executar. O script não apaga nem sobrescreve registros.
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_codigo_ibge VARCHAR(7) DEFAULT '2929503';
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_cib VARCHAR(30);
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_status VARCHAR(30) DEFAULT 'NAO_AVALIADO';
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_id_unidade VARCHAR(100);
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_ambiente VARCHAR(20);
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_ultima_sincronizacao TIMESTAMP;
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_erro_ultimo_envio TEXT;
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_tipo_imovel VARCHAR(10);
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_tipo_arquitetonico VARCHAR(30);
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_destinacao VARCHAR(30);
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_tipo_logradouro VARCHAR(30);
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_tem_bairro BOOLEAN;
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_bice VARCHAR(30);
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_ano_construtivo INTEGER;
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_area_construida DOUBLE PRECISION;
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_matricula VARCHAR(50);
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_cns VARCHAR(20);
ALTER TABLE cadastros_reurb ADD COLUMN IF NOT EXISTS sinter_cnm VARCHAR(30);
ALTER TABLE cadastros_reurb ALTER COLUMN inscricao_imobiliaria TYPE VARCHAR(45);
CREATE INDEX IF NOT EXISTS ix_cadastros_reurb_sinter_cib ON cadastros_reurb(sinter_cib);
-- As três tabelas SINTER são criadas pelo SQLAlchemy db.create_all() no /setup.
