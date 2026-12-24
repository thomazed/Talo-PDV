import customtkinter as ctk

from ui.tab_caixa import TabCaixa
from ui.tab_clientes import TabClientes
from ui.tab_pdv import TabPDV
from ui.topbar import TopBar


class PDVApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Talo PDV")
        self.geometry("980x620")

        self._criar_topbar()
        self._criar_abas()

    def _criar_topbar(self):
        self.topbar = TopBar(self)
        self.topbar.pack(fill="x", side="top")

    def _criar_abas(self):
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True, padx=12, pady=(4, 6))

        # 1. Cria os espaços no Tabview
        container_pdv = self.tabview.add("PDV")
        container_caixa = self.tabview.add("Caixa do Dia")
        container_clientes = self.tabview.add("Clientes / Fiado")

        # 2. Instancia cada aba dentro do seu respectivo container
        self.aba_pdv = TabPDV(container_pdv)
        self.aba_pdv.pack(fill="both", expand=True)

        self.aba_caixa = TabCaixa(container_caixa)
        self.aba_caixa.pack(fill="both", expand=True)

        self.aba_clientes = TabClientes(container_clientes)
        self.aba_clientes.pack(fill="both", expand=True)
