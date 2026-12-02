from rich.console import Console
from rich.table import Table
from rich.panel import Panel 
from rich import box
from usuario.usuarios import TelaUsuario 
import os

class MenuUsuario:
    def __init__(self, cardapio, estoque, repositorio_usuarios):
        self.console = Console()
        self.cardapio = cardapio
        self.estoque = estoque
        self.repositorio = repositorio_usuarios

    def exibir(self, usuario_logado):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            boas_vindas = f"[bold blue] MENU - Olá, {usuario_logado.nome} ({usuario_logado.obter_cargo()}) [/]"
            self.console.print(Panel(boas_vindas, border_style="blue", expand=False))

            tabela = Table(show_header=False, box=box.ROUNDED)
            tabela.add_column("Opção", justify="center", style="bold white", no_wrap=True)
            tabela.add_column("Ação", style="white")
            tabela.add_row("1.", "Cardápio")
            tabela.add_row("2.", "Buscar Drink ou Ingrediente")
            tabela.add_row("3.", "Gerenciar Drinks")
            tabela.add_row("4.", "Gerenciar Estoque & Compras")
            tabela.add_row("5.", "Usuário (Histórico, Auditoria, Conta)") 
            tabela.add_row("6.", "Sair")
            self.console.print(tabela)
            
            opcao = input("\nEscolha uma opção (1-6): ").strip()
            
            if opcao == "1":
                self.cardapio.mostrar_cardapio(usuario_logado)
            elif opcao == "2":
                termo = self.console.input("\n[blue]Digite o termo para buscar:[/blue] ")
                self.cardapio.buscar_drink(termo)
                self.console.input("\n[yellow]Pressione ENTER...[/yellow]")
            elif opcao == "3":
                self.cardapio.gerenciar(usuario_logado)
            elif opcao == "4":
                self._menu_gerenciar_estoque(usuario_logado)
            elif opcao == "5":
                tela_user = TelaUsuario(self.repositorio, self.estoque, self.cardapio)
                if tela_user.exibir(usuario_logado) == "DELETADO": break
            elif opcao == "6":
                break

    def _menu_gerenciar_estoque(self, usuario_logado):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            self.console.print(Panel("[bold blue] GERENCIAR ESTOQUE [/]", border_style="blue", expand=False))
            
            tabela = Table(show_header=False, box=box.ROUNDED)
            tabela.add_column("Opção", justify="center", style="bold white", no_wrap=True)
            tabela.add_column("Ação", style="white")
            tabela.add_row("1.", "Painel de Estoque")
            tabela.add_row("2.", "Gerar Lista de Compras")
            tabela.add_row("3.", "Voltar")
            self.console.print(tabela) 

            opcao = self.console.input("\nEscolha uma opção (1-3): ").strip()
            if opcao == "1": 
                self.estoque.gerenciar(usuario_logado)
            elif opcao == "2": 
                self.estoque.gerar_lista_compras(self.cardapio.drinks)
            elif opcao == "3": 
                break