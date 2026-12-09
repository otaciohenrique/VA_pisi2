from rich import box
from rich.table import Table
from rich.panel import Panel
from rich.console import Console
from sistema.utils import Utils


class Usuario:

    def __init__(self, nome, senha, data_nasc):
        self.__nome = nome
        self.__senha = senha
        self.__data_nasc = data_nasc


    @property
    def nome(self): return self.__nome


    def verificar_senha(self, senha): return self.__senha == senha


    def atualizar_nome(self, novo):
        if novo.strip(): 
            self.__nome = novo.strip()
            return True
        return False


    def atualizar_senha(self, nova):
        nova = nova.strip()
        if Utils.validar_senha(nova):
            self.__senha = nova
            return True
        return False


    def tem_permissao_auditoria(self):
        return False


    def obter_cargo(self):
        return "Usuário"


class Bartender(Usuario):

    def __init__(self, nome, senha, data_nasc):
        super().__init__(nome, senha, data_nasc)
 
    def tem_permissao_auditoria(self):
        return False
        
    def obter_cargo(self):
        return "Bartender"


class Gerente(Usuario):

    def __init__(self, nome, senha, data_nasc):
        super().__init__(nome, senha, data_nasc)
        
    def tem_permissao_auditoria(self):
        return True
        
    def obter_cargo(self):
        return "Gerente"


class RepositorioUsuarios:

    def __init__(self):
        self.usuarios = [
            Gerente("admin", "123", "19/05/2000"),
            Bartender("barman", "123", "20/10/1995")
        ]

    def adicionar(self, usuario):
        self.usuarios.append(usuario)

    def buscar_por_nome(self, nome):
        nome_busca = nome.strip().lower()
        return next(
          (u for u in self.usuarios if u.nome.lower() == nome_busca), None
      )

    def remover(self, usuario):
        if usuario in self.usuarios:
            self.usuarios.remove(usuario)


class TelaUsuario:

    def __init__(self, repositorio, estoque, cardapio):
        self.console = Console()
        self.repositorio = repositorio
        self.estoque = estoque
        self.cardapio = cardapio

    def exibir(self, usuario_logado):
        while True:
            Utils.limpar_tela()
            self.console.print(Panel(f"[bold blue] ÁREA DO USUÁRIO - {usuario_logado.obter_cargo()} [/]", border_style="blue", expand=False))
            
            tabela = Table(show_header=False, box=box.ROUNDED)
            tabela.add_column("Opção", justify="center", style="bold white", no_wrap=True)
            tabela.add_column("Ação", style="white")
            tabela.add_row("1.", "Histórico de Vendas")
            tabela.add_row("2.", "Auditoria ")
            tabela.add_row("3.", "Configurações de Conta")
            tabela.add_row("4.", "Voltar")
            self.console.print(tabela)
            
            opcao = input("\nEscolha uma opção (1-4): ").strip()
            
            if opcao == "1":
                self.cardapio.exibir_historico_vendas()
                
            elif opcao == "2":
                if usuario_logado.tem_permissao_auditoria():
                    self.estoque.exibir_auditoria()
                else:
                    self.console.print("\n[bold red]⚠️ Visualização não permitida! Acesso restrito a Gerentes.[/bold red]")
                    Utils.pausar()
                    
            elif opcao == "3":
                if self._menu_configuracoes_conta(usuario_logado) == "DELETADO":
                    return "DELETADO"
                    
            elif opcao == "4": 
                break
            else:
                self.console.print("\n[bold red]⚠️ Opção inválida![/bold red]")
                Utils.pausar()

    def _menu_configuracoes_conta(self, usuario_logado):
        while True:
            Utils.limpar_tela()
            self.console.print(Panel("[bold blue] CONFIGURAÇÕES DE CONTA [/]", border_style="blue", expand=False))
            
            tabela = Table(show_header=False, box=box.ROUNDED)
            tabela.add_column("Opção", justify="center", style="bold white", no_wrap=True)
            tabela.add_column("Ação", style="white")
            tabela.add_row("1.", "Editar Nome de Usuário")
            tabela.add_row("2.", "Editar Senha")
            tabela.add_row("3.", "Excluir Conta")
            tabela.add_row("4.", "Voltar")
            self.console.print(tabela)
            
            opcao = input("\nEscolha uma opção (1-4): ").strip()
            
            if opcao == "1":
                novo_nome = self.console.input(f"Nome atual: [bold]{usuario_logado.nome}[/bold]\nDigite o novo nome: ").strip()
                usuario_existente = self.repositorio.buscar_por_nome(novo_nome)

                if not novo_nome:
                    self.console.print("\n[bold red]⚠️ Erro: O nome não pode ficar em branco.[/bold red]")

                elif (usuario_existente and usuario_existente != usuario_logado):
                    self.console.print("\n[bold red]⚠️ Erro: Este nome de usuário já está em uso.[/bold red]")

                elif usuario_logado.atualizar_nome(novo_nome):
                    self.console.print(f"\n[bold green]✅ Nome atualizado para '{novo_nome}'![/bold green]")
                Utils.pausar()
                
            elif opcao == "2":
                if usuario_logado.verificar_senha(self.console.input("Senha atual: ", password=True).strip()):

                    nova_senha = self.console.input("Nova senha (mín 8, maiúscula, minúscula, número): ").strip()
                    if usuario_logado.atualizar_senha(nova_senha):
                        self.console.print("\n[bold green]✅ Senha atualizada![/bold green]")
                    else: 
                        self.console.print("\n[bold red]⚠️ Erro: A senha não atingiu os requisitos mínimos de segurança.[/bold red]")  
                
                else:
                    self.console.print("\n[bold red]⚠️ Senha incorreta![/bold red]")    
                Utils.pausar()
                
            elif opcao == "3":
                if usuario_logado.verificar_senha(self.console.input("Senha para confirmar: ").strip()):
                    if self.console.input("Excluir conta? (S/N): ").strip().upper() == "S":
                        self.repositorio.remover(usuario_logado)
                        self.console.print("\n[bold green]🗑️ Conta excluída![/bold green]")
                        return "DELETADO"
                Utils.pausar()
                
            elif opcao == "4": 
                break
            else:
                self.console.print("\n[bold red]⚠️ Opção inválida![/bold red]")
                Utils.pausar()