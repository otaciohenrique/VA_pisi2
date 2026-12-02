from usuario.login import TelaLogin
from usuario.cadastro import TelaCadastro
from sistema.menu_usuario import MenuUsuario
from rich.console import Console
from rich.table import Table
from rich import box
from rich.panel import Panel
import os

class MenuIniciar:
    def __init__(self, cardapio, estoque, repositorio_usuarios):
        self.console = Console()
        self.cardapio = cardapio
        self.estoque = estoque
        self.repositorio = repositorio_usuarios
        self.tela_login = TelaLogin(self.repositorio)
        self.tela_cadastro = TelaCadastro(self.repositorio)
        self.menu_usuario = MenuUsuario(self.cardapio, self.estoque, self.repositorio)

    def exibir(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            self.console.print(Panel("[bold blue] CATÁLOGO DE COQUETÉIS [/]", border_style="blue", expand=False))
            
            tabela = Table(show_header=False, box=box.ROUNDED)
            tabela.add_column("Opção", justify="center", style="bold white", no_wrap=True)
            tabela.add_column("Ação", style="white")
            tabela.add_row("1.", "Login")
            tabela.add_row("2.", "Novo Usuário")
            tabela.add_row("3.", "Sair")
            self.console.print(tabela)
            
            opcao = input("\nEscolha uma opção (1-3): ").strip()
            
            if opcao == "1":
                usuario = self.tela_login.exibir()
                if usuario: self.menu_usuario.exibir(usuario)
            elif opcao == "2":
                self.tela_cadastro.exibir()
            elif opcao == "3":
                print("\nSaindo do sistema.")
                break