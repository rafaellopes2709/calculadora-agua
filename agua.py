#Rafael Lopes - G2

#!/usr/bin/rnv python3
# -*- coding: utf-8 -*-

import gi
import os
import math

gi.require_version('Gtk', '3.0')
from gi.repository import Gtk


PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.path.join(PASTA, 'agua.glade')

class Aplicacao:
    def __init__(self):
        self.builder = Gtk.Builder()
        self.builder.add_from_file(ARQUIVO)
        self.builder.connect_signals(self)

        #eu tinha escrito as variáveis aqui no init diferente de como tava lendo la pra baixo, dai tava dando erro, fui 
        # pesquisar oq tava rolando e a ia me explicou q o nome aqui no init deveria ser igual ao q ta no glade, 
        # ent ajustei pro nome ficar igual, e funcionou.

        self.janela = self.builder.get_object('jan_principal')
        self.spn_peso = self.builder.get_object('spn_peso')
        self.spn_peso.set_range(1, 300) #meu spn_peso tava pegando o resultado e lendo como 0, ent adicionei essa linha pra ele validar resultados de 1 até 300kg
        self.spn_peso.set_increments(1, 10) #acrescentei essa linha pro botão de + e - funcionarem ao ajustar o peso.
        self.cmb_atividade = self.builder.get_object('cmb_atividade')
        self.chk_clima = self.builder.get_object('btn_quente')
        self.btn_limpar = self.builder.get_object('btn_limpar')
        self.btn_calcular = self.builder.get_object('btn_calcular')
        self.lbl_resultado = self.builder.get_object('lbl_resultado')

        self.janela.show_all()

    def fator_da_atividade(self):
        atividade = self.cmb_atividade.get_active()
        if atividade == 0:
            return 1.00
        elif atividade == 1:
            return 1.15
        else:
            return 1.30

    def calcular_meta(self, peso, fator_atividade, clima_quente):
        if clima_quente:
            fator_clima = 1.10
        else:
            fator_clima = 1.00

        meta_ml = peso * 35 * fator_clima * fator_atividade
        return meta_ml

    def contar_copos(self, meta_ml):
        copos = math.ceil(meta_ml / 200)
        return copos

    def ao_limpar(self, botao):
        self.spn_peso.set_value(0)
        self.cmb_atividade.set_active(0)
        self.chk_clima.set_active(False)
        self.lbl_resultado.set_text("")

    def ao_calcular(self, botao):
        peso = self.spn_peso.get_value()
        fator_atividade = self.fator_da_atividade()
        clima_quente = self.chk_clima.get_active()
        meta_ml = self.calcular_meta(peso, fator_atividade, clima_quente)
        meta_litros = meta_ml / 1000
        copos = self.contar_copos(meta_ml)
        self.lbl_resultado.set_text(f"Meta diária: {meta_litros:.2f} L - {copos} copos de 200 ml")

    def ao_destruir(self, janela):
        Gtk.main_quit()


if __name__ == '__main__':
    app = Aplicacao()
    Gtk.main()

