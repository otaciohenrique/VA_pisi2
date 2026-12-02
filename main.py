from sistema.estoque import GerenciadorEstoque
from sistema.cardapio import GerenciadorCardapio
from usuario.usuarios import RepositorioUsuarios
from usuario.menu_iniciar import MenuIniciar

class SistemaApp:
    def __init__(self):
        self.estoque = GerenciadorEstoque()
        self.cardapio = GerenciadorCardapio(self.estoque)
        self.repositorio_usuarios = RepositorioUsuarios()
        self.menu_iniciar = MenuIniciar(self.cardapio, self.estoque, self.repositorio_usuarios)

    def rodar(self):
        self.menu_iniciar.exibir()

if __name__ == "__main__":
    app = SistemaApp()
    app.rodar()