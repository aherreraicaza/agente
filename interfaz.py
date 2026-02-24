import customtkinter as ctk
import tkinter as tk
import threading
from generar_respuesta import generar_respuesta

# Correcciones de DPI / nitidez en Windows
ctk.deactivate_automatic_dpi_awareness()
ctk.set_window_scaling(1.0)
ctk.set_widget_scaling(1.0)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class InterfazAgente:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Agente de Antuan")
        self.root.geometry("980x720")
        self.root.minsize(900, 600)

        # Fondo general tipo Copilot
        self.root.configure(bg="#020617")

        self.historial_chats: list[str] = []

        self._construir_layout()

    # ==========================
    # LAYOUT GENERAL
    # ==========================

    def _construir_layout(self):
        self.main_frame = ctk.CTkFrame(self.root, fg_color="#020617", corner_radius=0)
        self.main_frame.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self.main_frame,
            width=260,
            fg_color="#020617",
            corner_radius=0,
        )
        self.sidebar.pack(side="left", fill="y")

        # Línea separadora
        self.separator = ctk.CTkFrame(
            self.main_frame,
            width=1,
            fg_color="#111827",
            corner_radius=0,
        )
        self.separator.pack(side="left", fill="y")

        # Área principal
        self.content = ctk.CTkFrame(
            self.main_frame,
            fg_color="#020617",
            corner_radius=0,
        )
        self.content.pack(side="right", fill="both", expand=True)

        self._construir_sidebar()
        self._construir_chat()

    # ==========================
    # SIDEBAR
    # ==========================

    def _construir_sidebar(self):
        header = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        header.pack(fill="x", padx=16, pady=(16, 8))

        ctk.CTkLabel(
            header,
            text="Agente de Antuan",
            font=("Segoe UI Semibold", 18),
            text_color="white",
            anchor="w",
            justify="left",
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Asistente creativo y técnico",
            font=("Segoe UI", 12),
            text_color="#9ca3af",
            anchor="w",
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        ctk.CTkButton(
            self.sidebar,
            text="➕ Nueva conversación",
            fg_color="#1d4ed8",
            hover_color="#1e40af",
            font=("Segoe UI Semibold", 13),
            corner_radius=10,
            command=self._nueva_conversacion
        ).pack(fill="x", padx=16, pady=(12, 8))

        acciones_label = ctk.CTkLabel(
            self.sidebar,
            text="Acciones rápidas",
            font=("Segoe UI Semibold", 13),
            text_color="#9ca3af",
            anchor="w",
            justify="left",
        )
        acciones_label.pack(anchor="w", padx=16, pady=(16, 4))

        acciones_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        acciones_frame.pack(fill="x", padx=12)

        def boton_sidebar(texto, comando):
            return ctk.CTkButton(
                acciones_frame,
                text=texto,
                fg_color="#0b1120",
                hover_color="#111827",
                font=("Segoe UI", 12),
                corner_radius=10,
                command=comando
            )

        boton_sidebar(
            "🌐 Crear página web",
            lambda: self._enviar_texto_desde_sidebar("Haz una página web para mí.")
        ).pack(fill="x", pady=4)

        boton_sidebar(
            "💻 Generar código",
            lambda: self._enviar_texto_desde_sidebar("Genera un ejemplo de código útil en Python.")
        ).pack(fill="x", pady=4)

        boton_sidebar(
            "📝 Resumir texto",
            lambda: self._enviar_texto_desde_sidebar("Resúmeme este texto:")
        ).pack(fill="x", pady=4)

        historial_label = ctk.CTkLabel(
            self.sidebar,
            text="Historial",
            font=("Segoe UI Semibold", 13),
            text_color="#9ca3af",
            anchor="w",
            justify="left",
        )
        historial_label.pack(anchor="w", padx=16, pady=(20, 4))

        self.historial_listbox = tk.Listbox(
            self.sidebar,
            bg="#020617",
            fg="#e5e7eb",
            selectbackground="#1d4ed8",
            selectforeground="white",
            borderwidth=0,
            highlightthickness=0,
            font=("Segoe UI", 11),
            activestyle="none",
        )
        self.historial_listbox.pack(fill="both", expand=True, padx=16, pady=(0, 16))

    # ==========================
    # ÁREA DE CHAT
    # ==========================

    def _construir_chat(self):
        header = ctk.CTkFrame(self.content, fg_color="#020617", height=64)
        header.pack(fill="x", side="top")

        ctk.CTkLabel(
            header,
            text="Chat con tu agente",
            font=("Segoe UI Semibold", 16),
            text_color="white",
            anchor="w",
            justify="left",
        ).pack(anchor="w", padx=20, pady=(14, 0))

        ctk.CTkLabel(
            header,
            text="Pídele webs, código, ideas, resúmenes…",
            font=("Segoe UI", 12),
            text_color="#9ca3af",
            anchor="w",
            justify="left",
        ).pack(anchor="w", padx=20, pady=(0, 10))

        # Contenedor principal del chat con borde suave
        chat_container = ctk.CTkFrame(
            self.content,
            fg_color="#020617",
            corner_radius=0,
        )
        chat_container.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.scrollable = ctk.CTkScrollableFrame(
            chat_container,
            fg_color="#020617",
            corner_radius=16,
            border_width=1,
            border_color="#111827",
        )
        self.scrollable.pack(fill="both", expand=True, padx=4, pady=4)

        bottom = ctk.CTkFrame(self.content, fg_color="#020617", height=80)
        bottom.pack(fill="x", side="bottom")

        input_container = ctk.CTkFrame(
            bottom,
            fg_color="#020617",
        )
        input_container.pack(fill="x", padx=16, pady=12)

        self.entrada = ctk.CTkEntry(
            input_container,
            placeholder_text="Escribe un mensaje para tu agente…",
            fg_color="#020617",
            border_color="#1f2937",
            border_width=1,
            text_color="white",
            font=("Segoe UI", 13),
            corner_radius=12,
        )
        self.entrada.pack(side="left", padx=(0, 8), fill="x", expand=True)

        self.btn_enviar = ctk.CTkButton(
            input_container,
            text="Enviar",
            width=90,
            fg_color="#1d4ed8",
            hover_color="#1e40af",
            font=("Segoe UI Semibold", 13),
            corner_radius=10,
            command=self._enviar_desde_input
        )
        self.btn_enviar.pack(side="right")

        self.entrada.bind("<Return>", lambda e: self._enviar_desde_input())

        self._agregar_mensaje_ia(
            "Hola Antuan, soy tu agente. ¿Qué te apetece crear hoy?",
            animado=False
        )

    # ==========================
    # UTILIDADES
    # ==========================

    def _bajar_al_final(self):
        self.scrollable.update_idletasks()
        try:
            self.scrollable._parent_canvas.yview_moveto(1.0)
        except Exception:
            pass

    def _avatar_label(self, parent, texto: str, bg: str):
        return ctk.CTkLabel(
            parent,
            text=texto,
            width=28,
            height=28,
            corner_radius=14,
            fg_color=bg,
            text_color="white",
            font=("Segoe UI Semibold", 13),
        )

    # ==========================
    # MENSAJE USUARIO
    # ==========================

    def _agregar_mensaje_usuario(self, texto: str):
        wrapper = ctk.CTkFrame(self.scrollable, fg_color="transparent")
        wrapper.pack(anchor="e", pady=6, padx=10, fill="x")

        fila = ctk.CTkFrame(wrapper, fg_color="transparent")
        fila.pack(anchor="e", fill="x")

        burbuja = ctk.CTkFrame(
            fila,
            fg_color="#1f2937",
            corner_radius=18,
        )
        burbuja.pack(side="right", padx=(4, 4))

        ctk.CTkLabel(
            burbuja,
            text=texto,
            text_color="white",
            font=("Segoe UI", 13),
            justify="left",
            anchor="w",
            wraplength=520
        ).pack(padx=12, pady=8, anchor="w")

        avatar = self._avatar_label(fila, "Tú", "#1d4ed8")
        avatar.pack(side="right")

        self._bajar_al_final()

    # ==========================
    # PARTIR TEXTO EN BLOQUES TEXTO/CÓDIGO
    # ==========================

    def _partir_en_bloques(self, texto: str):
        """
        Divide el mensaje en bloques de texto y bloques de código.
        Detecta SOLO bloques reales:
        - ```python / ```
        - '''python / '''
        """
        lineas = texto.split("\n")
        bloques = []
        buffer = []
        en_codigo = False
        delimitador = None  # ``` o '''

        for linea in lineas:
            l = linea.strip()

            # Inicio de bloque de código
            if not en_codigo and (
                l == "```" or l.startswith("```python") or
                l == "'''" or l.startswith("'''python")
            ):
                if buffer:
                    bloques.append(("texto", "\n".join(buffer).strip()))
                    buffer = []
                en_codigo = True
                delimitador = l[:3]
                continue

            # Fin de bloque de código
            if en_codigo and l == delimitador:
                bloques.append(("codigo", "\n".join(buffer)))
                buffer = []
                en_codigo = False
                delimitador = None
                continue

            buffer.append(linea)

        if buffer:
            tipo = "codigo" if en_codigo else "texto"
            bloques.append((tipo, "\n".join(buffer).strip()))

        return bloques

    # ==========================
    # MENSAJE IA
    # ==========================

    def _agregar_mensaje_ia(self, texto: str, animado: bool = True):
        wrapper = ctk.CTkFrame(self.scrollable, fg_color="transparent")
        wrapper.pack(anchor="w", pady=6, padx=10, fill="x")

        fila = ctk.CTkFrame(wrapper, fg_color="transparent")
        fila.pack(anchor="w", fill="x")

        avatar = self._avatar_label(fila, "IA", "#4b5563")
        avatar.pack(side="left", padx=(0, 4))

        contenedor = ctk.CTkFrame(fila, fg_color="transparent")
        contenedor.pack(side="left", fill="x")

        bloques = self._partir_en_bloques(texto)

        for tipo, contenido in bloques:
            if tipo == "codigo":
                self._mostrar_codigo(contenedor, contenido)
            else:
                if animado:
                    self._animar_texto(contenedor, contenido)
                else:
                    ctk.CTkLabel(
                        contenedor,
                        text=contenido,
                        text_color="#e5e7eb",
                        font=("Segoe UI", 13),
                        wraplength=620,
                        anchor="w",
                        justify="left",
                    ).pack(padx=4, pady=4, anchor="w")

        self._bajar_al_final()

    # ==========================
    # ANIMACIÓN TEXTO NORMAL
    # ==========================

    def _animar_texto(self, contenedor, texto: str):
        label = ctk.CTkLabel(
            contenedor,
            text="",
            text_color="#e5e7eb",
            font=("Segoe UI", 13),
            wraplength=620,
            anchor="w",
            justify="left",
        )
        label.pack(padx=4, pady=4, anchor="w")

        palabras = texto.split(" ")
        acumulado = []

        def paso(i=0):
            if i >= len(palabras):
                return
            acumulado.append(palabras[i])
            label.configure(text=" ".join(acumulado))
            self._bajar_al_final()
            self.root.after(35, lambda: paso(i + 1))

        paso()

    # ==========================
    # BLOQUE DE CÓDIGO
    # ==========================

    def _mostrar_codigo(self, contenedor, contenido: str):
        lineas = contenido.split("\n")

        if lineas and lineas[0].strip().lower().startswith("python"):
            lineas = lineas[1:]

        contenido_limpio = "\n".join(lineas)

        caja_frame = ctk.CTkFrame(
            contenedor,
            fg_color="#020617",
            corner_radius=12,
            border_width=1,
            border_color="#1f2937",
        )
        caja_frame.pack(anchor="w", fill="x", padx=2, pady=4)

        top_bar = ctk.CTkFrame(caja_frame, fg_color="#020617")
        top_bar.pack(fill="x", padx=8, pady=(6, 0))

        ctk.CTkLabel(
            top_bar,
            text="Código",
            text_color="#9ca3af",
            font=("Segoe UI", 11),
            anchor="w",
            justify="left",
        ).pack(side="left")

        ctk.CTkButton(
            top_bar,
            text="Copiar",
            width=64,
            height=24,
            fg_color="#111827",
            hover_color="#1f2937",
            font=("Segoe UI", 11),
            corner_radius=8,
            command=lambda t=contenido_limpio: self._copiar_al_portapapeles(t)
        ).pack(side="right")

        caja = ctk.CTkTextbox(
            caja_frame,
            width=620,
            height=220,
            fg_color="#020617",
            border_color="#020617",
            border_width=0,
            text_color="#e5e7eb",
            font=("Consolas", 12),
            wrap="none"
        )
        caja.pack(padx=8, pady=(2, 8), fill="x")

        self._animar_codigo(caja, contenido_limpio)

    # ==========================
    # ANIMACIÓN CÓDIGO (LÍNEA POR LÍNEA)
    # ==========================

    def _animar_codigo(self, widget, texto: str):
        lineas = texto.split("\n")
        widget.configure(state="normal")
        widget.delete("1.0", "end")

        def escribir(i=0):
            if i >= len(lineas):
                widget.configure(state="disabled")
                self._bajar_al_final()
                return

            widget.insert("end", lineas[i] + "\n")
            widget.see("end")
            self._bajar_al_final()
            self.root.after(40, lambda: escribir(i + 1))

        escribir()

    # ==========================
    # COPIAR
    # ==========================

    def _copiar_al_portapapeles(self, texto: str):
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(texto)
        except Exception:
            pass

    # ==========================
    # ENVÍO
    # ==========================

    def _enviar_desde_input(self):
        texto = self.entrada.get().strip()
        if not texto:
            return

        self.entrada.delete(0, tk.END)
        self._agregar_mensaje_usuario(texto)
        self._registrar_en_historial(texto)

        threading.Thread(
            target=self._procesar_respuesta,
            args=(texto,),
            daemon=True
        ).start()

    def _enviar_texto_desde_sidebar(self, texto: str):
        self.entrada.delete(0, tk.END)
        self.entrada.insert(0, texto)
        self._enviar_desde_input()

    def _procesar_respuesta(self, texto_usuario: str):
        escribiendo = ctk.CTkLabel(
            self.scrollable,
            text="El agente está escribiendo…",
            text_color="#9ca3af",
            font=("Segoe UI Italic", 11),
            anchor="w",
            justify="left",
        )
        escribiendo.pack(anchor="w", padx=16, pady=(2, 0))
        self._bajar_al_final()

        try:
            respuesta = generar_respuesta(texto_usuario)
        except Exception as e:
            respuesta = f"Hubo un error generando la respuesta: {e}"

        def mostrar():
            escribiendo.destroy()
            self._agregar_mensaje_ia(respuesta, animado=True)

        self.root.after(0, mostrar)

    # ==========================
    # HISTORIAL
    # ==========================

    def _registrar_en_historial(self, texto: str):
        resumen = texto.strip()
        if len(resumen) > 40:
            resumen = resumen[:37] + "..."
        self.historial_chats.append(resumen)
        self.historial_listbox.insert("end", resumen)

    # ==========================
    # NUEVA CONVERSACIÓN
    # ==========================

    def _nueva_conversacion(self):
        for widget in self.scrollable.winfo_children():
            widget.destroy()

        self._agregar_mensaje_ia(
            "Nueva conversación iniciada. ¿Qué te apetece crear ahora, Antuan?",
            animado=False
        )

    # ==========================
    # INICIO
    # ==========================

    def iniciar(self):
        self.root.mainloop()


def iniciar_interfaz():
    app = InterfazAgente()
    app.iniciar()
