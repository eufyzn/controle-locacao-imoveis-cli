import sqlite3

conexao = sqlite3.connect("banco.db")
conexao.execute("PRAGMA foreign_keys = ON")
cursor = conexao.cursor()

cursor.executescript("""
CREATE TABLE IF NOT EXISTS Contrato (
    id_inquilino INTEGER NOT NULL,
    id_imovel INTEGER NOT NULL,
    data_inicio TEXT NOT NULL,
    data_fim TEXT NOT NULL,
    valor_acordado REAL NOT NULL,
    dia_vencimento INTEGER NOT NULL,
    PRIMARY KEY (id_inquilino, id_imovel),
    FOREIGN KEY (id_inquilino) REFERENCES Inquilinos (id_inquilino) ON DELETE RESTRICT,
    FOREIGN KEY (id_imovel) REFERENCES Imovel (id_imovel) ON DELETE RESTRICT
);
""")

conexao.commit()
conexao.close()
print("Tabela Contrato criada com sucesso!")