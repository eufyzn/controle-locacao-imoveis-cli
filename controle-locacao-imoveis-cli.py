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