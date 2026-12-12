import sqlite3

conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
conexao.execute("INSERT INTO usuarios VALUES ('ana', 'senha123')")

usuario = "ana"
senha = "qualquer' OR '1' = '1"

sql_inseguro = "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
resultado_inseguro = conexao.execute(sql_inseguro).fetchone()

sql_seguro = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
resultado_seguro = conexao.execute(sql_seguro, (usuario, senha)).fetchone()

print("SQL montado por concatenacao:", sql_inseguro)
print("Resultado com concatenacao:", resultado_inseguro)
print("Resultado com parametros:", resultado_seguro)
print("Autenticacao burlada pela concatenacao:", resultado_inseguro is not None)
print("Autenticacao burlada pelos parametros:", resultado_seguro is not None)
