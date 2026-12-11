from rich import box
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from datetime import datetime
from sistema.utils import Utils


class Ingrediente:

    def __init__(self, nome, disponivel):
        self.nome = nome
        self.disponivel = disponivel


class GerenciadorEstoque:

    def __init__(self):
        self.console = Console()
        self.historico_auditoria = [] 
        
        self.ingredientes = [
            Ingrediente("Vodka", True),
            Ingrediente("Rum", False),
            Ingrediente("Limão", True),
            Ingrediente("Hortelã", False),
            Ingrediente("Açúcar", True),
            Ingrediente("Gelo", True),
            Ingrediente("Cachaça", True),
            Ingrediente("Gin", True),
            Ingrediente("Vermute Tinto", True),
            Ingrediente("Campari", True),
            Ingrediente("Suco de Limão", True),
            Ingrediente("Água com gás", True),
            Ingrediente("Água Tônica", True),
            Ingrediente("Tequila", True),
            Ingrediente("Licor de Laranja", False),
            Ingrediente("Sal", True),
            Ingrediente("Cerveja ou Refrigerante de Gengibre", False),
            Ingrediente("Xarope de Açúcar", True),
            Ingrediente("Aperol", True),
            Ingrediente("Espumante Prosecco", True),
            Ingrediente("Fatia de Laranja", True),
            Ingrediente("Rum Branco", True),
            Ingrediente("Leite de Coco", False),
            Ingrediente("Suco de Abacaxi", True),
            Ingrediente("Vermute Seco", True),
            Ingrediente("Azeitona", True)
        ]

    def registrar_auditoria(self, usuario, acao, item):
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M")
        log = (data_hora, usuario, acao, item)
        self.historico_auditoria.append(log)

    def exibir_auditoria(self):
        Utils.limpar_tela()
        self.console.print(Panel("[bold blue] HISTÓRICO DE AUDITORIA DO SISTEMA [/]", border_style="blue", expand=False))
        if not self.historico_auditoria:
            self.console.print("Nenhuma alteração registrada ainda.")
        else:
            for log in self.historico_auditoria:
                self.console.print(f"[cyan]{log[0]}[/cyan] - Usuário [bold]{log[1]}[/bold] {log[2]}: [white]{log[3]}[/white]")
        Utils.pausar("Pressione ENTER para voltar...")

    def gerar_lista_compras(self, drinks):
        Utils.limpar_tela()
        self.console.print(Panel("[bold blue] LISTA DE COMPRAS [/]", border_style="blue", expand=False))
        
        nomes_indisponiveis = [Utils.limpar_texto(i.nome) for i in self.ingredientes if not i.disponivel]
        if not nomes_indisponiveis:
            self.console.print("[bold green]Estoque 100% completo! Nada para comprar.[/bold green]")
            Utils.pausar("Pressione ENTER para voltar...")
            return

        frequencia_falta = {ing: 0 for ing in nomes_indisponiveis}
        drinks_afetados = 0

        for drink in drinks:
            ingredientes_drink = [Utils.limpar_texto(i) for i in drink.ingredientes]
            faltam = [ing for ing in ingredientes_drink if ing in nomes_indisponiveis]
            
            if faltam:
                drinks_afetados += 1
                for ing_faltante in faltam:
                    frequencia_falta[ing_faltante] += 1

        self.console.print(f"Total de drinks indisponíveis no momento: [bold red]{drinks_afetados}[/bold red]\n")
        
        lista_ordenada = sorted(frequencia_falta.items(), key=lambda x: x[1], reverse=True)
        
        tabela = Table(box=box.ROUNDED, show_header=True)
        tabela.add_column("Ingrediente para Comprar", style="bold white")
        tabela.add_column("Drinks Travados", justify="center", style="red")

        for ing, qtd in lista_ordenada:
            if qtd > 0:
                tabela.add_row(ing.capitalize(), str(qtd))

        self.console.print(tabela)
        Utils.pausar("Pressione ENTER para voltar...")

    def obter_nomes_disponiveis(self):
        return [Utils.limpar_texto(i.nome) for i in self.ingredientes if i.disponivel]

    def mostrar_estoque(self):
        Utils.limpar_tela()
        disponiveis = sorted([i for i in self.ingredientes if i.disponivel], key=lambda x: x.nome)
        indisponiveis = sorted([i for i in self.ingredientes if not i.disponivel], key=lambda x: x.nome)

        tabela = Table(title="ESTOQUE DE INGREDIENTES", title_style="bold blue", box=box.ROUNDED, show_header=False)
        tabela.add_column("Itens")

        for item in disponiveis:
            tabela.add_row(f"[white]{item.nome}[/white] - [bold green]Disponível[/bold green]")
        if disponiveis and indisponiveis:
            tabela.add_section()
        for item in indisponiveis:
            tabela.add_row(f"[white]{item.nome}[/white] - [bold red]Indisponível[/bold red]")
            
        print()
        self.console.print(tabela)
        print()

    def gerenciar(self, usuario_logado):
        while True:
            self.mostrar_estoque()
            print("1. Adicionar\n2. Editar\n3. Excluir\n4. Voltar")
            opcao = self.console.input("\nEscolha uma opção (1-4): ").strip()
            
            if opcao == "1": self.adicionar_ingrediente(usuario_logado)
            elif opcao == "2": self.editar_ingrediente(usuario_logado)
            elif opcao == "3": self.deletar_ingrediente(usuario_logado)
            elif opcao == "4": break
            else: self.console.print("Opção Inválida! Digite um número de 1 a 4.")

    def adicionar_ingrediente(self, usuario_logado):
        nome = self.console.input("Digite o nome do novo ingrediente: ").strip()
        if not nome:
            self.console.print("[bold red]O nome não pode ficar vazio![/bold red]\n")
            Utils.pausar("Pressione ENTER para voltar...")
            return

        if any(Utils.limpar_texto(i.nome) == Utils.limpar_texto(nome) for i in self.ingredientes): 
            self.console.print(f"[bold red]⚠️ Erro: O ingrediente '{nome}' já está cadastrado no estoque![/bold red]")
            Utils.pausar("Pressione ENTER para voltar...")
            return
        
        resposta = self.console.input("O ingrediente está disponível? (S/N): ").strip().upper()
        status = resposta == "S"
        self.ingredientes.append(Ingrediente(nome.capitalize(), status))
        self.registrar_auditoria(usuario_logado.nome, "Adicionou Ingrediente", nome.capitalize())
        self.console.print(f"\n[bold green]✅ '{nome.capitalize()}' adicionado com sucesso![/bold green]\n")
        Utils.pausar("Pressione ENTER para voltar...")

    def editar_ingrediente(self, usuario_logado):
        nome = self.console.input("[yellow]Digite o nome do Ingrediente que deseja editar ou 'cancelar' para voltar:[/yellow] ").strip()
        if nome.lower() == 'cancelar': return
        
        for item in self.ingredientes:
            if Utils.limpar_texto(item.nome) == Utils.limpar_texto(nome):
                self.console.print(f"\n[bold green]Ingrediente '{item.nome}' encontrado![/bold green]")
                print("\nO que deseja editar?\n1. Nome\n2. Disponibilidade")
                escolha = self.console.input("\nEscolha uma opção (1-2): ").strip()
                if escolha == "1":
                    novo_nome = self.console.input(f"Digite o futuro nome (Atual: '{item.nome}'): ").strip()
                    if novo_nome: 
                        if any(Utils.limpar_texto(i.nome) == Utils.limpar_texto(novo_nome) and i != item for i in self.ingredientes):
                            self.console.print(f"\n[bold red]⚠️ Erro: Já existe um ingrediente chamado '{novo_nome}'![/bold red]")
                            Utils.pausar("Pressione ENTER para voltar...")
                            return
                        item.nome = novo_nome.capitalize()
                        self.registrar_auditoria(usuario_logado.nome, "Editou Ingrediente para", item.nome)
                elif escolha == "2":
                    novo_status = self.console.input(f"Disponível? (Atual: {'S' if item.disponivel else 'N'}) (S/N): ").strip().upper()
                    if novo_status in ["S", "N"]: 
                        item.disponivel = (novo_status == "S")
                        txt_status = "Disponível" if item.disponivel else "Indisponível"
                        self.registrar_auditoria(usuario_logado.nome, f"Alterou status para {txt_status}", item.nome)
                return
        self.console.print("[bold red]Ingrediente não encontrado![/bold red]\n")
        Utils.pausar("Pressione ENTER para voltar...")

    def deletar_ingrediente(self, usuario_logado):
        nome = self.console.input("[yellow]Digite o nome EXATO do Ingrediente que deseja excluir ou 'cancelar' para voltar:[/yellow] ").strip()
        if nome.lower() == 'cancelar': return
        
        for item in self.ingredientes:
            if Utils.limpar_texto(item.nome) == Utils.limpar_texto(nome):

                confirmar = self.console.input(f"Tem certeza que deseja excluir o ingrediente'{item.nome}'? (S/N): ").strip().upper()

                if confirmar == "S":
                    self.ingredientes.remove(item)
                    self.registrar_auditoria(usuario_logado.nome, "Excluiu Ingrediente", item.nome)
                    self.console.print(f"\n[bold green]🗑️ Ingrediente '{item.nome}' excluído com sucesso![/bold green]\n")
                else:
                    self.console.print("\n[yellow]Exclusão cancelada.[/yellow]")

                Utils.pausar("Pressione ENTER para voltar...")
                return
                
        self.console.print("[bold red]⚠️ Ingrediente não encontrado![/bold red]\n")
        Utils.pausar("Pressione ENTER para voltar...")