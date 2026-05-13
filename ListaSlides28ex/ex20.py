class Livro:
    def __init__(self,titulo,autor,editora,paginas):
        self.titulo = titulo
        self.autor = autor
        self.editora = editora
        self.paginas = paginas

    def listar_pagina(self):
        print(f"Paginas: {self.paginas}")

    def alterar_editora(self,novaeditora):
        self.editora = novaeditora
        print(f"Nova editora: {self.editora}")

livrinho = Livro("Harrypoter","Bolsonaro","Globo",2340)
livrinho.listar_pagina()
livrinho.alterar_editora("José alfredo neto pinto gonçalves pereira neto mastodonte  da silva perigo soares.")
