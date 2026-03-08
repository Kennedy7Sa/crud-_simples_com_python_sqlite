import sqlite3  

def conexao():
    banco = sqlite3.connect("bancoteste.db")
    cursor = banco.cursor()
    return banco,cursor




def salvarFrutaNoBanco(dicionario):    
    try:
        banco,cursor = conexao()
        cursor.execute("INSERT INTO frutas (nomeFruta,valor)VALUES(?,?)",(dicionario['nomeFruta'],dicionario['valor']))
        banco.commit()
        print(f"{dicionario["nomeFruta"]} salvo com sucesso!")
        banco.close()
    except sqlite3.Error as erro:
        print(erro) 

def listarFrutas():
    try:
        banco, cursor = conexao()
        frutas = cursor.execute('select * from frutas')
        frutas = cursor.fetchall() # fetchall trasnformar o objeto do select em uma lista de tuplas 
        for f in frutas:
            print(f" *******\n ID: {f[0]}\n Nome da fruta: {f[1]}\n preço:{f[2]}\n**********")        
        return  frutas      

    except sqlite3.Error as erro:
        print(erro)

    
def atualizarFruta():
    try:
        banco,cursor = conexao()        
        id = input('Digite o id a ser atualizado ')
        fruta =  cursor.execute('SELECT ID FROM frutas where id = ?',(id)).fetchone()

        if fruta is None:
            print("Fruta não localizada")
            banco.close()
            return

        nomeAtualizado = input("Qual o nome da fruta ? ")
        valorAtualizado = input("Qual o novo valor ")

        cursor.execute("UPDATE frutas set nomeFruta = ?,valor = ? where id = ?",(nomeAtualizado,valorAtualizado,id))
        print("Fruta atualizada com sucesso")
        banco.commit()
        banco.close()   

    except sqlite3.Error as erro:
        print(erro)
def excluirFrutas():
    try:
        banco,cursor = conexao()
        id = input("Digite o id da fruta a ser deletada ")

        fruta = cursor.execute("select id from frutas where id= ?",(id)).fetchone()

        if fruta is None:
            print('Fruta não localizada!')
            banco.close()
            return

        cursor.execute('DELETE FROM frutas where id=?',(id))
        banco.commit()
        banco.close()
        print("Fruta deletada com sucesso")
    except sqlite3.Error as erro:
        print(erro)







  
                  

    except sqlite3.Error as erro:
        print(erro)


# try:
#     banco,cursor = conexao()


#     cursor.execute('CREATE TABLE frutas ( id INTEGER PRIMARY KEY AUTOINCREMENT,nomeFruta text,valor numeric)')
# except sqlite3.Error as erro:
#     print(erro)

opcao = input(""" ESCOLA UM OPÇÃO 
                S - PARA SALVAR UM NOVO REGISTRO 
                L - PARA LISTAR OS REGISTROS DE FRUTAS
                A - PARA ATUALIZAR UM REGISTRO 
                R - PARA REMOVER UM REGISTRO 
                F - PARA FINALIZAR O PROGRAMA """).lower()
while opcao !="f":
    if opcao == 's':
        nomeFruta = input('Digite o nome da fruta a ser salva')
        valor = input('Digite o valor da fruta a ser salva')

        fruta = {'nomeFruta':nomeFruta,'valor':valor}
        salvarFrutaNoBanco(fruta)
    if opcao == 'l':
        listarFrutas()

    if opcao == 'a':
        listarFrutas()
        atualizarFruta()
    
    if opcao == 'r':
        listarFrutas()
        excluirFrutas()

    
    opcao = input(""" ESCOLA UM OPÇÃO 
                S - PARA SALVAR UM NOVO REGISTRO 
                L - PARA LISTAR OS REGISTROS DE FRUTAS
                A - PARA ATUALIZAR UM REGISTRO 
                R - PARA REMOVER UM REGISTRO 
                F - PARA FINALIZAR O PROGRAMA """).lower()
    


print('Finalizando o programa!!!')