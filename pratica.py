# pratica.py
import sqlite3

DB = "livraria.db"

livros = [
    ('A Hora da Estrela', 'Clarice Lispector', 1977, 'Romance', 1),
    ('1984', 'George Orwell', 1949, 'Distopia', 1),
    ('Dom Casmurro', 'Machado de Assis', 1899, 'Romance', 0),
    ('O Pequeno Príncipe', 'Antoine de Saint-Exupéry', 1943, 'Infantil', 1),
    ('Neuromancer', 'William Gibson', 1984, 'Ficção Científica', 1)
]

def criar_tabela():
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL UNIQUE,
            autor TEXT,
            ano INTEGER,
            genero TEXT,
            disponivel INTEGER
        );
        """)
        conn.commit()
    print("Tabela 'Livros' criada (ou já existia).")

def inserir_livros():
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        # INSERT OR IGNORE evita IntegrityError se o título já existir
        cur.executemany("""
            INSERT OR IGNORE INTO Livros (titulo, autor, ano, genero, disponivel)
            VALUES (?, ?, ?, ?, ?);
        """, livros)
        conn.commit()
        print(f"{cur.rowcount} tentativa(s) de inserção (ignoradas se já existiam).")

def consultar_disponiveis():
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM Livros WHERE disponivel = 1;")
        rows = cur.fetchall()
    print("\nLivros disponíveis:")
    for r in rows:
        print(r)
    return rows

def atualizar_disponibilidade(livro_id, novo_valor):
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.execute("UPDATE Livros SET disponivel = ? WHERE id = ?;", (novo_valor, livro_id))
        conn.commit()
    print(f"\nLivro id={livro_id} atualizado para disponivel={novo_valor}.")

def ordenar_por_ano_desc():
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM Livros ORDER BY ano DESC;")
        rows = cur.fetchall()
    print("\nLivros ordenados por ano (desc):")
    for r in rows:
        print(r)
    return rows

def deletar_antes_de(ano_limite=1940):
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM Livros WHERE ano < ?;", (ano_limite,))
        conn.commit()
        deleted = cur.rowcount
    print(f"\n{deleted} registro(s) deletado(s) com ano < {ano_limite}.")

def main():
    criar_tabela()        # etapa 3
    inserir_livros()      # etapa 4 (idempotente)
    consultar_disponiveis()  # etapa 5
    # exemplo: marcar id 1 como indisponível (etapa 6)
    atualizar_disponibilidade(livro_id=1, novo_valor=0)
    ordenar_por_ano_desc()   # etapa 7
    deletar_antes_de(1940)   # etapa 8

if __name__ == "__main__":
    main()


    # ====== ETAPAS 9 a 12 ======

def criar_tabela_usuario():
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Usuario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT
        );
        """)
        conn.commit()
    print("\nTabela 'Usuario' criada com sucesso.")

def alterar_tabela_usuario_add_idade():
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        try:
            cur.execute("ALTER TABLE Usuario ADD COLUMN idade INTEGER;")
            conn.commit()
            print("Coluna 'idade' adicionada com sucesso.")
        except sqlite3.OperationalError:
            print("A coluna 'idade' já existe, pulando essa etapa.")

def inserir_usuarios():
    usuarios = [
        ('João Silva', 28),
        ('Maria Oliveira', 34),
        ('Pedro Santos', 22),
        ('Ana Costa', 41),
        ('Lucas Pereira', 30)
    ]
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.executemany("INSERT INTO Usuario (nome, idade) VALUES (?, ?);", usuarios)
        conn.commit()
    print("5 usuários inseridos com sucesso.")

def apagar_tabela_usuario():
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.execute("DROP TABLE IF EXISTS Usuario;")
        conn.commit()
    print("Tabela 'Usuario' apagada com sucesso.")

# ====== Execução das etapas 9 a 12 ======
def executar_usuario():
    criar_tabela_usuario()              # Etapa 9
    alterar_tabela_usuario_add_idade()  # Etapa 10
    inserir_usuarios()                  # Etapa 11
    apagar_tabela_usuario()             # Etapa 12

executar_usuario()

