from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from usuario.usuarios import Bartender, Gerente
import os

class TelaCadastro:
    def __init__(self, repositorio_usuarios):
        self.console = Console()
        self.repositorio = repositorio_usuarios

    def exibir(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.console.print(Panel("[bold blue] CADASTRO [/]", border_style="blue", expand=False))
        data_nasc = self._solicitar_data()
        
        if data_nasc:
            nome = self._solicitar_nome()
            if nome:
                senha = self._solicitar_senha()
                cargo = self._solicitar_cargo()
                
                if cargo == "1":
                    novo_usuario = Gerente(nome, senha, data_nasc)
                else:
                    novo_usuario = Bartender(nome, senha, data_nasc)
                    
                self.repositorio.adicionar(novo_usuario)
                print(f"\n✅ Cadastro de {novo_usuario.obter_cargo()} realizado com sucesso!")
                
        self.console.input("\n[gray]Pressione ENTER para voltar...[/gray]")

    def _solicitar_data(self):
        self.console.print(Panel("[white] Digite sua data de nascimento: [/]", border_style="white", expand=False))
        data_str = f"{self.console.input('Dia: ')}/{self.console.input('Mês: ')}/{self.console.input('Ano: ')}"
        try:
            dt = datetime.strptime(data_str, "%d/%m/%Y")
            hoje = datetime.now()
            idade = hoje.year - dt.year - ((hoje.month, hoje.day) < (dt.month, dt.day))
            if idade >= 18: return data_str
            self.console.print("❌ [bold red] Proibido para menores de 18 anos[/]")
        except ValueError:
            print(" Inválido! Formato correto: DD/MM/AAAA. ")
        return None

    def _solicitar_nome(self):
        nome = input("Escolha o nome de usuário: ").strip()
        if not nome or self.repositorio.buscar_por_nome(nome):
            print(" Erro: Nome em branco ou já em uso. ")
            return None
        return nome

    def _solicitar_senha(self):
        while True:
            senha = input("Senha (mín 8, maiúscula, minúscula, número): ").strip()
            if len(senha) >= 8 and any(c.isupper() for c in senha) and any(c.islower() for c in senha) and any(c.isdigit() for c in senha):
                return senha
            print("⚠️ Erro: A Senha não atingiu os requisitos mínimos de segurança.")

    def _solicitar_cargo(self):
        while True:
            self.console.print("\n[white]Selecione o nível de acesso:[/white]")
            self.console.print("1. Gerente (Acesso à Auditoria e Relatórios)")
            self.console.print("2. Bartender (Apenas Operação de Bar)")
            opcao = self.console.input("\nCargo (1-2): ").strip()
            if opcao in ["1", "2"]:
                return opcao
            self.console.print("[bold red]Opção inválida![/bold red]")