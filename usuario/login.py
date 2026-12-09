from rich.console import Console
from rich.panel import Panel
from sistema.utils import Utils

class TelaLogin:

    def __init__(self, repositorio_usuarios):
        self.console = Console()
        self.repositorio = repositorio_usuarios

    def exibir(self):
        Utils.limpar_tela()
        self.console.print(Panel("[bold blue] LOGIN [/]", border_style="blue", expand=False))
        
        nome = self.console.input("[bold blue] Usuário: [/]").strip()
        usuario = self.repositorio.buscar_por_nome(nome)
        
        if usuario:
            if usuario.verificar_senha(self.console.input("[bold blue] Senha: [/]").strip()):
                return usuario
            self.console.print("⚠️  Senha Incorreta ⚠️")
        else:
            self.console.print("⚠️ Nome de Usuário não encontrado ⚠️")
        
        Utils.pausar("Pressione ENTER para voltar...")
        return None