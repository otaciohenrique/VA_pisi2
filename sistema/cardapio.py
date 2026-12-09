from rich import box
from rich.table import Table
from rich.panel import Panel
from rich.console import Console
from datetime import datetime
from sistema.utils import Utils

class Drink:

    def __init__(self, nome, ingredientes):
        self.nome = nome
        self.ingredientes = ingredientes 


class GerenciadorCardapio:

    def __init__(self, gerenciador_estoque):
        self.console = Console()
        self.estoque = gerenciador_estoque
        self.historico_vendas = [] 
        self.drinks = [
            Drink("Mojito", ["Rum", "Hortelã", "Açúcar", "Suco de Limão", "Água com gás"]),
            Drink("Caipirinha", ["Cachaça", "Limão", "Açúcar", "Gelo"]),
            Drink("Gin Tônica", ["Gin", "Água Tônica", "Limão", "Gelo"]),
            Drink("Negroni", ["Gin", "Campari", "Vermute Tinto", "Gelo"]),
            Drink("Margarita", ["Tequila", "Licor de Laranja", "Suco de Limão", "Sal", "Gelo"]),
            Drink("Moscow Mule", ["Vodka", "Cerveja ou Refrigerante de Gengibre", "Suco de Limão", "Xarope de Açúcar", "Gelo"]),
            Drink("Aperol Spritz", ["Aperol", "Espumante Prosecco", "Água com gás", "Fatia de Laranja", "Gelo"]),
            Drink("Piña Colada", ["Rum Branco", "Leite de Coco", "Suco de Abacaxi", "Gelo"]),
            Drink("Dry Martini", ["Gin", "Vermute Seco", "Azeitona", "Gelo"])
        ]

    def exibir_lista(self, lista_drinks, titulo="Todos os Drinks"):
        Utils.limpar_tela()
        self.console.print(Panel("[bold blue] TODOS OS DRINKS [/]", border_style="blue", expand=False))

        if not lista_drinks:
            print("Nenhum drink encontrado.")
        else:
            for i, drink in enumerate(sorted(lista_drinks, key=lambda d: d.nome), 1):
                print(f"{i}. {drink.nome}\n   Ingredientes: {', '.join(drink.ingredientes)}")
        print("-" * 30)

    def buscar_drink(self, termo):
        termo_limpo = Utils.limpar_texto(termo)
        resultados = [d for d in self.drinks if termo_limpo in Utils.limpar_texto(d.nome) or any(termo_limpo in Utils.limpar_texto(i) for i in d.ingredientes)]
        self.exibir_lista(resultados, f"Resultados para '{termo}'")

    def mostrar_cardapio(self, usuario_logado):
        while True:
            Utils.limpar_tela()
            estoque_disponivel = self.estoque.obter_nomes_disponiveis()
            self.console.print(Panel("[bold blue] CARDÁPIO [/]", border_style="blue", expand=False))
            
            drinks_disponiveis = []
            
            for drink in self.drinks:
                if all(Utils.limpar_texto(ing) in estoque_disponivel for ing in drink.ingredientes):
                    drinks_disponiveis.append(drink)
            
            if not drinks_disponiveis:
                self.console.print("\n[bold red]Sem ingredientes suficientes no momento para preparar bebidas.[/bold red]")
            else:
                for i, drink in enumerate(sorted(drinks_disponiveis, key=lambda d: d.nome), 1):
                    self.console.print(f"{i}. [bold cyan]{drink.nome}[/bold cyan]: [white]{', '.join(drink.ingredientes)}[/white]")
                    
            self.console.print("\n1. Registrar Saída (Vender Drink)")
            self.console.print("2. Ver Ranking de Vendas")
            self.console.print("3. Voltar ao Menu Principal")
            
            opcao = self.console.input("\nEscolha uma opção (1-3): ").strip()
            
            if opcao == "1":
                if not drinks_disponiveis:
                    self.console.print("\n[bold red]Não há drinks disponíveis para venda.[/bold red]")
                    Utils.pausar()
                    continue
                    
                nome = self.console.input("\nDigite o nome EXATO do drink para vender (ou 'cancelar'): ").strip()
                if nome.lower() == 'cancelar':
                    continue
                    
                drink_escolhido = next((d for d in drinks_disponiveis if Utils.limpar_texto(d.nome) == Utils.limpar_texto(nome)), None)
                
                if drink_escolhido:
                    self._efetuar_venda(drink_escolhido, usuario_logado)
                else:
                    self.console.print("\n[bold red]⚠️ Drink não encontrado ou indisponível no cardápio atual.[/bold red]")
                    Utils.pausar()
                    
            elif opcao == "2":
                self.exibir_ranking_vendas()
                
            elif opcao == "3":
                break
            else:
                self.console.print("\n[bold red]⚠️ Opção inválida.[/bold red]")
                Utils.pausar()

    def _efetuar_venda(self, drink, usuario_logado):
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.historico_vendas.append((data_hora, drink.nome, usuario_logado.nome))
        self.console.print(f"\n[bold green]✅ Venda de '{drink.nome}' registrada com sucesso![/bold green]")
        
        while True:
            acabou = self.console.input("\nAlgum ingrediente esgotou com esse pedido? (S/N): ").strip().upper()
            if acabou == 'S':
                self.console.print(f"\nIngredientes do drink: {', '.join(drink.ingredientes)}")
                while True:
                    qual = self.console.input("Digite o nome EXATO do ingrediente que esgotou(ou 'cancelar'): ").strip()

                    if qual.lower() == "cancelar":
                        break
                
                    for item in self.estoque.ingredientes:
                        if Utils.limpar_texto(item.nome) == Utils.limpar_texto(qual):
                            item.disponivel = False
                            self.estoque.registrar_auditoria(usuario_logado.nome, "Esgotou pós-venda", item.nome)
                            self.console.print(f"[bold red]❌ {item.nome} marcado como INDISPONÍVEL.[/bold red]")
                            break

                    else:
                        self.console.print("[bold red]⚠️ Ingrediente não encontrado no estoque! Tente novamente.[/bold red]")
                        continue
                    break
                
            elif acabou == 'N':
                break
            else:  
                self.console.print("[bold red]⚠️ Opção inválida! Digite S ou N.[/bold red]")

        Utils.pausar()

    def exibir_ranking_vendas(self):
        Utils.limpar_tela()
        self.console.print(Panel("[bold blue] RANKING: DRINKS MAIS VENDIDOS [/]", border_style="blue", expand=False))
        
        if not self.historico_vendas:
            self.console.print("Nenhuma venda registrada ainda.")
        else:
            contagem = {}
            for venda in self.historico_vendas:
                drink_nome = venda[1]
                contagem[drink_nome] = contagem.get(drink_nome, 0) + 1
                
            ranking = sorted(contagem.items(), key=lambda x: x[1], reverse=True)
            
            tabela = Table(box=box.ROUNDED)
            tabela.add_column("Posição", style="cyan")
            tabela.add_column("Drink", style="white")
            tabela.add_column("Vendas", style="green")
            
            for idx, (drink, qtd) in enumerate(ranking, 1):
                tabela.add_row(f"{idx}º", drink, str(qtd))
                
            self.console.print(tabela)
            
        Utils.pausar("Pressione ENTER para voltar...")

    def exibir_historico_vendas(self):
        Utils.limpar_tela()
        self.console.print(Panel("[bold blue] HISTÓRICO DE VENDAS [/]", border_style="blue", expand=False))
        
        if not self.historico_vendas:
            self.console.print("Nenhuma venda registrada ainda.")
        else:
            tabela = Table(box=box.ROUNDED)
            tabela.add_column("Data/Hora", style="cyan")
            tabela.add_column("Drink", style="white")
            tabela.add_column("Bartender", style="green")
            
            for venda in self.historico_vendas:
                tabela.add_row(venda[0], venda[1], venda[2])
                
            self.console.print(tabela)
            
        Utils.pausar("Pressione ENTER para voltar...")

    def gerenciar(self, usuario_logado):
        while True:
            self.exibir_lista(self.drinks)
            print("1. Adicionar Drink\n2. Editar Drink\n3. Excluir Drink\n4. Voltar")
            opcao = self.console.input("\nEscolha uma opção (1-4): ").strip()
            
            if opcao == "1": self.adicionar_drink(usuario_logado)
            elif opcao == "2": self.editar_drink(usuario_logado)
            elif opcao == "3": self.deletar_drink(usuario_logado)
            elif opcao == "4": break

    def adicionar_drink(self, usuario_logado):
        nome = input("Nome do drink: ").strip()
        if not nome:
            self.console.print("[bold red]⚠️ Erro: O nome não pode ficar vazio.[/bold red]")
            Utils.pausar()
            return

        if any (Utils.limpar_texto(d.nome) == Utils.limpar_texto(nome) for d in self.drinks):
            self.console.print(f"[bold red]⚠️ Erro: O drink '{nome}' já está cadastrado![/bold red]")
            Utils.pausar()
            return


        ing_texto = input("Ingredientes (separados por vírgula): ").strip()
        ingredientes = [i.strip() for i in ing_texto.split(",") if i.strip()]
        if ingredientes:
            self.drinks.append(Drink(nome, [i.strip() for i in ing_texto.split(",")]))
            self.estoque.registrar_auditoria(usuario_logado.nome, "Adicionou Drink", nome)
            self.console.print(f"✅ Drink '{nome}' adicionado!")
        else:
            self.console.print("[bold red]⚠️ Erro: Informe ao menos um ingrediente.[/bold red]")
        Utils.pausar()

    def editar_drink(self, usuario_logado):
        self.exibir_lista(self.drinks, "Drinks Disponíveis")
        nome = input("\nNome EXATO do drink a editar: ").strip()
        drink = next((d for d in self.drinks if Utils.limpar_texto(d.nome) == Utils.limpar_texto(nome)), None)
        if drink:
            nome_antigo = drink.nome
            novo_nome = input(f"Novo nome (Atual: {drink.nome}): ").strip()
            if novo_nome: drink.nome = novo_nome
            novos_ingredientes = input("Novos ingredientes separados por vírgula: ").strip()
            if novos_ingredientes: drink.ingredientes = [i.strip() for i in novos_ingredientes.split(",")]
            
            self.estoque.registrar_auditoria(usuario_logado.nome, "Editou Drink", nome_antigo)
            print(f"✅ Drink '{drink.nome}' atualizado!")
        else:
            print("⚠️ Erro: Não encontrado.")
        Utils.pausar()

    def deletar_drink(self, usuario_logado):
        self.exibir_lista(self.drinks, "Drinks Disponíveis")
        nome = input("\nNome EXATO do drink a deletar: ").strip()
        drink = next((d for d in self.drinks if Utils.limpar_texto(d.nome) == Utils.limpar_texto(nome)), None)
        if drink:
            confirmar = (self.console.input(f"Tem certeza que deseja excluir o drink '{drink.nome}'? (S/N):").strip().upper())
            if confirmar == "S":
                self.drinks.remove(drink)
                self.estoque.registrar_auditoria(usuario_logado.nome, "Excluiu Drink", drink.nome)
                self.console.print(f"🗑 Drink '{drink.nome}' deletado!")

            else:
                self.console.print("\n[yellow]Exclusão cancelada.[/yellow]")          

        else:
            self.console.print("\n[bold red]⚠️ Erro: Não encontrado.[/bold red]")
        Utils.pausar()