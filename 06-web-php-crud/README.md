# CRUD de usuários em PHP e MySQL

Disciplina: Programação para Web.

Quatro operações (criar, listar, atualizar e apagar) via PDO, com consultas preparadas e hash de senhas (`password_hash`). O esquema está em `create_database_and_table.sql`. Pensado para execução local (XAMPP).

**Limitações:** não há autenticação nem controle de acesso, e as mensagens de erro do banco são devolvidas ao cliente. Não deve ser exposto na internet.

---

**English:** minimal user CRUD in PHP/MySQL using prepared statements and password hashing. No authentication; local use only.
