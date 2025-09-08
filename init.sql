\c emendas;

-- Primeira tabela
CREATE TABLE IF NOT EXISTS emendas (
    codigoEmenda         VARCHAR(50),
    ano                  SMALLINT,
    tipoEmenda           VARCHAR(255),
    autor                VARCHAR(255),
    nomeAutor            VARCHAR(255),
    numeroEmenda         VARCHAR(255),
    localidadeDoGasto    VARCHAR(255),
    funcao               VARCHAR(255),
    subfuncao            VARCHAR(255),
    valorEmpenhado       BIGINT,
    valorLiquidado       BIGINT,
    valorPago            BIGINT,
    valorRestoInscrito   BIGINT,
    valorRestoCancelado  BIGINT,
    valorRestoPago       BIGINT,
    CONSTRAINT emendas_pk PRIMARY KEY (codigoEmenda, ano)
);
-- Segunda tabela
CREATE TABLE IF NOT EXISTS documentos (
    id                        BIGSERIAL PRIMARY KEY,
    data                      DATE,
    fase                      VARCHAR(100),
    codigoDocumento           VARCHAR(100),
    codigoDocumentoResumido   VARCHAR(100),
    especieTipo               VARCHAR(100),
    tipoEmenda                VARCHAR(100)
);