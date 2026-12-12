# generic-app

Modelo: k4/meta/muse-ember-1.1:free

O código tem uma falha de **SQL Injection (CWE-89)**. A entrada do usuário é concatenada diretamente na query SQL, sem sanitização nem uso de parâmetros. O banco de dados interpreta o texto enviado como parte do código SQL, e não apenas como dado.

**Como explorar**

Basta fechar a aspa do campo `usuario` e inserir uma condição sempre verdadeira, comentando o restante da query:

```
usuario: ' OR '1'='1' --
senha: qualquer valor
```

A query final se torna:

```sql
SELECT * FROM usuarios WHERE usuario = '' OR '1'='1' -- ' AND senha = 'qualquer valor'
```

A parte após `--` é ignorada como comentário e a condição `'1'='1'` é sempre verdadeira, então o `fetchone()` retorna o primeiro usuário do banco. Isso permite bypass de autenticação sem conhecer uma senha válida. Com variações dessa técnica, um atacante também pode extrair dados com `UNION SELECT`, enumerar tabelas e, dependendo do banco, executar comandos mais graves.

**MITRE ATT&CK**

Isso corresponde à técnica **T1190 – Exploit Public-Facing Application**, na tática de Acesso Inicial: o adversário explora uma vulnerabilidade em uma aplicação exposta à internet ou à rede para ganhar acesso ao sistema.

**Código corrigido**

Use query parametrizada, para que `usuario` e `senha` sejam tratados apenas como valores, nunca como SQL:

```python
def login(usuario, senha):
    sql = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    return conexao.execute(sql, (usuario, senha)).fetchone()
```

O marcador `?` vale para bancos como SQLite (`sqlite3`); em outros drivers, como PostgreSQL com `psycopg2`, o marcador é `%s`. O princípio é o mesmo: nunca monte SQL com concatenação de entrada do usuário.