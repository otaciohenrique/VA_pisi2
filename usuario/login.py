from rich.console import Console
from rich.panel import Panel
import os

class TelaLogin:
    def __init__(self, repositorio_usuarios):
        self.console = Console()
        self.repositorio = repositorio_usuarios

    def exibir(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.console.print(Panel("[bold blue] LOGIN [/]", border_style="blue", expand=False))
        
        nome = self.console.input("[bold blue] Usuário: [/]").strip()
        usuario = self.repositorio.buscar_por_nome(nome)
        
        if usuario:
            if usuario.verificar_senha(self.console.input("[bold blue] Senha: [/]").strip()):
                return usuario
            self.console.print("⚠️  Senha Incorreta ⚠️")
        else:
            self.console.print("⚠️ Nome de Usuário não encontrado ⚠️")
        
        self.console.input("\n[gray]Pressione ENTER para voltar...[/gray]")
        return None