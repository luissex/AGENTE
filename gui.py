import tkinter as tk
from tkinter import scrolledtext
from logic_agent import Agent
import threading

class GUI:
    def __init__(self):
        self.agent = Agent()
        self.root = tk.Tk()
        self.root.title("🤖 Agente IA de Bases de Datos")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f2f5")
        
        # Configurar tema de colores moderno
        self.colors = {
            'bg_main': '#f0f2f5',
            'bg_card': '#ffffff',
            'bg_input': '#f8f9fa',
            'bg_button': '#007bff',
            'bg_button_hover': '#0056b3',
            'text_primary': '#212529',
            'text_secondary': '#6c757d',
            'border': '#dee2e6',
            'accent': '#007bff',
            'user_msg': '#e3f2fd',
            'agent_msg': '#f1f8e9',
            'error': '#ffebee'
        }
        
        # Configurar fuente
        self.font_title = ('Segoe UI', 16, 'bold')
        self.font_label = ('Segoe UI', 10)
        self.font_text = ('Segoe UI', 10)
        self.font_button = ('Segoe UI', 10, 'bold')
        
        self.setup_ui()
        
    def setup_ui(self):
        # Frame principal con padding
        main_frame = tk.Frame(self.root, bg=self.colors['bg_main'], padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        title_frame = tk.Frame(main_frame, bg=self.colors['bg_main'])
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(
            title_frame,
            text="🤖 Agente IA de Bases de Datos",
            font=self.font_title,
            bg=self.colors['bg_main'],
            fg=self.colors['text_primary']
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Haz preguntas en lenguaje natural sobre tu base de datos",
            font=('Segoe UI', 9),
            bg=self.colors['bg_main'],
            fg=self.colors['text_secondary']
        )
        subtitle_label.pack(pady=(5, 0))
        
        # Sección de entrada (Card style)
        input_card = tk.Frame(
            main_frame,
            bg=self.colors['bg_card'],
            relief=tk.FLAT,
            padx=20,
            pady=20
        )
        input_card.pack(fill=tk.X, pady=(0, 15))
        
        # Label para el input
        input_label = tk.Label(
            input_card,
            text="💬 Tu pregunta:",
            font=self.font_label,
            bg=self.colors['bg_card'],
            fg=self.colors['text_primary'],
            anchor='w'
        )
        input_label.pack(fill=tk.X, pady=(0, 10))
        
        # Frame para entrada y botón
        input_frame = tk.Frame(input_card, bg=self.colors['bg_card'])
        input_frame.pack(fill=tk.X)
        
        # Campo de entrada mejorado
        self.entry = tk.Entry(
            input_frame,
            font=self.font_text,
            bg=self.colors['bg_input'],
            fg=self.colors['text_primary'],
            relief=tk.SOLID,
            borderwidth=1,
            highlightthickness=2,
            highlightcolor=self.colors['accent'],
            highlightbackground=self.colors['border']
        )
        self.entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, ipady=8, padx=(0, 10))
        self.entry.bind('<Return>', lambda e: self.on_send())
        
        # Botón mejorado
        self.button = tk.Button(
            input_frame,
            text="🚀 Enviar",
            command=self.on_send,
            font=self.font_button,
            bg=self.colors['bg_button'],
            fg='white',
            activebackground=self.colors['bg_button_hover'],
            activeforeground='white',
            relief=tk.FLAT,
            cursor='hand2',
            padx=20,
            pady=8
        )
        self.button.pack(side=tk.RIGHT)
        
        # Sección de salida (Card style)
        output_card = tk.Frame(
            main_frame,
            bg=self.colors['bg_card'],
            relief=tk.FLAT,
            padx=20,
            pady=20
        )
        output_card.pack(fill=tk.BOTH, expand=True)
        
        # Label para el output
        output_label = tk.Label(
            output_card,
            text="📋 Conversación:",
            font=self.font_label,
            bg=self.colors['bg_card'],
            fg=self.colors['text_primary'],
            anchor='w'
        )
        output_label.pack(fill=tk.X, pady=(0, 10))
        
        # Área de texto con scrollbar integrado
        text_frame = tk.Frame(output_card, bg=self.colors['bg_card'])
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        # Text widget mejorado con scrollbar automático
        self.text = scrolledtext.ScrolledText(
            text_frame,
            height=20,
            font=self.font_text,
            bg='white',
            fg=self.colors['text_primary'],
            relief=tk.SOLID,
            borderwidth=1,
            wrap=tk.WORD,
            padx=15,
            pady=15,
            spacing1=5,
            spacing2=3,
            spacing3=5
        )
        self.text.pack(fill=tk.BOTH, expand=True)
        
        # Configurar tags para mensajes con colores
        self.text.tag_config('user', background=self.colors['user_msg'], 
                           foreground=self.colors['text_primary'], 
                           lmargin1=20, lmargin2=20, rmargin=20,
                           relief=tk.FLAT, borderwidth=0)
        self.text.tag_config('agent', background=self.colors['agent_msg'],
                           foreground=self.colors['text_primary'],
                           lmargin1=20, lmargin2=20, rmargin=20,
                           relief=tk.FLAT, borderwidth=0)
        self.text.tag_config('error', background=self.colors['error'],
                           foreground='#c62828',
                           lmargin1=20, lmargin2=20, rmargin=20,
                           relief=tk.FLAT, borderwidth=0)
        self.text.tag_config('processing', foreground=self.colors['text_secondary'],
                           font=('Segoe UI', 9, 'italic'))
        
        # Mensaje de bienvenida
        welcome_msg = "Bienvenido al Agente IA de Bases de Datos.\nPuedes hacer preguntas en lenguaje natural sobre tu base de datos.\n\n"
        self.text.insert(tk.END, welcome_msg, 'agent')
        self.text.insert(tk.END, "\n")
        self.text.config(state=tk.DISABLED)
        
        # Enfocar el campo de entrada automáticamente
        self.entry.focus_set()
        
    def on_send(self):
        user_input = self.entry.get().strip()
        if not user_input:
            return
            
        self.entry.delete(0, tk.END)
        self.text.config(state=tk.NORMAL)
        
        # Insertar mensaje del usuario
        self.text.insert(tk.END, f"👤 Tú: {user_input}\n\n", 'user')
        self.text.see(tk.END)
        self.text.config(state=tk.DISABLED)
        
        # Ejecutar en hilo separado para no bloquear GUI
        threading.Thread(target=self.process_query, args=(user_input,), daemon=True).start()

    def process_query(self, user_input):
        try:
            self.text.config(state=tk.NORMAL)
            
            # Mostrar indicador de procesamiento
            processing_start = self.text.index(tk.END)
            self.text.insert(tk.END, "🤔 Agente: Procesando tu consulta...\n", 'processing')
            self.text.see(tk.END)
            self.text.config(state=tk.DISABLED)
            self.root.update()
            
            answer = self.agent.handle_user_input(user_input)
            
            # Reemplazar el mensaje de "Procesando..."
            self.text.config(state=tk.NORMAL)
            self.text.delete(processing_start, tk.END)
            
            # Insertar respuesta del agente
            self.text.insert(tk.END, f"🤖 Agente: {answer}\n\n", 'agent')
            self.text.see(tk.END)
            self.text.config(state=tk.DISABLED)
            
        except Exception as e:
            self.text.config(state=tk.NORMAL)
            self.text.insert(tk.END, f"❌ Error: {str(e)}\n\n", 'error')
            self.text.see(tk.END)
            self.text.config(state=tk.DISABLED)

    def run(self):
        self.root.mainloop()
