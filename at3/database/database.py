import sqlite3

def criar_banco():
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS tarefas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        descricao TEXT,
        data_inicio DATE NOT NULL,
        data_final DATE NOT NULL,
        tipo_tarefa TEXT NOT NULL,
        situacao TEXT NOT NULL
    )
    ''')
    
    conn.commit()
    conn.close()

def inserir_tarefa(tarefa):
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    INSERT INTO tarefas (nome, descricao, data_inicio, data_final, tipo_tarefa, situacao)
    VALUES (?, ?, ?, ?, ?, ?)
    ''', (tarefa['nome'], tarefa['descricao'], tarefa['data_inicio'], 
          tarefa['data_final'], tarefa['tipo_tarefa'], tarefa['situacao']))
    
    conn.commit()
    conn.close()

def listar_tarefas():
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM tarefas')
    tarefas = cursor.fetchall()
    
    conn.close()
    return tarefas

def buscar_tarefas_por_situacao(situacao):
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM tarefas WHERE situacao = ? ORDER BY data_inicio', (situacao,))
    tarefas = cursor.fetchall()
    
    conn.close()
    return tarefas

def buscar_tarefas_por_tipo(tipo):
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM tarefas WHERE tipo_tarefa = ? ORDER BY data_inicio', (tipo,))
    tarefas = cursor.fetchall()
    
    conn.close()
    return tarefas

def buscar_tarefas_por_periodo(data_inicio, data_final):
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM tarefas WHERE data_inicio BETWEEN ? AND ? ORDER BY data_inicio', 
                  (data_inicio, data_final))
    tarefas = cursor.fetchall()
    
    conn.close()
    return tarefas

def apagar_tarefas_nao_feitas():
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM tarefas WHERE situacao = "Não feito"')
    linhas_afetadas = cursor.rowcount
    
    conn.commit()
    conn.close()
    return linhas_afetadas

def marcar_como_feita(id_tarefa):
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('UPDATE tarefas SET situacao = "Feito" WHERE id = ?', (id_tarefa,))
    
    conn.commit()
    conn.close()

def buscar_tarefas_por_nome(nome):
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM tarefas WHERE nome LIKE ?', (f'%{nome}%',))
    tarefas = cursor.fetchall()
    
    conn.close()
    return tarefas

def apagar_tarefa_por_id(id_tarefa):
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM tarefas WHERE id = ?', (id_tarefa,))
    
    conn.commit()
    conn.close()

def buscar_tarefa_por_id(id_tarefa):
    conn = sqlite3.connect('agenda_tarefas.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM tarefas WHERE id = ?', (id_tarefa,))
    tarefa = cursor.fetchone()
    
    conn.close()
    return tarefa

# Inicializar o banco de dados quando este módulo for importado
criar_banco()
