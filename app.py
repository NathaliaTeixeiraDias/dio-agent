import sqlite3

# Banco de dados de LABORATORIO (somente para testes)
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()
cursor.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
cursor.execute("INSERT INTO usuarios VALUES ('admin', 'senha123')")
conn.commit()

# LOGIN VULNERAVEL: monta o SQL juntando (concatenando) o que a pessoa digitou
usuario = input("Usuario: ")
senha = input("Senha: ")

consulta = "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
print("SQL executado:", consulta)

cursor.execute(consulta)
resultado = cursor.fetchone()

if resultado:
    print("Login realizado com sucesso! Bem-vindo,", resultado[0])
else:
    print("Usuario ou senha invalidos.")
