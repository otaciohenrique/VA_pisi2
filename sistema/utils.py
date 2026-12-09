import os
from rich.console import Console


class Utils:

    _console = Console()

    @staticmethod
    def limpar_texto(texto):
        texto = texto.lower().strip()
        acentos = "áàãâéêíóõôúç"
        sem_acentos = "aaaaeeiooouc"
        for i in range(len(acentos)):
            texto = texto.replace(acentos[i], sem_acentos[i])
        return texto

    @staticmethod
    def limpar_tela():
        os.system("cls" if os.name == "nt" else "clear")

    @staticmethod
    def pausar(mensagem="Pressione ENTER para continuar..."):
        Utils._console.input(f"\n[white]{mensagem}[/white]")

    @staticmethod
    def validar_senha(senha):
        return (
            len(senha) >= 8
            and any (c.isupper() for c in senha)
            and any (c.islower() for c in senha)
            and any (c.isdigit() for c in senha)
        )
