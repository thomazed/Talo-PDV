import customtkinter as ctk


class TopBar(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, height=44, corner_radius=0, **kwargs)
        self._montar_layout()

    def _montar_layout(self):
        ctk.CTkLabel(self, text="TALO PDV", font=("Roboto", 15, "bold")).pack(
            side="left", padx=16, pady=8
        )

        self.lbl_status = ctk.CTkLabel(
            self,
            text="🔴 Offline (Modo Local)",
            text_color="#ff6b6b",
            font=("Roboto", 12, "bold"),
        )
        self.lbl_status.pack(side="right", padx=16)
