import sqlite3

conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
conexao.execute("INSERT INTO usuarios VALUES ('ana', 'senha123')")


def login(usuario, senha):
    sql = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    return conexao.execute(sql, (usuario, senha)).fetchone()


if __name__ == "__main__":
    print(login("ana", "senha123"))
