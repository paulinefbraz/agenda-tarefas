import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
from database.database import listar_tarefas, buscar_tarefas_por_situacao, buscar_tarefas_por_tipo, buscar_tarefas_por_periodo, marcar_como_feita, apagar_tarefa_por_id

class JanelaListagem:
    def __init__(self, root):
        self.root = root
        self.root.title("Listagem de Tarefas")
        self.root.geometry("900x600")
        
        # Frame principal
        self.main_frame = ttk.Frame(root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar expansão
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)
        self.main_frame.rowconfigure(1, weight=1)
        
        # Frame de filtros
        self.filtros_frame = ttk.LabelFrame(self.main_frame, text="Filtros", padding="10")
        self.filtros_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Filtro por situação
        ttk.Label(self.filtros_frame, text="Situação:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.filtro_situacao = ttk.Combobox(self.filtros_frame, values=["Todas", "Feito", "Não feito"], width=15)
        self.filtro_situacao.grid(row=0, column=1, sticky=tk.W, padx=(0, 15))
        self.filtro_situacao.set("Todas")
        self.filtro_situacao.bind("<<ComboboxSelected>>", self.aplicar_filtros)
        
        # Filtro por tipo
        ttk.Label(self.filtros_frame, text="Tipo:").grid(row=0, column=2, sticky=tk.W, padx=(15, 5))
        self.filtro_tipo = ttk.Combobox(self.filtros_frame, values=["Todos", "Trabalho", "Estudo", "Pessoal", "Outro"], width=15)
        self.filtro_tipo.grid(row=0, column=3, sticky=tk.W, padx=(0, 15))
        self.filtro_tipo.set("Todos")
        self.filtro_tipo.bind("<<ComboboxSelected>>", self.aplicar_filtros)
        
        # Filtro por data
        ttk.Label(self.filtros_frame, text="Período:").grid(row=0, column=4, sticky=tk.W, padx=(15, 5))
        self.filtro_data = ttk.Combobox(self.filtros_frame, values=["Todos", "Hoje", "Esta semana", "Este mês"], width=15)
        self.filtro_data.grid(row=0, column=5, sticky=tk.W)
        self.filtro_data.set("Todos")
        self.filtro_data.bind("<<ComboboxSelected>>", self.aplicar_filtros)
        
        # Botão limpar filtros
        ttk.Button(self.filtros_frame, text="Limpar Filtros", command=self.limpar_filtros).grid(row=0, column=6, padx=(15, 0))
        
        # Frame de botões de ação
        botoes_acao_frame = ttk.Frame(self.main_frame)
        botoes_acao_frame.grid(row=1, column=0, columnspan=2, pady=(0, 10))
        
        ttk.Button(botoes_acao_frame, text="Marcar como Feita", 
                  command=self.marcar_selecionada_como_feita).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(botoes_acao_frame, text="Apagar Selecionada", 
                  command=self.apagar_selecionada).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(botoes_acao_frame, text="Atualizar", 
                  command=self.carregar_tarefas).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(botoes_acao_frame, text="Fechar", 
                  command=self.root.destroy).pack(side=tk.LEFT, padx=5)
        
        # Treeview para listagem
        self.tree_frame = ttk.Frame(self.main_frame)
        self.tree_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar treeview
        colunas = ("ID", "Nome", "Descrição", "Início", "Fim", "Tipo", "Situação")
        self.tree = ttk.Treeview(self.tree_frame, columns=colunas, show="headings", height=20)
        
        # Definir headings
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor=tk.CENTER)
        
        # Ajustar largura de colunas específicas
        self.tree.column("Nome", width=150)
        self.tree.column("Descrição", width=200)
        self.tree.column("Início", width=100)
        self.tree.column("Fim", width=100)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(self.tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(self.tree_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Layout
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        # Configurar expansão
        self.tree_frame.columnconfigure(0, weight=1)
        self.tree_frame.rowconfigure(0, weight=1)
        
        # Carregar tarefas inicialmente
        self.carregar_tarefas()
    
    def carregar_tarefas(self, tarefas=None):
        # Limpar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Se não foram fornecidas tarefas, buscar todas
        if tarefas is None:
            tarefas = listar_tarefas()
        
        # Adicionar tarefas à treeview
        for tarefa in tarefas:
            self.tree.insert("", "end", values=tarefa)
    
    def aplicar_filtros(self, event=None):
        situacao = self.filtro_situacao.get()
        tipo = self.filtro_tipo.get()
        periodo = self.filtro_data.get()
        
        # Aplicar filtro de situação
        if situacao == "Todas":
            tarefas = listar_tarefas()
        else:
            tarefas = buscar_tarefas_por_situacao(situacao)
        
        # Aplicar filtro de tipo
        if tipo != "Todos":
            tarefas = [t for t in tarefas if t[5] == tipo]
        
        # Aplicar filtro de período
        if periodo != "Todos":
            hoje = datetime.now().date()
            if periodo == "Hoje":
                data_str = hoje.strftime("%Y-%m-%d")
                tarefas = [t for t in tarefas if t[3] == data_str]
            elif periodo == "Esta semana":
                inicio_semana = hoje - timedelta(days=hoje.weekday())
                fim_semana = inicio_semana + timedelta(days=6)
                tarefas = [t for t in tarefas if inicio_semana.strftime("%Y-%m-%d") <= t[3] <= fim_semana.strftime("%Y-%m-%d")]
            elif periodo == "Este mês":
                inicio_mes = hoje.replace(day=1)
                if inicio_mes.month == 12:
                    fim_mes = inicio_mes.replace(year=inicio_mes.year+1, month=1, day=1) - timedelta(days=1)
                else:
                    fim_mes = inicio_mes.replace(month=inicio_mes.month+1, day=1) - timedelta(days=1)
                tarefas = [t for t in tarefas if inicio_mes.strftime("%Y-%m-%d") <= t[3] <= fim_mes.strftime("%Y-%m-%d")]
        
        self.carregar_tarefas(tarefas)
    
    def limpar_filtros(self):
        self.filtro_situacao.set("Todas")
        self.filtro_tipo.set("Todos")
        self.filtro_data.set("Todos")
        self.carregar_tarefas()
    
    def marcar_selecionada_como_feita(self):
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione uma tarefa!")
            return
        
        item = selecionado[0]
        valores = self.tree.item(item, 'values')
        id_tarefa = valores[0]
        
        try:
            marcar_como_feita(id_tarefa)
            messagebox.showinfo("Sucesso", "Tarefa marcada como feita!")
            self.carregar_tarefas()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao marcar tarefa: {str(e)}")
    
    def apagar_selecionada(self):
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione uma tarefa!")
            return
        
        item = selecionado[0]
        valores = self.tree.item(item, 'values')
        id_tarefa = valores[0]
        nome_tarefa = valores[1]
        
        resultado = messagebox.askyesno(
            "Confirmar", 
            f"Tem certeza que deseja apagar a tarefa:\n'{nome_tarefa}'?\nEsta ação não pode ser desfeita."
        )
        
        if resultado:
            try:
                apagar_tarefa_por_id(id_tarefa)
                messagebox.showinfo("Sucesso", "Tarefa apagada com sucesso!")
                self.carregar_tarefas()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao apagar tarefa: {str(e)}")