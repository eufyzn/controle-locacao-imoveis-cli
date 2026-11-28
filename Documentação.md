
Tabelas do Banco de Dados

Inquilino -  (1:N - Um cliente pode alugar varios imoveis)
-id_inquilino PK (Numero Inteiro)
-nome_completo (Texto)
-cpf (Texto,Unico)
-telefone (Texto)
-email (Texto)

Imovel -  (1:N - Um imovel so pode ter um cliente com contrato ativo mas ja poder ter tido diversos contratos ativos)
-id_imovel PK (Numero Inteiro)
-rua (Texto)
-bairro (Texto)
-numero (Numero Inteiro)
-valor_aluguel_base (Real)
-status (Texto)

Contrato - (N:N - Liga os clientes aos imoveis, permitindo que varios clientes aluguem varios imoveis)
-id_inquilino PK FK (Numero Inteiro)
-id_imovel PK FK (Numero Inteiro)
-data_inicio (Texto)Trocar para data?
-data_fim  (Texto)Trocar para data?
-valor_acordado (Real)
-dia_vencimento (Numero Inteiro)


===== CODIGOS =====

1 Criaçao da primeira tabela

import sqlite3
conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS Inquilinos (
id_inquilino INTEGER PRIMARY KEY AUTOINCREMENT,
nome_completo TEXT NOT NULL,
cpf TEXT UNIQUE NOT NULL,
telefone TEXT,
email TEXT
)
""")
conexao.commit()
conexao.close()
print("Tabela criada!")

2 criaçao da segunda tabela

import sqlite3
conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS Imovel (
id_imovel INTEGER PRIMARY KEY AUTOINCREMENT,
rua TEXT NOT NULL,
bairro TEXT NOT NULL,
numero INTEGER NOT NULL,
Valor_aluguel_base REAL NOT NULL,
status TEXT NOT NULL
)
""")
conexao.commit()
conexao.close()
print("Tabela criada!")

3 criaçao da terceira 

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

-Povoando as Tabelas

import sqlite3

conexao = sqlite3.connect("banco.db")
conexao.execute("PRAGMA foreign_keys = ON")
cursor = conexao.cursor()

# 1. Povoando a tabela Inquilinos (5 registros)
inquilinos = [
    ("Ana Paula Silva", "111.222.333-44", "(86) 99911-1111", "ana.silva@email.com"),
    ("Bruno Costa Oliveira", "222.333.444-55", "(86) 99922-2222", "bruno.costa@email.com"),
    ("Carla Mendes Souza", "333.444.555-66", "(86) 99933-3333", "carla.mendes@email.com"),
    ("Diego Ferreira Lima", "444.555.666-77", "(86) 99944-4444", "diego.lima@email.com"),
    ("Eduarda Rocha Alves", "555.666.777-88", "(86) 99955-5555", "eduarda.rocha@email.com"),
]

cursor.executemany(
    """
    INSERT OR IGNORE INTO Inquilinos (nome_completo, cpf, telefone, email)
    VALUES (?, ?, ?, ?)
    """,
    inquilinos,
)

# 2. Povoando a tabela Imovel (5 registros)
imoveis = [
    ("Rua das Flores", "Centro", 120, 1200.00, "Alugado"),
    ("Av. Frei Serafim", "Centro", 450, 1800.00, "Alugado"),
    ("Rua Coelho de Resende", "Ilhotas", 88, 1500.00, "Disponível"),
    ("Rua São Pedro", "Fátima", 310, 2200.00, "Alugado"),
    ("Rua Arêa Leão", "Piçarra", 75, 1100.00, "Disponível"),
]

cursor.executemany(
    """
    INSERT OR IGNORE INTO Imovel (rua, bairro, numero, Valor_aluguel_base, status)
    VALUES (?, ?, ?, ?, ?)
    """,
    imoveis,
)

# 3. Povoando a tabela Contrato (8 associações N:N sem repetir o par id_inquilino + id_imovel)
contratos = [
    (1, 1, "2024-01-10", "2025-01-10", 1150.00, 10),
    (1, 2, "2025-02-01", "2026-02-01", 1800.00, 5),
    (2, 1, "2025-03-15", "2026-03-15", 1200.00, 15),
    (2, 3, "2024-05-01", "2025-05-01", 1450.00, 10),
    (3, 4, "2025-06-10", "2026-06-10", 2100.00, 10),
    (4, 2, "2024-02-20", "2025-02-20", 1750.00, 20),
    (4, 5, "2025-08-01", "2026-08-01", 1100.00, 5),
    (5, 4, "2024-01-05", "2025-01-05", 2200.00, 5),
]

cursor.executemany(
    """
    INSERT OR IGNORE INTO Contrato (id_inquilino, id_imovel, data_inicio, data_fim, valor_acordado, dia_vencimento)
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    contratos,
)

conexao.commit()
conexao.close()
print("Banco de dados povoado com sucesso!")



