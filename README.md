# Sistema de Gestão de Aluguéis de Imóveis

Aplicação de linha de comando (CLI) desenvolvida em **Python 3** com **SQLite** para o gerenciamento de inquilinos, casas disponíveis para locação e contratos de aluguel.

## Tecnologias Utilizadas

* **Python 3** (módulo nativo `sqlite3`)
* **SQLite** (banco de dados relacional em arquivo)

> O projeto utiliza apenas bibliotecas nativas do Python, não sendo necessário instalar dependências externas.

## Modelagem do Banco de Dados

O banco de dados (`banco.db`) possui 3 tabelas conectadas por chaves estrangeiras (`PRAGMA foreign_keys = ON`), estruturando um relacionamento **N:N** entre inquilinos e imóveis ao longo do histórico de locações:

* **Inquilinos:** Armazena os dados dos clientes (`id_inquilino`, `nome_completo`, `cpf` único, `telefone`, `email`).
* **Imovel:** Armazena o portfólio de casas (`id_imovel`, `rua`, `bairro`, `numero`, `valor_aluguel_base`, `status`).
* **Contrato (Tabela Associativa):** Conecta inquilinos e imóveis usando chave primária composta (`id_inquilino`, `id_imovel`), além dos dados do vínculo (`data_inicio`, `data_fim`, `valor_acordado`, `dia_vencimento`).

**Integridade Referencial:** Foi adotada a regra `ON DELETE RESTRICT` nas chaves estrangeiras da tabela `Contrato`, impedindo que um inquilino ou um imóvel seja excluído enquanto houver contratos vinculados a ele.

### Diagrama Entidade-Relacionamento (DER)

![Diagrama do Banco de Dados](Diagrama.jpeg)

## Funcionalidades

* Criação automática do banco de dados e das tabelas ao iniciar o sistema.
* **CRUD completo** (cadastrar, listar, pesquisar, alterar e excluir) para Inquilinos e Imóveis.
* **Gestão de Contratos (N:N):** Associar inquilino a um imóvel, desassociar e listar vínculos nos dois sentidos.
* **Consultas e Relatórios:** Consultas utilizando `JOIN` (incluindo `JOIN` duplo pela tabela associativa) e funções de agregação (`COUNT`, `SUM`, `AVG` com `GROUP BY`).
* Tratamento de erros de entrada e de integridade do banco (como associação repetida ou tentativa de exclusão com contrato ativo).

## Como Executar

1. Clone o repositório ou extraia a pasta do projeto:
   ```bash
   git clone https://github.com/seu-usuario/controle-locacao-imoveis-cli.git
   cd controle-locacao-imoveis-cli
   ```

2. Execute o programa principal no terminal:
   ```bash
   python main.py
   ```

## Estrutura do Projeto

```text
├── main.py          # Interface de menu no terminal (CLI)
├── banco.py         # Conexão, criação das tabelas e operações SQL
├── banco.db         # Arquivo do banco de dados SQLite populado
├── Diagrama.jpeg    # Diagrama das tabelas e relacionamentos
└── README.md        # Documentação do projeto
```

## Integrantes do Grupo

* Nome do Integrante 1
* Nome do Integrante 2
* Nome do Integrante 3
