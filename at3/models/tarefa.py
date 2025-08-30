class Tarefa:
    def __init__(self, nome, descricao, data_inicio, data_final, tipo_tarefa, situacao="Não feito"):
        self.nome = nome
        self.descricao = descricao
        self.data_inicio = data_inicio
        self.data_final = data_final
        self.tipo_tarefa = tipo_tarefa
        self.situacao = situacao
    
    def to_dict(self):
        return {
            'nome': self.nome,
            'descricao': self.descricao,
            'data_inicio': self.data_inicio,
            'data_final': self.data_final,
            'tipo_tarefa': self.tipo_tarefa,
            'situacao': self.situacao
        }