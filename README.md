<<<<<<< HEAD
# Projeto Prático - Banco de Dados com Python e SQLite

Este projeto foi desenvolvido para demonstrar o uso do módulo `sqlite3` do Python, seguindo as 12 etapas propostas no exercício.  
O código realiza operações de criação, inserção, consulta, atualização e exclusão de dados em um banco SQLite.

---

## 🧠 Parte 1 - Explicação do Código (Etapas Práticas)

### Etapa 1 - Criar ambiente virtual
Foi criado o ambiente virtual com:
```bash
python -m venv venv
```
E ativado com:
```bash
venv\Scripts\activate
```

### Etapa 2 - Gerar arquivo requirements.txt
Foi gerado o arquivo `requirements.txt` para listar dependências:
```bash
pip freeze > requirements.txt
```

### Etapa 3 - Criar tabela Livros
A tabela `Livros` foi criada com os campos:
- `id` (chave primária)
- `titulo` (texto único)
- `autor`
- `ano`
- `genero`
- `disponivel` (0 ou 1)

### Etapa 4 - Inserir 5 livros fictícios
Foram inseridos cinco registros de livros fictícios:
| Título | Autor | Ano | Gênero | Disponível |
|--------|--------|-----|---------|-------------|
| A Hora da Estrela | Clarice Lispector | 1977 | Romance | 1 |
| 1984 | George Orwell | 1949 | Distopia | 1 |
| Dom Casmurro | Machado de Assis | 1899 | Romance | 0 |
| O Pequeno Príncipe | Antoine de Saint-Exupéry | 1943 | Infantil | 1 |
| Neuromancer | William Gibson | 1984 | Ficção Científica | 1 |

### Etapa 5 - Consultar livros disponíveis
O comando SQL usado:
```sql
SELECT * FROM Livros WHERE disponivel = 1;
```
Mostra apenas os livros que estão disponíveis.

### Etapa 6 - Atualizar disponibilidade
Exemplo:
```sql
UPDATE Livros SET disponivel = 0 WHERE id = 1;
```
Atualiza a disponibilidade de um livro específico.

### Etapa 7 - Ordenar livros por ano (decrescente)
```sql
SELECT * FROM Livros ORDER BY ano DESC;
```
Lista os livros do mais novo para o mais antigo.

### Etapa 8 - Deletar livros antigos (antes de 1940)
```sql
DELETE FROM Livros WHERE ano < 1940;
```
Remove livros com ano anterior a 1940.

### Etapa 9 - Criar tabela Usuario
```sql
CREATE TABLE Usuario (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nome TEXT
);
```

### Etapa 10 - Adicionar coluna idade
```sql
ALTER TABLE Usuario ADD COLUMN idade INTEGER;
```

### Etapa 11 - Inserir 5 usuários
Foram inseridos os seguintes registros:
| Nome | Idade |
|------|-------|
| João Silva | 28 |
| Maria Oliveira | 34 |
| Pedro Santos | 22 |
| Ana Costa | 41 |
| Lucas Pereira | 30 |

### Etapa 12 - Apagar tabela Usuario
```sql
DROP TABLE Usuario;
```
Remove a tabela após a inserção, concluindo o ciclo de manipulação.

---

## ⚙️ Como Executar o Projeto

1. Clone o repositório:
   ```bash
   git clone <URL_DO_SEU_REPOSITORIO>
   cd pratica
   ```

2. Ative o ambiente virtual:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Execute o programa:
   ```bash
   python pratica.py
   ```

O terminal exibirá cada etapa concluída com sucesso, como:
```
Tabela 'Livros' criada.
Livros disponíveis:
(2, '1984', 'George Orwell', 1949, 'Distopia', 1)
...
Tabela 'Usuario' apagada com sucesso.
```

---

## 🧩 Estrutura do Projeto

```
📁 pratica/
 ┣ 📜 pratica.py
 ┣ 📜 requirements.txt
 ┣ 📁 venv/
 ┗ 📄 README.md
```

---

## 📘 Parte 2 - Questões Teóricas

### 1. Por que os bancos de dados são essenciais para aplicações modernas?
Os bancos de dados permitem armazenar, organizar e consultar grandes volumes de informações de forma estruturada e eficiente, garantindo integridade e rapidez no acesso aos dados.  
📚 **Fonte:** [W3Schools - Database Introduction](https://www.w3schools.com/sql/sql_intro.asp)

---

### 2. Quais são as duas principais categorias de bancos de dados?
- **Bancos Relacionais (SQL)**: utilizam tabelas e chaves para relacionar dados (ex: MySQL, PostgreSQL, SQLite).  
- **Bancos Não Relacionais (NoSQL)**: usam formatos flexíveis como documentos ou grafos (ex: MongoDB, Firebase).  
📚 **Fonte:** [IBM - SQL vs NoSQL](https://www.ibm.com/br-pt/topics/sql-vs-nosql)

---

### 3. Qual a diferença entre o SQLite e outros bancos como MySQL ou PostgreSQL?
O **SQLite** é um banco de dados leve, embutido, que salva os dados em um único arquivo local.  
Já **MySQL** e **PostgreSQL** são bancos de servidor, usados em sistemas maiores e multiusuário.  
📚 **Fonte:** [SQLite Docs](https://www.sqlite.org/index.html)

---

### 4. O que é uma chave primária?
É um campo único que identifica cada registro em uma tabela, garantindo que não haja duplicações.  
📚 **Fonte:** [W3Schools - SQL Primary Key](https://www.w3schools.com/sql/sql_primarykey.asp)

---

### 5. O que é o comando `SELECT`?
`SELECT` é o comando usado para consultar dados em tabelas de um banco de dados.  
Exemplo:
```sql
SELECT * FROM Livros WHERE disponivel = 1;
```
📚 **Fonte:** [W3Schools - SQL SELECT Statement](https://www.w3schools.com/sql/sql_select.asp)

---

### 6. O que significa `AUTOINCREMENT`?
É uma propriedade que faz o banco gerar automaticamente um número sequencial para cada novo registro, sem precisar informar manualmente.  
📚 **Fonte:** [SQLite AUTOINCREMENT](https://www.sqlite.org/autoinc.html)

---

## 🏁 Conclusão

Este projeto mostrou como criar, manipular e apagar tabelas utilizando Python e SQLite, reforçando o entendimento de comandos SQL e integração entre linguagem de programação e banco de dados.

---

## 👨‍💻 Desenvolvido por
**LC (Lincon)**  
Projeto prático de Banco de Dados com Python - 2025.
=======
# atividadepratica
Exercício Prático: Comandos Básicos de SQL com SQLite e Python
>>>>>>> 4b5a51d1bd627b3f62982839186088a2adfe8b4f
