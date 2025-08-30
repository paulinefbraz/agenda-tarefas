import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from database.database import inserir_tarefa, listar_tarefas, apagar_tarefas_nao_feitas, marcar_como_feita, buscar_tarefas_por_nome
from models.tarefa import Tarefa
from views.listagem import JanelaListagem

class InterfaceTarefas:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Agenda de Tarefas")
        self.root.geometry("700x600")
        
        # Frame principal
        self.main_frame = ttk.Frame(root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar expansão
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)
        
        # Campos do formulário
        ttk.Label(self.main_frame, text="Nome:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.nome_entry = ttk.Entry(self.main_frame, width=40)
        self.nome_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(self.main_frame, text="Descrição:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.descricao_text = tk.Text(self.main_frame, width=30, height=4)
        self.descricao_text.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(self.main_frame, text="Data Início (YYYY-MM-DD):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.data_inicio_entry = ttk.Entry(self.main_frame, width=20)
        self.data_inicio_entry.grid(row=2, column=1, sticky=tk.W, pady=5)
        self.data_inicio_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        ttk.Label(self.main_frame, text="Data Final (YYYY-MM-DD):").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.data_final_entry = ttk.Entry(self.main_frame, width=20)
        self.data_final_entry.grid(row=3, column=1, sticky=tk.W, pady=5)
        self.data_final_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        ttk.Label(self.main_frame, text="Tipo Tarefa:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.tipo_tarefa_combo = ttk.Combobox(self.main_frame, values=["Trabalho", "Estudo", "Pessoal", "Outro"])
        self.tipo_tarefa_combo.grid(row=4, column=1, sticky=tk.W, pady=5)
        self.tipo_tarefa_combo.set("Trabalho")
        
        ttk.Label(self.main_frame, text="Situação:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.situacao_combo = ttk.Combobox(self.main_frame, values=["Não feito", "Feito"])
        self.situacao_combo.grid(row=5, column=1, sticky=tk.W, pady=5)
        self.situacao_combo.set("Não feito")
        
        # Botões
        self.botoes_frame = ttk.Frame(self.main_frame)
        self.botoes_frame.grid(row=6, column=0, columnspan=2, pady=10)

        ttk.Button(self.botoes_frame, text="Salvar Tarefa", command=self.salvar_tarefa).pack(side=tk.LEFT, padx=5)
        ttk.Button(self.botoes_frame, text="Listar Tarefas", command=self.listar_tarefas).pack(side=tk.LEFT, padx=5)
        ttk.Button(self.botoes_frame, text="Limpar Campos", command=self.limpar_campos).pack(side=tk.LEFT, padx=5)
        ttk.Button(self.botoes_frame, text="Marcar como Feita", command=self.marcar_como_feita).pack(side=tk.LEFT, padx=5)
        ttk.Button(self.botoes_frame, text="Apagar Não Feitas", command=self.apagar_nao_feitas).pack(side=tk.LEFT, padx=5)
        ttk.Button(self.botoes_frame, text="Listagem Detalhada", command=self.abrir_listagem_detalhada).pack(side=tk.LEFT, padx=5)
        ttk.Button(self.botoes_frame, text="Estatísticas", command=self.mostrar_estatisticas).pack(side=tk.LEFT, padx=5)
        
        # Frame de filtro por nome
        filtro_frame = ttk.Frame(self.main_frame)
        filtro_frame.grid(row=7, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 5))
        
        ttk.Label(filtro_frame, text="Filtrar por nome:").pack(side=tk.LEFT, padx=(0, 5))
        self.filtro_nome_entry = ttk.Entry(filtro_frame, width=20)
        self.filtro_nome_entry.pack(side=tk.LEFT, padx=(0, 5))
        self.filtro_nome_entry.bind('<KeyRelease>', self.filtrar_por_nome)
        
        ttk.Button(filtro_frame, text="Limpar Filtro", command=self.limpar_filtro).pack(side=tk.LEFT)
        
        # Área de listagem
        ttk.Label(self.main_frame, text="Tarefas Cadastradas:").grid(row=8, column=0, columnspan=2, sticky=tk.W, pady=(20, 5))

        self.tree = ttk.Treeview(self.main_frame, columns=("ID", "Nome", "Início", "Fim", "Tipo", "Situação"), show="headings", height=8)

        self.tree.heading("ID", text="ID")
        self.tree.heading("Nome", text="Nome")
        self.tree.heading("Início", text="Início")
        self.tree.heading("Fim", text="Fim")
        self.tree.heading("Tipo", text="Tipo")
        self.tree.heading("Situação", text="Situação")

        self.tree.column("ID", width=50)
        self.tree.column("Nome", width=150)
        self.tree.column("Início", width=80)
        self.tree.column("Fim", width=80)
        self.tree.column("Tipo", width=80)
        self.tree.column("Situação", width=80)

        self.tree.grid(row=9, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        # Scrollbar para a treeview
        scrollbar = ttk.Scrollbar(self.main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.grid(row=9, column=2, sticky=(tk.N, tk.S))
        self.tree.configure(yscrollcommand=scrollbar.set)
    
    def salvar_tarefa(self):
        # Obter valores dos campos
        nome = self.nome_entry.get()
        descricao = self.descricao_text.get("1.0", tk.END).strip()
        data_inicio = self.data_inicio_entry.get()
        data_final = self.data_final_entry.get()
        tipo_tarefa = self.tipo_tarefa_combo.get()
        situacao = self.situacao_combo.get()
        
        # Validar campos obrigatórios
        if not nome or not data_inicio or not data_final:
            messagebox.showerror("Erro", "Preencha todos os campos obrigatórios!")
            return
        
        # Criar e salvar tarefa
        try:
            tarefa_obj = Tarefa(nome, descricao, data_inicio, data_final, tipo_tarefa, situacao)
            tarefa_dict = tarefa_obj.to_dict()
            inserir_tarefa(tarefa_dict)
            messagebox.showinfo("Sucesso", "Tarefa salva com sucesso!")
            self.limpar_campos()
            self.listar_tarefas()  # Atualiza a lista
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar tarefa: {str(e)}")
    
    def listar_tarefas(self):
        # Limpar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Buscar e exibir tarefas
        tarefas = listar_tarefas()
        for tarefa in tarefas:
            self.tree.insert("", "end", values=(tarefa[0], tarefa[1], tarefa[3], tarefa[4], tarefa[5], tarefa[6]))
    
    def abrir_listagem_detalhada(self):
        # Criar uma nova janela para listagem detalhada
        janela_listagem = tk.Toplevel(self.root)
        app_listagem = JanelaListagem(janela_listagem)
    
    def mostrar_estatisticas(self):
        tarefas = listar_tarefas()
        total = len(tarefas)
        concluidas = sum(1 for t in tarefas if t[6] == "Feito")
        pendentes = total - concluidas
        
        messagebox.showinfo("Estatísticas", 
                           f"Total de tarefas: {total}\n"
                           f"Tarefas concluídas: {concluidas}\n"
                           f"Tarefas pendentes: {pendentes}")
    
    def limpar_campos(self):
        self.nome_entry.delete(0, tk.END)
        self.descricao_text.delete("1.0", tk.END)
        self.data_inicio_entry.delete(0, tk.END)
        self.data_inicio_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.data_final_entry.delete(0, tk.END)
        self.data_final_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.tipo_tarefa_combo.set("Trabalho")
        self.situacao_combo.set("Não feito")
    
    def apagar_nao_feitas(self):
        resultado = messagebox.askyesno(
            "Confirmar", 
            "Tem certeza que deseja apagar TODAS as tarefas não feitas?\nEsta ação não pode ser desfeita."
        )
        
        if resultado:
            try:
                quantidade = apagar_tarefas_nao_feitas()
                messagebox.showinfo("Sucesso", f"{quantidade} tarefa(s) não feita(s) foram apagadas!")
                self.listar_tarefas()  # Atualiza a lista
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao apagar tarefas: {str(e)}")
    
    def marcar_como_feita(self):
        # Obter item selecionado na treeview
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione uma tarefa para marcar como feita!")
            return
        
        item = selecionado[0]
        valores = self.tree.item(item, 'values')
        id_tarefa = valores[0]  # ID está na primeira coluna
        
        try:
            marcar_como_feita(id_tarefa)
            messagebox.showinfo("Sucesso", "Tarefa marcada como feita!")
            self.listar_tarefas()  # Atualiza a lista
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao marcar tarefa: {str(e)}")
    
    def filtrar_por_nome(self, event=None):
        termo = self.filtro_nome_entry.get().strip()
        
        if not termo:
            self.listar_tarefas()
            return
        
        try:
            tarefas_filtradas = buscar_tarefas_por_nome(termo)
            
            # Limpar treeview
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Adicionar tarefas filtradas
            for tarefa in tarefas_filtradas:
                self.tree.insert("", "end", values=(tarefa[0], tarefa[1], tarefa[3], tarefa[4], tarefa[5], tarefa[6]))
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao filtrar: {str(e)}")
    
    def limpar_filtro(self):
        self.filtro_nome_entry.delete(0, tk.END)
        self.listar_tarefas()