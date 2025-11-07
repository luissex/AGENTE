"""
Versión de demostración que funciona sin dependencias externas
"""

import tkinter as tk
from tkinter import ttk
from demo_agent import DemoAgent
import threading

class DemoGUI:
    def __init__(self):
        self.agent = DemoAgent()
        self.root = tk.Tk()
        self.root.title("🤖 AGENTE DE BASE DE DATOS")
        self.root.geometry("1200x800")
        # Tema oscuro elegante - Morado oscuro
        self.root.configure(bg='#2d1b4e')
        
        # Estilo para ttk
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Treeview', background='#3d2b5a', foreground='#ffffff', fieldbackground='#3d2b5a')
        style.configure('Treeview.Heading', background='#9b59b6', foreground='#ffffff', font=('Arial', 10, 'bold'))
        style.map('Treeview', background=[('selected', '#8e44ad')])

        # Frame principal con fondo morado oscuro
        main_frame = tk.Frame(self.root, bg='#2d1b4e')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Título con estilo elegante
        title_label = tk.Label(main_frame, text="🤖 AGENTE DE BASE DE DATOS", 
                              font=("Arial", 22, "bold"), fg="#ffffff", bg='#2d1b4e')
        title_label.pack(pady=(0,15))
        
        # Subtítulo decorativo
        subtitle = tk.Label(main_frame, text="▬" * 50, 
                           font=("Arial", 8), fg="#9b59b6", bg='#2d1b4e')
        subtitle.pack(pady=(0,15))

        # Frame de entrada con estilo moderno
        input_frame = tk.Frame(main_frame, bg='#2d1b4e')
        input_frame.pack(fill=tk.X, pady=(0,15))

        # Instrucciones con estilo mejorado
        instructions = tk.Label(input_frame, 
                               text="💡 Ejemplos: 'estudiantes que superan el promedio general' | 'profesores sin clases' | 'materias con más de 3 estudiantes'",
                               font=("Arial", 10, "italic"), fg="#e74c3c", bg='#2d1b4e')
        instructions.pack(pady=(0,10))

        # Input con estilo moderno
        self.label = tk.Label(input_frame, text="💬 Pregunta:", 
                             font=("Arial", 13, "bold"), fg="#f39c12", bg='#2d1b4e')
        self.label.pack(anchor=tk.W)
        
        entry_frame = tk.Frame(input_frame, bg='#2d1b4e')
        entry_frame.pack(fill=tk.X, pady=8)
        
        self.entry = tk.Entry(entry_frame, font=("Arial", 12), width=70, 
                             bg='#3d2b5a', fg='#ffffff', insertbackground='#ffffff',
                             relief=tk.FLAT, bd=2, highlightthickness=2, 
                             highlightbackground='#9b59b6', highlightcolor='#e74c3c')
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,10), ipady=8)
        self.entry.bind('<Return>', lambda e: self.on_send())
        
        self.button = tk.Button(entry_frame, text="🔍 CONSULTAR", command=self.on_send,
                              bg="#e74c3c", fg="white", font=("Arial", 12, "bold"),
                              relief=tk.FLAT, padx=25, pady=8, cursor="hand2",
                              activebackground="#c0392b", activeforeground="white",
                              bd=0, highlightthickness=0)
        self.button.pack(side=tk.RIGHT)

        # Frame de resultados
        results_frame = tk.Frame(main_frame, bg='#2d1b4e')
        results_frame.pack(fill=tk.BOTH, expand=True)

        # Consulta SQL generada con estilo mejorado
        sql_frame = tk.LabelFrame(results_frame, text="📝 Consulta SQL Generada", 
                                 font=("Arial", 13, "bold"), bg='#2d1b4e', 
                                 fg="#9b59b6", labelanchor='n')
        sql_frame.pack(fill=tk.X, pady=(0,12))
        
        self.sql_text = tk.Text(sql_frame, height=3, font=("Consolas", 11), 
                               bg="#1a0d33", fg="#00ff88", relief=tk.FLAT,
                               padx=10, pady=8, insertbackground='#00ff88',
                               wrap=tk.WORD)
        self.sql_text.pack(fill=tk.X, padx=8, pady=8)

        # Tabla de resultados con estilo mejorado
        table_frame = tk.LabelFrame(results_frame, text="📊 Resultados", 
                                  font=("Arial", 13, "bold"), bg='#2d1b4e', 
                                  fg="#9b59b6", labelanchor='n')
        table_frame.pack(fill=tk.BOTH, expand=True)

        # Crear Treeview para la tabla con estilo mejorado
        self.tree = ttk.Treeview(table_frame, style='Treeview')
        
        # Scrollbars para la tabla con estilo
        v_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Mensaje de bienvenida
        self.show_welcome_message()

    def show_welcome_message(self):
        """Mostrar mensaje de bienvenida con estilo mejorado"""
        self.sql_text.insert(tk.END, "-- Bienvenido al AGENTE DE BASE DE DATOS\n")
        self.sql_text.insert(tk.END, "-- Escribe tu pregunta y presiona Enter o haz clic en CONSULTAR")
        
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Mostrar ejemplos en la tabla con estilo mejorado
        self.tree['columns'] = ('ejemplo', 'descripcion')
        self.tree.column('#0', width=0, stretch=tk.NO)
        self.tree.column('ejemplo', width=280, anchor=tk.W)
        self.tree.column('descripcion', width=450, anchor=tk.W)
        
        self.tree.heading('ejemplo', text='💡 Consulta de Ejemplo', anchor=tk.W)
        self.tree.heading('descripcion', text='📝 Descripción', anchor=tk.W)
        
        # Ejemplos con iconos y colores
        ejemplos = [
            ("🔍 muéstrame todos los estudiantes", "Lista todos los estudiantes registrados"),
            ("📊 cuántos estudiantes hay", "Muestra el total de estudiantes"),
            ("👨‍🏫 muéstrame los profesores", "Lista todos los profesores"),
            ("✅ estudiantes activos", "Muestra estudiantes activos"),
            ("⭐ mejores calificaciones", "Muestra las mejores notas"),
            ("❌ estudiantes reprobados", "Lista estudiantes reprobados"),
            ("📚 estudiantes que reprobaron matemáticas", "Estudiantes que reprobaron Matemáticas"),
            ("📖 quiénes reprobaron lenguaje", "Estudiantes que reprobaron Lenguaje"),
            ("🔬 reprobados en ciencias", "Estudiantes que reprobaron Ciencias"),
            ("📈 dame el promedio de maria garcia", "Promedio individual (sin mayúsculas/tildes)"),
            ("📉 promedio de juan lopez", "Promedio individual (sin mayúsculas/tildes)"),
            ("📋 ¿qué materias tienen más de 3 estudiantes?", "Materias con conteo de estudiantes"),
            ("📑 materias con al menos 2 alumnos", "Materias con conteo de estudiantes"),
            ("👨‍🏫 ¿qué profesores no tienen materias asignadas?", "Profesores sin materias asignadas"),
            ("🚫 profesores sin clases", "Profesores sin materias asignadas"),
            ("🏆 estudiantes que superan el promedio general", "Estudiantes con mejor promedio"),
            ("🎯 quienes tienen mejor promedio que el promedio del colegio", "Estudiantes con mejor promedio"),
            ("📊 promedio general", "Calcula el promedio general")
        ]
        
        # Insertar con tags alternados para mejor visualización
        for i, (ejemplo, desc) in enumerate(ejemplos):
            item = self.tree.insert('', tk.END, values=(ejemplo, desc), tags=('even' if i % 2 == 0 else 'odd',))
        
        # Configurar tags con colores alternados
        self.tree.tag_configure('even', background='#4a3d6a', foreground='#ffffff')
        self.tree.tag_configure('odd', background='#3d2b5a', foreground='#ffffff')

    def on_send(self):
        user_input = self.entry.get().strip()
        if not user_input:
            return
            
        self.entry.delete(0, tk.END)
        
        # Mostrar indicador de procesamiento
        self.sql_text.delete(1.0, tk.END)
        self.sql_text.insert(tk.END, "-- Procesando consulta...")
        
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Ejecutar en hilo separado para no bloquear GUI
        threading.Thread(target=self.process_query, args=(user_input,)).start()

    def process_query(self, user_input):
        try:
            # Obtener respuesta del agente
            response = self.agent.handle_user_input(user_input)
            
            # Mostrar consulta SQL
            self.sql_text.delete(1.0, tk.END)
            if response['sql_query']:
                self.sql_text.insert(tk.END, response['sql_query'])
            else:
                self.sql_text.insert(tk.END, "-- No se pudo generar consulta SQL")
            
            # Procesar resultados y mostrar en tabla
            self.display_results_in_table(response)
            
        except Exception as e:
            self.sql_text.delete(1.0, tk.END)
            self.sql_text.insert(tk.END, f"-- ❌ Error: {str(e)}")
            
            # Limpiar tabla y mostrar error con estilo
            for item in self.tree.get_children():
                self.tree.delete(item)
            self.tree.tag_configure('even', background='#4a3d6a', foreground='#ffffff')
            self.tree['columns'] = ('error',)
            self.tree.column('#0', width=0, stretch=tk.NO)
            self.tree.column('error', width=600, anchor=tk.W)
            self.tree.heading('error', text='❌ Error', anchor=tk.W)
            self.tree.insert('', tk.END, values=(str(e),), tags=('even',))

    def display_results_in_table(self, response):
        """Mostrar resultados en la tabla"""
        try:
            # Limpiar tabla
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Asegurar que los tags de color estén configurados
            self.tree.tag_configure('even', background='#4a3d6a', foreground='#ffffff')
            self.tree.tag_configure('odd', background='#3d2b5a', foreground='#ffffff')
            
            # Verificar si la consulta fue exitosa
            if not response['success']:
                # Mostrar mensaje de error con estilo
                self.tree['columns'] = ('error',)
                self.tree.column('#0', width=0, stretch=tk.NO)
                self.tree.column('error', width=600, anchor=tk.W)
                self.tree.heading('error', text='❌ Error', anchor=tk.W)
                self.tree.insert('', tk.END, values=(response['results'],), tags=('even',))
                return
            
            # Obtener resultados
            results = response['results']
            
            # Si es una lista de diccionarios (resultados de consulta)
            if isinstance(results, list) and len(results) > 0:
                # Obtener columnas del primer resultado
                columns = list(results[0].keys())
                
                # Configurar columnas de la tabla
                self.tree['columns'] = columns
                self.tree.column('#0', width=0, stretch=tk.NO)
                
                for col in columns:
                    self.tree.column(col, width=120, anchor=tk.W)
                    self.tree.heading(col, text=col.replace('_', ' ').title(), anchor=tk.W)
                
                # Insertar datos con colores alternados
                for i, row in enumerate(results):
                    values = [str(row.get(col, '')) for col in columns]
                    tag = 'even' if i % 2 == 0 else 'odd'
                    self.tree.insert('', tk.END, values=values, tags=(tag,))
                    
            # Si es un diccionario (resultado único)
            elif isinstance(results, dict):
                # Mostrar como tabla de clave-valor
                self.tree['columns'] = ('campo', 'valor')
                self.tree.column('#0', width=0, stretch=tk.NO)
                self.tree.column('campo', width=200, anchor=tk.W)
                self.tree.column('valor', width=400, anchor=tk.W)
                self.tree.heading('campo', text='Campo', anchor=tk.W)
                self.tree.heading('valor', text='Valor', anchor=tk.W)
                
                for i, (key, value) in enumerate(results.items()):
                    tag = 'even' if i % 2 == 0 else 'odd'
                    self.tree.insert('', tk.END, values=(key, str(value)), tags=(tag,))
                    
            else:
                # Si no es una estructura reconocida, mostrar como texto
                self.tree['columns'] = ('resultado',)
                self.tree.column('#0', width=0, stretch=tk.NO)
                self.tree.column('resultado', width=600, anchor=tk.W)
                self.tree.heading('resultado', text='Resultado', anchor=tk.W)
                self.tree.insert('', tk.END, values=(str(results),), tags=('even',))
                
        except Exception as e:
            # En caso de error, mostrar mensaje de error con estilo
            for item in self.tree.get_children():
                self.tree.delete(item)
            self.tree.tag_configure('even', background='#4a3d6a', foreground='#ffffff')
            self.tree['columns'] = ('error',)
            self.tree.column('#0', width=0, stretch=tk.NO)
            self.tree.column('error', width=600, anchor=tk.W)
            self.tree.heading('error', text='❌ Error al mostrar resultados', anchor=tk.W)
            self.tree.insert('', tk.END, values=(str(e),), tags=('even',))

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = DemoGUI()
    app.run()
