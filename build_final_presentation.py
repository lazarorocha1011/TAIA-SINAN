"""
build_final_presentation.py
===========================
Gerador da apresentação final de 10 minutos da disciplina (Atividade 5 + Atividade Final):
'apresentacao_final_modelos_tb.pptx' e 'roteiro_apresentacao_final_10min.md'.

Inclui:
- 10 slides widescreen (16:9) dimensionados para apresentação de até 10 minutos (5 slides por integrante).
- Matrizes de confusão incorporadas em alta definição ('matriz_confusao_teste.png' e 'matrizes_confusao_modelos.png').
- Tabelas completas com Top 5 da Atividade 5, comparação Padrão vs. Melhor (Validação e Teste),
  comparação dos 3 modelos na Validação Cruzada e avaliação dos 4 modelos no Teste (VP, FN, FP, VN,
  Sensibilidade, Especificidade, Precisão, F1, AUC e Acurácia).
- Defesa fundamentada do modelo escolhido para uso prático no SUS: Random Forest (maior sensibilidade).
"""

import os
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# Garantir que o CSV Top 5 no disco tenha a coluna 'Posição' idêntica ao notebook
df_g = pd.read_csv("tabela_busca_em_grade.csv")
df_t5 = df_g.head(5).reset_index(drop=True)
df_t5.index = df_t5.index + 1
df_t5.index.name = "Posição"
df_t5.to_csv("tabela_top5_busca_em_grade.csv", index=True, encoding="utf-8-sig")

OUTPUT_PPTX = "apresentacao_final_modelos_tb.pptx"
CM_ATIV5_PATH = "matriz_confusao_teste.png"
CM_4MOD_PATH = "matrizes_confusao_modelos.png"

TOTAL_SLIDES = 10

# Paleta Visual Institucional (Dark Slate / Deep Navy)
COLOR_BG = RGBColor(15, 23, 42)           # #0F172A
COLOR_CARD_BG = RGBColor(30, 41, 59)      # #1E293B
COLOR_CARD_BORDER = RGBColor(51, 65, 85)  # #334155
COLOR_CARD_ALT = RGBColor(36, 50, 72)     # #243248
COLOR_HIGHLIGHT_ROW = RGBColor(16, 65, 58)# #10413A (destaque vencedor)
COLOR_CYAN = RGBColor(14, 165, 233)       # #0EA5E9
COLOR_TEAL = RGBColor(20, 184, 166)       # #14B8A6
COLOR_EMERALD = RGBColor(16, 185, 129)    # #10B981
COLOR_AMBER = RGBColor(245, 158, 11)      # #F59E0B
COLOR_CRIMSON = RGBColor(239, 68, 68)     # #EF4444
COLOR_WHITE = RGBColor(248, 250, 252)     # #F8FAFC
COLOR_MUTED = RGBColor(148, 163, 184)     # #94A3B8
COLOR_HEADER_BG = RGBColor(3, 105, 161)   # #0369A1
COLOR_HEADER_TEAL = RGBColor(15, 118, 110)# #0F766E

FONT_MAIN = "Calibri"
FONT_HEADING = "Segoe UI"


def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def add_blank_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = COLOR_BG
    bg.line.fill.background()
    return slide


def add_header(slide, category_tag, title_text, subtitle_text, presenter_name, slide_num, timing_str):
    tag_box = slide.shapes.add_textbox(Inches(0.65), Inches(0.32), Inches(8.8), Inches(0.28))
    tf_tag = tag_box.text_frame
    tf_tag.margin_left = tf_tag.margin_top = tf_tag.margin_right = tf_tag.margin_bottom = 0
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = category_tag.upper()
    p_tag.font.name = FONT_HEADING
    p_tag.font.size = Pt(10.5)
    p_tag.font.bold = True
    p_tag.font.color.rgb = COLOR_CYAN

    title_box = slide.shapes.add_textbox(Inches(0.65), Inches(0.60), Inches(8.8), Inches(0.48))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.name = FONT_HEADING
    p_title.font.size = Pt(20)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_WHITE

    sub_box = slide.shapes.add_textbox(Inches(0.65), Inches(1.12), Inches(8.8), Inches(0.34))
    tf_sub = sub_box.text_frame
    tf_sub.word_wrap = True
    tf_sub.margin_left = tf_sub.margin_top = tf_sub.margin_right = tf_sub.margin_bottom = 0
    p_sub = tf_sub.paragraphs[0]
    p_sub.text = subtitle_text
    p_sub.font.name = FONT_MAIN
    p_sub.font.size = Pt(11.5)
    p_sub.font.color.rgb = COLOR_MUTED

    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.65), Inches(0.38), Inches(3.05), Inches(0.44))
    pill.fill.solid()
    pill.fill.fore_color.rgb = COLOR_CARD_BG
    pill.line.color.rgb = COLOR_TEAL
    pill.line.width = Pt(1)
    tf_pill = pill.text_frame
    tf_pill.margin_left = tf_pill.margin_right = tf_pill.margin_top = tf_pill.margin_bottom = 0
    p_pill = tf_pill.paragraphs[0]
    p_pill.text = f"{presenter_name}  •  {timing_str}"
    p_pill.alignment = PP_ALIGN.CENTER
    p_pill.font.name = FONT_HEADING
    p_pill.font.size = Pt(9.5)
    p_pill.font.bold = True
    p_pill.font.color.rgb = COLOR_TEAL

    f_left = slide.shapes.add_textbox(Inches(0.65), Inches(7.10), Inches(8.5), Inches(0.28))
    tf_fl = f_left.text_frame
    tf_fl.margin_left = tf_fl.margin_top = tf_fl.margin_right = tf_fl.margin_bottom = 0
    p_fl = tf_fl.paragraphs[0]
    p_fl.text = "Tópicos Avançados em Inteligência Artificial (TAIA) • Entrega Final — Coorte SINAN Pulmonar (2014–2024)"
    p_fl.font.name = FONT_MAIN
    p_fl.font.size = Pt(8.5)
    p_fl.font.color.rgb = COLOR_MUTED

    f_right = slide.shapes.add_textbox(Inches(10.6), Inches(7.10), Inches(2.1), Inches(0.28))
    tf_fr = f_right.text_frame
    tf_fr.margin_left = tf_fr.margin_top = tf_fr.margin_right = tf_fr.margin_bottom = 0
    p_fr = tf_fr.paragraphs[0]
    p_fr.text = f"Slide {slide_num} de {TOTAL_SLIDES}"
    p_fr.alignment = PP_ALIGN.RIGHT
    p_fr.font.name = FONT_MAIN
    p_fr.font.size = Pt(8.5)
    p_fr.font.bold = True
    p_fr.font.color.rgb = COLOR_MUTED


def add_card(slide, left, top, width, height, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    card.line.color.rgb = border_color
    card.line.width = Pt(1.2)
    return card


def add_card_text(slide, left, top, width, height, title, bullets, title_color=COLOR_CYAN, font_size=10.5):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.14)
    tf.margin_right = Inches(0.14)
    tf.margin_top = Inches(0.10)
    tf.margin_bottom = Inches(0.10)

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.name = FONT_HEADING
    p0.font.size = Pt(12)
    p0.font.bold = True
    p0.font.color.rgb = title_color
    p0.space_after = Pt(6)

    for b_title, b_body in bullets:
        p = tf.add_paragraph()
        p.space_after = Pt(5)
        if b_title:
            r1 = p.add_run()
            r1.text = f"• {b_title}: "
            r1.font.name = FONT_MAIN
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = COLOR_WHITE
            r2 = p.add_run()
            r2.text = b_body
            r2.font.name = FONT_MAIN
            r2.font.size = Pt(font_size)
            r2.font.color.rgb = COLOR_MUTED
        else:
            r1 = p.add_run()
            r1.text = f"• {b_body}"
            r1.font.name = FONT_MAIN
            r1.font.size = Pt(font_size)
            r1.font.color.rgb = COLOR_WHITE
    return tb


def format_cell(cell, text, font_size=9.5, bold=False, color=COLOR_WHITE, bg_color=None, align=PP_ALIGN.CENTER):
    if bg_color:
        cell.fill.solid()
        cell.fill.fore_color.rgb = bg_color
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf = cell.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.text = str(text)
    p.alignment = align
    p.font.name = FONT_MAIN
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color


def create_table(slide, left, top, width, height, headers, rows, col_widths=None, header_bg=COLOR_HEADER_BG, highlight_rows=None, font_size=9.0):
    highlight_rows = highlight_rows or set()
    table_shape = slide.shapes.add_table(len(rows) + 1, len(headers), left, top, width, height)
    table = table_shape.table

    if col_widths:
        for i, w in enumerate(col_widths):
            table.columns[i].width = w

    for c_idx, h_text in enumerate(headers):
        format_cell(table.cell(0, c_idx), h_text, font_size=font_size, bold=True, color=COLOR_WHITE, bg_color=header_bg, align=PP_ALIGN.CENTER)

    for r_idx, row in enumerate(rows):
        is_hl = r_idx in highlight_rows
        row_bg = COLOR_HIGHLIGHT_ROW if is_hl else (COLOR_CARD_BG if r_idx % 2 == 0 else COLOR_CARD_ALT)
        txt_color = COLOR_WHITE
        for c_idx, val in enumerate(row):
            align = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER
            format_cell(
                table.cell(r_idx + 1, c_idx),
                val,
                font_size=font_size,
                bold=(is_hl or c_idx == 0),
                color=(COLOR_EMERALD if (is_hl and c_idx == 0) else txt_color),
                bg_color=row_bg,
                align=align
            )
    return table_shape


def set_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def main():
    prs = create_deck()
    roteiro_sections = []

    def register_slide(slide, num, speaker, time_window, title, script):
        notes = f"[{speaker} | {time_window}] {title}\n\n{script}"
        set_notes(slide, notes)
        roteiro_sections.append((num, speaker, time_window, title, script))

    # =========================================================================
    # SLIDE 1: CAPA
    # =========================================================================
    s1 = add_blank_slide(prs)
    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.1), Inches(4.6), Inches(0.45))
    badge.fill.solid()
    badge.fill.fore_color.rgb = COLOR_CARD_BG
    badge.line.color.rgb = COLOR_CYAN
    p_b = badge.text_frame.paragraphs[0]
    p_b.text = "ENTREGA FINAL • MODELAGEM BASEADA EM ÁRVORES"
    p_b.alignment = PP_ALIGN.CENTER
    p_b.font.name = FONT_HEADING
    p_b.font.size = Pt(10.5)
    p_b.font.bold = True
    p_b.font.color.rgb = COLOR_CYAN

    tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.6), Inches(2.1))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p_t = tf1.paragraphs[0]
    p_t.text = "Busca em Grade e Comparação de Modelos Baseados em Árvores para Triagem de Óbito por Tuberculose Pulmonar"
    p_t.font.name = FONT_HEADING
    p_t.font.size = Pt(30)
    p_t.font.bold = True
    p_t.font.color.rgb = COLOR_WHITE
    p_t.space_after = Pt(12)

    p_sub = tf1.add_paragraph()
    p_sub.text = "Decision Tree, Random Forest e XGBoost com Validação Cruzada Estratificada e Balanceamento Intra-Dobra (SINAN 2014–2024)"
    p_sub.font.name = FONT_MAIN
    p_sub.font.size = Pt(15)
    p_sub.font.color.rgb = COLOR_TEAL

    kpis_s1 = [
        ("599.318", "Pacientes na Coorte Limpa", COLOR_CYAN),
        ("22 Atributos", "Preditores no Diagnóstico", COLOR_TEAL),
        ("4 Modelos", "Avaliados no Teste Isolado", COLOR_AMBER),
        ("77,46%", "Sensibilidade (Random Forest)", COLOR_EMERALD),
    ]
    for idx, (big, desc, col) in enumerate(kpis_s1):
        left = Inches(0.8 + idx * 2.95)
        add_card(s1, left, Inches(4.25), Inches(2.75), Inches(1.35), border_color=col)
        tbk = s1.shapes.add_textbox(left, Inches(4.40), Inches(2.75), Inches(1.1))
        tfk = tbk.text_frame
        pk1 = tfk.paragraphs[0]
        pk1.text = big
        pk1.alignment = PP_ALIGN.CENTER
        pk1.font.name = FONT_HEADING
        pk1.font.size = Pt(22)
        pk1.font.bold = True
        pk1.font.color.rgb = col
        pk2 = tfk.add_paragraph()
        pk2.text = desc
        pk2.alignment = PP_ALIGN.CENTER
        pk2.font.name = FONT_MAIN
        pk2.font.size = Pt(10.5)
        pk2.font.color.rgb = COLOR_WHITE

    add_card(s1, Inches(0.8), Inches(5.95), Inches(11.65), Inches(0.95))
    tbf = s1.shapes.add_textbox(Inches(1.0), Inches(6.10), Inches(11.2), Inches(0.7))
    pf = tbf.text_frame.paragraphs[0]
    pf.text = "Equipe: Kevin Luís Alves de Lima  &  Lázaro Felipe da Rocha Santos   |   Disciplina: Tópicos Avançados em IA   |   Dezembro de 2026"
    pf.alignment = PP_ALIGN.CENTER
    pf.font.name = FONT_HEADING
    pf.font.size = Pt(12)
    pf.font.bold = True
    pf.font.color.rgb = COLOR_WHITE

    register_slide(
        s1, 1, "Kevin Lima", "00:00 – 00:45 (45s)",
        "Capa e Contextualização do Entregável Final",
        "Bom dia a todos! Eu sou o Kevin Lima e, junto com o Lázaro Santos, vou apresentar os resultados finais da nossa modelagem preditiva para triagem de risco de óbito por tuberculose pulmonar no SINAN (2014 a 2024). Partindo dos 599.318 pacientes e 22 atributos selecionados no pré-processamento, cobriremos a Atividade 5 de Grid Search com Árvore de Decisão e a Atividade Final comparando Decision Tree, Random Forest e XGBoost focados em sensibilidade."
    )

    # =========================================================================
    # SLIDE 2: PROTOCOLO EXPERIMENTAL E PIPELINE SEM VAZAMENTO
    # =========================================================================
    s2 = add_blank_slide(prs)
    add_header(
        s2, "PROTOCOLO METODOLÓGICO (ATIVIDADE 5 E FINAL)",
        "Partições Originais e Balanceamento Dentro de Cada Dobra",
        "Prevenção rigorosa de data leakage com imblearn.pipeline.Pipeline e semente fixa (random_state = 42)",
        "Kevin Lima", 2, "00:45 – 01:45"
    )

    add_card(s2, Inches(0.65), Inches(1.60), Inches(5.85), Inches(5.25), border_color=COLOR_CYAN)
    add_card_text(
        s2, Inches(0.75), Inches(1.70), Inches(5.65), Inches(5.05),
        "1. Base Herdada da Atividade 4 (Sem Balancear Antes)",
        [
            ("Treino Original (80%)", "479.454 registros — 455.019 Curas (94,90%) e 24.435 Óbitos por TB (5,10%)."),
            ("Teste Isolado (20%)", "119.864 registros — 113.755 Curas (94,90%) e 6.109 Óbitos por TB (5,10%)."),
            ("Não usamos X_train_bal", "Balancear antes da validação cruzada distorceria a dobra de validação para 50%/50% e vazaria estatísticas."),
            ("22 Preditores de Entrada", "Faixa etária legal, unidade notificadora, HIV/AIDS, escolaridade, comorbidades e vulnerabilidades no diagnóstico."),
            ("Reprodutibilidade Total", "Mesma semente (random_state = 42) no StratifiedKFold, no RandomUnderSampler e em todos os modelos.")
        ],
        title_color=COLOR_CYAN, font_size=10.5
    )

    add_card(s2, Inches(6.75), Inches(1.60), Inches(5.93), Inches(5.25), border_color=COLOR_TEAL)
    add_card_text(
        s2, Inches(6.85), Inches(1.70), Inches(5.73), Inches(5.05),
        "2. Fluxo em Cada Dobra (StratifiedKFold, k = 5)",
        [
            ("Etapa 1 — Imputação Intra-Dobra", "Mediana de NU_COMU_EX calculada apenas nas 4 dobras de treino de cada rodada."),
            ("Etapa 2 — One-Hot Encoding", "Codificação das 21 variáveis categóricas ajustada só nas dobras de treino (handle_unknown='ignore')."),
            ("Etapa 3 — RandomUnderSampler (1:1)", "Atua exclusivamente no .fit(): iguala Curas aos Óbitos (~19.548 de cada classe) nas 4 dobras de treino."),
            ("Etapa 4 — Validação Realista", "A 5ª dobra (validação) NÃO passa pelo undersampling, mantendo a prevalência epidemiológica real de 5,10%."),
            ("Etapa 5 — Retreino e Teste Único", "Melhor configuração é retreinada em todo o treino e avaliada uma única vez no teste isolado (5,10%).")
        ],
        title_color=COLOR_TEAL, font_size=10.5
    )

    register_slide(
        s2, 2, "Kevin Lima", "00:45 – 01:45 (1m00s)",
        "Protocolo Experimental e Balanceamento Intra-Dobra",
        "Seguindo a orientação das atividades, descartamos o treino pré-balanceado da Atividade 4 e voltamos ao treino original com 479.454 registros e 5,10% de óbitos, mantendo o teste de 119.864 casos 100% isolado. Construímos um Pipeline do imbalanced-learn com validação cruzada estratificada de 5 dobras e random_state=42 em tudo. Dentro de cada rodada, a mediana de contatos examinados, o One-Hot Encoding e o Random Undersampling 1:1 são aplicados somente nas 4 dobras de treinamento, enquanto a dobra de validação e o conjunto de teste permanecem na proporção real de 5,10% de óbitos."
    )

    # =========================================================================
    # SLIDE 3: ATIVIDADE 5 — BUSCA EM GRADE E TOP 5 COMBINAÇÕES
    # =========================================================================
    s3 = add_blank_slide(prs)
    add_header(
        s3, "ATIVIDADE 5 • BUSCA EM GRADE NA ÁRVORE DE DECISÃO",
        "Por que Não Usar Acurácia Comum e Top 5 Combinações",
        "Grade de 24 configurações (6 valores de max_depth × 4 valores de min_samples_leaf = 120 treinamentos)",
        "Kevin Lima", 3, "01:45 – 02:45"
    )

    add_card(s3, Inches(0.65), Inches(1.60), Inches(12.03), Inches(1.45), border_color=COLOR_AMBER)
    add_card_text(
        s3, Inches(0.75), Inches(1.65), Inches(11.83), Inches(1.35),
        "Por que a Acurácia Comum Engana? → Escolha pela Acurácia Balanceada na Atividade 5",
        [
            ("Armadilha da Classe Rara (5,10% de Óbitos)", "Um classificador trivial que previsse 'Cura' para 100% dos pacientes teria 94,90% de acurácia comum, mas 0% de sensibilidade (erraria todos os óbitos)."),
            ("Critério Adotado na Atividade 5", "Acurácia Balanceada = média entre Sensibilidade e Especificidade. Vencedora: max_depth = 12 e min_samples_leaf = 50 (74,44% ± 0,12%).")
        ],
        title_color=COLOR_AMBER, font_size=10.0
    )

    top5_headers = ["Pos.", "max_depth", "min_samples_leaf", "Sensibilidade", "Especificidade", "Precisão", "F1", "Acur. Balanceada", "Desvio"]
    top5_rows = [
        ("1º (Melhor)", "12", "50", "74,49%", "74,38%", "13,51%", "0,2287", "74,44%", "± 0,12%"),
        ("2º", "sem limite", "50", "74,55%", "74,26%", "13,46%", "0,2281", "74,41%", "± 0,20%"),
        ("3º", "10", "50", "74,57%", "73,94%", "13,35%", "0,2263", "74,26%", "± 0,30%"),
        ("4º", "10", "200", "75,15%", "73,16%", "13,08%", "0,2228", "74,16%", "± 0,45%"),
        ("5º", "sem limite", "200", "75,39%", "72,91%", "13,00%", "0,2218", "74,15%", "± 0,41%"),
        ("24º (Padrão)", "sem limite", "1", "67,33%", "69,03%", "10,45%", "0,1810", "68,18%", "± 0,29%"),
    ]
    create_table(
        s3, Inches(0.65), Inches(3.25), Inches(12.03), Inches(3.55),
        top5_headers, top5_rows,
        col_widths=[Inches(1.35), Inches(1.35), Inches(1.55), Inches(1.35), Inches(1.38), Inches(1.15), Inches(1.10), Inches(1.60), Inches(1.20)],
        highlight_rows={0}, font_size=9.5
    )

    register_slide(
        s3, 3, "Kevin Lima", "01:45 – 02:45 (1m00s)",
        "Atividade 5: Critério de Busca e Top 5 Combinações",
        "Na Atividade 5 não usamos a acurácia comum porque, com 94,9% de curas, prever cura para todos daria quase 95% de acerto sem detectar nenhum óbito. Usamos a acurácia balanceada e testamos 24 combinações variando max_depth em 6 níveis e min_samples_leaf em 4 níveis. Na tabela vemos as 5 melhores combinações comparadas à árvore padrão, que ficou em último lugar (24º) com 68,18% por sobreajuste. A melhor árvore foi max_depth=12 com min_samples_leaf=50, atingindo 74,44% de acurácia balanceada."
    )

    # =========================================================================
    # SLIDE 4: ATIVIDADE 5 — VALIDAÇÃO E TESTE + MATRIZ DE CONFUSÃO
    # =========================================================================
    s4 = add_blank_slide(prs)
    add_header(
        s4, "ATIVIDADE 5 • COMPARAÇÃO COMPLETA E AVALIAÇÃO NO TESTE",
        "Árvore Padrão vs. Melhor Árvore (Validação e Teste)",
        "Regularização capturou +359 óbitos reais e eliminou 8.000 falsos alarmes no conjunto de teste (N = 119.864)",
        "Kevin Lima", 4, "02:45 – 03:45"
    )

    comp5_headers = ["Métrica", "Padrão (Val.)", "Melhor (Val.)", "Padrão (Teste)", "Melhor (Teste)", "Ganho Teste"]
    comp5_rows = [
        ("Sensibilidade", "67,33%", "74,49%", "67,26%", "73,14%", "+5,88 p.p."),
        ("Especificidade", "69,03%", "74,38%", "69,30%", "76,33%", "+7,03 p.p."),
        ("Precisão", "10,45%", "13,51%", "10,53%", "14,23%", "+3,71 p.p."),
        ("F1-Score", "0,1810", "0,2287", "0,1821", "0,2383", "+0,0562"),
        ("Acur. Balanceada", "68,18%", "74,44%", "68,28%", "74,74%", "+6,45 p.p."),
    ]
    create_table(
        s4, Inches(0.65), Inches(1.65), Inches(7.25), Inches(2.90),
        comp5_headers, comp5_rows,
        col_widths=[Inches(1.55), Inches(1.12), Inches(1.15), Inches(1.15), Inches(1.18), Inches(1.10)],
        highlight_rows={0, 4}, font_size=9.2
    )

    add_card(s4, Inches(0.65), Inches(4.75), Inches(7.25), Inches(2.10), border_color=COLOR_EMERALD)
    add_card_text(
        s4, Inches(0.75), Inches(4.82), Inches(7.05), Inches(1.95),
        "Leitura Clínica no Conjunto de Teste (113.755 Curas e 6.109 Óbitos)",
        [
            ("Melhor Árvore (12, 50)", "VP = 4.468 óbitos detectados | FN = 1.641 perdidos | FP = 26.921 | VN = 86.834 curas."),
            ("Árvore Padrão (None, 1)", "VP = 4.109 óbitos detectados | FN = 2.000 perdidos | FP = 34.921 | VN = 78.834 curas."),
            ("Efeito da Poda", "Ganho simultâneo de +359 vidas em risco identificadas e redução exata de 8.000 falsos positivos.")
        ],
        title_color=COLOR_EMERALD, font_size=9.8
    )

    add_card(s4, Inches(8.10), Inches(1.65), Inches(4.58), Inches(5.20), bg_color=RGBColor(255, 255, 255), border_color=COLOR_CYAN)
    if os.path.exists(CM_ATIV5_PATH):
        s4.shapes.add_picture(CM_ATIV5_PATH, Inches(8.22), Inches(2.28), width=Inches(4.34))

    register_slide(
        s4, 4, "Kevin Lima", "02:45 – 03:45 (1m00s)",
        "Atividade 5: Comparação na Validação e no Teste + Matriz de Confusão",
        "Aqui apresentamos a tabela completa comparando a árvore padrão com a melhor árvore na validação e no teste, ao lado da matriz de confusão da melhor árvore no teste. Reparem como os números da validação se confirmam no teste sem sobreajuste: a acurácia balanceada subiu de 68,28% na árvore padrão para 74,74% na melhor árvore. Na prática, no conjunto de teste, limitar a profundidade em 12 e exigir 50 casos por folha permitiu identificar 4.468 óbitos — 359 óbitos a mais que a árvore padrão — além de eliminar exatos 8.000 falsos alarmes."
    )

    # =========================================================================
    # SLIDE 5: ATIVIDADE FINAL — CONFIGURAÇÃO DOS 3 MODELOS (SENSIBILIDADE)
    # =========================================================================
    s5 = add_blank_slide(prs)
    add_header(
        s5, "ATIVIDADE FINAL • TRÊS FAMÍLIAS DE ÁRVORES FOCADAS EM SAÚDE",
        "Busca em Grade com Decision Tree, Random Forest e XGBoost",
        "Novo critério de seleção: Maior Sensibilidade na validação cruzada para maximizar a detecção de óbitos",
        "Kevin Lima", 5, "03:45 – 04:40"
    )

    grid_headers = ["Modelo Baseado em Árvore", "Hiperparâmetros e Valores Testados (≥ 2 parâmetros, ≥ 3 valores)", "Combinações", "Treinos (×5 dobras)"]
    grid_rows = [
        ("Decision Tree\n(Árvore Única CART)", "max_depth: [4, 6, 8, 10, 12, None] (6 valores)\nmin_samples_leaf: [1, 50, 200, 500] (4 valores)", "24", "120"),
        ("Random Forest\n(Comitê Bagging)", "n_estimators: [100, 200, 300] (3 valores)\nmax_depth: [6, 12, None] (3) | min_samples_leaf: [1, 50, 200] (3)", "27", "135"),
        ("XGBoost\n(Gradient Boosting)", "n_estimators: [100, 200, 300] (3 valores)\nmax_depth: [3, 5, 7] (3) | learning_rate: [0,01; 0,05; 0,10] (3)", "27", "135"),
    ]
    create_table(
        s5, Inches(0.65), Inches(1.65), Inches(12.03), Inches(2.85),
        grid_headers, grid_rows,
        col_widths=[Inches(2.50), Inches(6.33), Inches(1.55), Inches(1.65)],
        header_bg=COLOR_HEADER_TEAL, font_size=9.8
    )

    add_card(s5, Inches(0.65), Inches(4.75), Inches(12.03), Inches(2.10), border_color=COLOR_CYAN)
    add_card_text(
        s5, Inches(0.75), Inches(4.83), Inches(11.83), Inches(1.95),
        "Cuidados Técnicos Garantidos na Execução",
        [
            ("Seleção por Sensibilidade (refit='sensibilidade')", "Em triagem médica, perder um paciente que vai a óbito (Falso Negativo) é o erro mais grave; monitoramos a especificidade para evitar modelos degenerados."),
            ("Mesma Semente e Mesmo Pipeline", "random_state = 42 fixado nos três classificadores, nas 5 dobras (cv) e no RandomUnderSampler intra-dobra."),
            ("Tratamento de Esparsidade no XGBoost", "Conversão densa pós-OneHotEncoder no pipeline do XGBoost para distinguir zeros binários reais de valores ausentes. Passo agora a palavra ao Lázaro.")
        ],
        title_color=COLOR_CYAN, font_size=9.8
    )

    register_slide(
        s5, 5, "Kevin Lima", "03:45 – 04:40 (55s)",
        "Atividade Final: Espaço de Busca dos Três Modelos",
        "Na Atividade Final, ampliamos o experimento para três arquiteturas baseadas em árvores: Decision Tree com 24 combinações, Random Forest com 27 combinações e XGBoost com uma grade enxuta de 27 combinações, totalizando 390 treinamentos nas 5 dobras. Como trabalhamos com triagem em saúde pública, mudamos o critério do GridSearchCV para refit='sensibilidade', mantendo exatamente o mesmo treino, teste, balanceamento intra-dobra e semente 42. Passo agora a palavra ao Lázaro para apresentar os resultados e a nossa escolha prática."
    )

    # =========================================================================
    # SLIDE 6: RESULTADOS NA VALIDAÇÃO CRUZADA (DEFINIÇÃO DO ESCOLHIDO)
    # =========================================================================
    s6 = add_blank_slide(prs)
    add_header(
        s6, "ATIVIDADE FINAL • SELEÇÃO NA VALIDAÇÃO CRUZADA (5 DOBRAS)",
        "Melhor Configuração de Cada Modelo Antes de Olhar o Teste",
        "Princípio fundamental: a validação cruzada escolhe o modelo vencedor; o teste apenas avalia",
        "Lázaro Santos", 6, "04:40 – 05:40"
    )

    cv_headers = ["Modelo", "Melhores Hiperparâmetros (CV)", "Sensibilidade (CV)", "Especificidade", "Precisão", "F1", "AUC", "Acurácia"]
    cv_rows = [
        ("1º Random Forest\n(Escolhido)", "n_estimators=100, max_depth=None,\nmin_samples_leaf=50", "77,49% (±0,56%)", "73,35%", "13,51%", "0,2300", "0,8352", "73,56%"),
        ("2º XGBoost", "n_estimators=300, max_depth=5,\nlearning_rate=0,10", "76,94% (±0,52%)", "76,76%", "15,09%", "0,2524", "0,8511", "76,77%"),
        ("3º Decision Tree", "max_depth=8,\nmin_samples_leaf=50", "75,80% (±1,26%)", "71,91%", "12,67%", "0,2171", "0,8132", "72,11%"),
    ]
    create_table(
        s6, Inches(0.65), Inches(1.65), Inches(12.03), Inches(2.75),
        cv_headers, cv_rows,
        col_widths=[Inches(1.85), Inches(3.05), Inches(1.68), Inches(1.25), Inches(1.05), Inches(0.95), Inches(1.05), Inches(1.15)],
        highlight_rows={0}, font_size=9.3
    )

    add_card(s6, Inches(0.65), Inches(4.65), Inches(12.03), Inches(2.20), border_color=COLOR_EMERALD)
    add_card_text(
        s6, Inches(0.75), Inches(4.73), Inches(11.83), Inches(2.05),
        "Análise da Validação Cruzada",
        [
            ("Vencedor em Sensibilidade: Random Forest (77,49%)", "Atingiu a maior sensibilidade média nas 5 dobras sem sacrificar a especificidade (73,35% > limiar de segurança de 50%)."),
            ("Estabilidade dos Comitês vs. Árvore Única", "O desvio-padrão entre dobras da Decision Tree (±1,26%) foi mais que o dobro do Random Forest (±0,56%) e do XGBoost (±0,52%)."),
            ("Competitividade do XGBoost", "Ficou a apenas 0,55 p.p. em sensibilidade na validação cruzada (76,94%), liderando especificidade (76,76%) e AUC (0,8511).")
        ],
        title_color=COLOR_EMERALD, font_size=10.0
    )

    register_slide(
        s6, 6, "Lázaro Santos", "04:40 – 05:40 (1m00s)",
        "Resultados na Validação Cruzada e Definição do Vencedor",
        "Obrigado, Kevin! Seguindo o protocolo sem vazamento, a escolha do modelo vencedor foi definida aqui na validação cruzada, antes de tocar no teste. O Random Forest com 100 árvores, sem limite de profundidade e mínimo de 50 casos por folha venceu com 77,49% de sensibilidade média e baixo desvio de 0,56%, mantendo 73,35% de especificidade. O XGBoost ficou muito próximo com 76,94% de sensibilidade e AUC de 0,8511, enquanto a Decision Tree única ficou em 75,80%, mas com o dobro de variância entre as dobras (1,26%)."
    )

    # =========================================================================
    # SLIDE 7: MATRIZES DE CONFUSÃO DOS 4 MODELOS NO TESTE
    # =========================================================================
    s7 = add_blank_slide(prs)
    add_header(
        s7, "ATIVIDADE FINAL • MATRIZES DE CONFUSÃO NO TESTE ISOLADO",
        "Desempenho Visual dos Quatro Modelos no Teste (N = 119.864)",
        "Avaliação única sobre 113.755 casos reais de Cura (94,90%) e 6.109 casos reais de Óbito por TB (5,10%)",
        "Lázaro Santos", 7, "05:40 – 06:55"
    )

    add_card(s7, Inches(0.65), Inches(1.58), Inches(6.55), Inches(5.32), bg_color=RGBColor(255, 255, 255), border_color=COLOR_CYAN)
    if os.path.exists(CM_4MOD_PATH):
        s7.shapes.add_picture(CM_4MOD_PATH, Inches(0.95), Inches(1.65), height=Inches(5.18))

    add_card(s7, Inches(7.40), Inches(1.58), Inches(5.28), Inches(5.32), border_color=COLOR_TEAL)
    add_card_text(
        s7, Inches(7.50), Inches(1.66), Inches(5.08), Inches(5.18),
        "O que Significa Cada Quadrante no Teste?",
        [
            ("Canto Inferior Direito — VP (Óbitos Capturados)", "Pacientes que morreram de TB e receberam alerta precoce no diagnóstico. Random Forest liderou com 4.732 óbitos capturados (contra 4.696 do XGBoost, 4.468 da Árvore Ativ. 5 e 4.416 da Decision Tree)."),
            ("Canto Inferior Esquerdo — FN (Óbitos Perdidos)", "Erro mais crítico em saúde: pacientes que foram a óbito sem alerta. Random Forest teve o menor erro: 1.377 (reduzindo 264 mortes não alertadas frente à Atividade 5)."),
            ("Canto Superior Direito — FP (Falsos Alarmes)", "Pacientes que se curaram mas receberam alerta preventivo: 25.779 no XGBoost vs. 29.583 no Random Forest."),
            ("Canto Superior Esquerdo — VN (Curas Poupadas)", "Curas corretamente classificadas como baixo risco: de 84.172 (RF) a 87.976 (XGBoost) entre 113.755 curas.")
        ],
        title_color=COLOR_TEAL, font_size=9.6
    )

    register_slide(
        s7, 7, "Lázaro Santos", "05:40 – 06:55 (1m15s)",
        "Matrizes de Confusão dos Quatro Modelos no Conjunto de Teste",
        "Neste slide vemos as quatro matrizes de confusão avaliadas uma única vez nos 119.864 pacientes do teste: a árvore da Atividade 5, a Decision Tree por sensibilidade, o Random Forest e o XGBoost. A primeira linha de cada matriz soma as 113.755 curas reais, divididas em Verdadeiros Negativos à esquerda e Falsos Positivos à direita. A segunda linha soma os 6.109 óbitos reais, divididos em Falsos Negativos à esquerda e Verdadeiros Positivos à direita. O Random Forest capturou o maior número absoluto de óbitos: 4.732 Verdadeiros Positivos e apenas 1.377 Falsos Negativos — 264 óbitos detectados a mais que a árvore da Atividade 5 e 36 a mais que o XGBoost."
    )

    # =========================================================================
    # SLIDE 8: TABELA COMPLETA DE MÉTRICAS DOS 4 MODELOS NO TESTE
    # =========================================================================
    s8 = add_blank_slide(prs)
    add_header(
        s8, "ATIVIDADE FINAL • CONSOLIDAÇÃO QUANTITATIVA NO TESTE",
        "Comparação Completa das Seis Métricas no Conjunto de Teste",
        "Sensibilidade, Especificidade, Precisão, F1, AUC e Acurácia dos três modelos + Árvore da Atividade 5",
        "Lázaro Santos", 8, "06:55 – 08:05"
    )

    t4_headers = ["Modelo Avaliado no Teste", "VP", "FN", "FP", "VN", "Sensibil.", "Especific.", "Precisão", "F1", "AUC", "Acurácia"]
    t4_rows = [
        ("Random Forest (Sensib.)", "4.732", "1.377", "29.583", "84.172", "77,46%", "73,99%", "13,79%", "0,2341", "0,8378", "74,17%"),
        ("XGBoost (Sensib.)", "4.696", "1.413", "25.779", "87.976", "76,87%", "77,34%", "15,41%", "0,2567", "0,8519", "77,31%"),
        ("Árvore Ativ. 5 (Acur. Bal.)", "4.468", "1.641", "26.921", "86.834", "73,14%", "76,33%", "14,23%", "0,2383", "0,8228", "76,17%"),
        ("Decision Tree (Sensib.)", "4.416", "1.693", "27.676", "86.079", "72,29%", "75,67%", "13,76%", "0,2312", "0,8135", "75,50%"),
    ]
    create_table(
        s8, Inches(0.65), Inches(1.65), Inches(12.03), Inches(2.65),
        t4_headers, t4_rows,
        col_widths=[Inches(2.38), Inches(0.82), Inches(0.82), Inches(0.95), Inches(0.95), Inches(1.05), Inches(1.05), Inches(1.00), Inches(0.95), Inches(1.00), Inches(1.06)],
        highlight_rows={0}, font_size=9.0
    )

    add_card(s8, Inches(0.65), Inches(4.55), Inches(12.03), Inches(2.30), border_color=COLOR_CYAN)
    add_card_text(
        s8, Inches(0.75), Inches(4.63), Inches(11.83), Inches(2.15),
        "Principais Achados da Tabela Comparativa",
        [
            ("1. Confirmação do Random Forest em Sensibilidade", "Manteve 77,46% no teste (praticamente idêntico aos 77,49% da validação cruzada), provando ausência total de sobreajuste."),
            ("2. Por que a Decision Tree (max_depth=8) caiu no teste?", "Caiu de 75,80% (CV) para 72,29% (Teste), ficando abaixo até da Árvore da Atividade 5 (73,14%), devido à alta variância de árvores individuais."),
            ("3. Trade-off claro entre os Ensembles (RF vs. XGBoost)", "Random Forest entrega a maior sensibilidade (+0,59 p.p. / +36 óbitos); XGBoost entrega a maior AUC (0,8519), F1 (0,2567), Precisão (15,41%) e -3.804 falsos alarmes.")
        ],
        title_color=COLOR_CYAN, font_size=9.8
    )

    register_slide(
        s8, 8, "Lázaro Santos", "06:55 – 08:05 (1m10s)",
        "Tabela Completa das Seis Métricas no Conjunto de Teste",
        "Consolidando todas as métricas exigidas no teste: o Random Forest confirmou o primeiro lugar em Sensibilidade com 77,46%, praticamente cravando os 77,49% da validação cruzada, com AUC de 0,8378 e Especificidade de 73,99%. Um achado interessante é que a Decision Tree única escolhida por sensibilidade caiu de 75,80% na validação para 72,29% no teste, ficando abaixo até da árvore da Atividade 5 (73,14%), o que comprova como árvores isoladas sofrem maior variância que os comitês. Já o XGBoost alcançou 76,87% de sensibilidade e liderou Especificidade (77,34%), Precisão (15,41%), F1 (0,2567), Acurácia (77,31%) e AUC (0,8519)."
    )

    # =========================================================================
    # SLIDE 9: QUAL MODELO ESCOLHERÍAMOS NA PRÁTICA E POR QUÊ?
    # =========================================================================
    s9 = add_blank_slide(prs)
    add_header(
        s9, "DECISÃO CLÍNICA E IMPLANTAÇÃO PRÁTICA NO SUS",
        "Qual Modelo Escolheríamos na Prática e Por Quê?",
        "Modelo Recomendado: Random Forest (n_estimators = 100, max_depth = None, min_samples_leaf = 50)",
        "Lázaro Santos", 9, "08:05 – 09:15"
    )

    add_card(s9, Inches(0.65), Inches(1.60), Inches(7.35), Inches(5.25), border_color=COLOR_EMERALD)
    add_card_text(
        s9, Inches(0.75), Inches(1.68), Inches(7.15), Inches(5.10),
        "Por que Escolhemos o Random Forest para Triagem no SUS?",
        [
            ("1. Maior Sensibilidade na Validação e no Teste (77,46%)", "Cumpriu rigorosamente a meta clínica de detectar o maior número de óbitos por TB (4.732 de 6.109), salvando potencialmente +36 pacientes do submonitoramento frente ao XGBoost e +264 frente à Atividade 5."),
            ("2. Assimetria Grave dos Custos de Erro em Saúde Pública", "Na admissão da TB, o alerta não gera cirurgia nem suspensão de fármacos: gera cuidado intensivo (Tratamento Diretamente Observado - TDO, retorno precoce e suporte social). Deixar escapar um óbito (FN = 1.377) é incomparavelmente pior que acompanhar mais de perto quem irá se curar (FP)."),
            ("3. Generalização Sólida e Discriminação Elevada", "Variação quase nula entre validação (77,49%) e teste (77,46%), especificidade preservada em 73,99% e AUC robusta de 0,8378.")
        ],
        title_color=COLOR_EMERALD, font_size=10.0
    )

    add_card(s9, Inches(8.20), Inches(1.60), Inches(4.48), Inches(5.25), border_color=COLOR_AMBER)
    add_card_text(
        s9, Inches(8.30), Inches(1.68), Inches(4.28), Inches(5.10),
        "Visão Crítica: Papel do XGBoost",
        [
            ("Proximidade Técnica", "Na validação cruzada, a diferença de sensibilidade (0,55 p.p.) ficou dentro de 1 desvio-padrão (0,56 p.p.)."),
            ("Menor Sobrecarga Operacional", "No teste, o XGBoost emitiu 3.804 falsos alarmes a menos (25.779 vs. 29.583) e obteve a maior AUC (0,8519)."),
            ("Nossa Posição Prática", "Em municípios com equipes muito restritas, o XGBoost seria ótima alternativa; porém, priorizando a captura máxima de vidas em risco, defendemos o Random Forest.")
        ],
        title_color=COLOR_AMBER, font_size=9.8
    )

    register_slide(
        s9, 9, "Lázaro Santos", "08:05 – 09:15 (1m10s)",
        "Decisão Prática: Por que Escolhemos o Random Forest",
        "Qual modelo escolheríamos para usar na prática no SUS e por quê? Escolhemos o Random Forest. Primeiro, porque ele venceu o critério definido antes do teste — maior sensibilidade na validação cruzada — e confirmou essa liderança no teste com 77,46%, detectando 4.732 óbitos. Segundo, pela assimetria de custos na atenção básica: um Falso Negativo significa perder a chance de intervir num paciente que vai morrer de tuberculose, enquanto um Falso Positivo significa apenas incluir um paciente que vai se curar no Tratamento Diretamente Observado e em consultas mais frequentes, uma ação protetiva e sem dano. Reconhecemos que, em municípios com equipes muito sobrecarregadas, o XGBoost seria uma excelente alternativa por gerar 3.804 alertas a menos com AUC de 0,8519; mas, priorizando a maior sensibilidade e proteção à vida, nossa escolha prática é o Random Forest."
    )

    # =========================================================================
    # SLIDE 10: SÍNTESE FINAL DO PROJETO E ENCERRAMENTO
    # =========================================================================
    s10 = add_blank_slide(prs)
    add_header(
        s10, "CONCLUSÃO DA DISCIPLINA • JORNADA COMPLETA",
        "Da Base Bruta do SINAN à Triagem Preditiva de Risco no Diagnóstico",
        "Síntese da evolução metodológica ao longo das Atividades 1 a Final",
        "Lázaro & Kevin", 10, "09:15 – 09:50"
    )

    steps_summary = [
        ("Atividades 1 a 3", "884.221 → 603.413 linhas\n108 → 26 colunas", "Auditoria de faltantes, remoção de vazamentos temporais, decodificação da idade e unificação do rótulo 'Faltante'.", COLOR_CYAN),
        ("Atividade 4", "599.318 casos válidos\nTop 22 preditores", "Expurgo de 4.095 casos Pós-Óbito (leakage), faixas etárias legais, split 80/20 estratificado e seleção univariada no treino.", COLOR_TEAL),
        ("Atividade 5", "Grid Search CART\nAcur. Bal.: 74,74%", "Balanceamento 1:1 dentro de cada dobra (imblearn). Poda (12, 50) gerou +359 óbitos detectados e -8.000 falsos alarmes vs. padrão.", COLOR_AMBER),
        ("Atividade Final", "Random Forest Vencedor\nSensibilidade: 77,46%", "Comparação de 3 famílias de árvores focada em sensibilidade: 4.732 de 6.109 óbitos detectados na entrada diagnóstica (AUC 0,8378).", COLOR_EMERALD),
    ]
    for idx, (st_tag, st_big, st_txt, st_col) in enumerate(steps_summary):
        left = Inches(0.65 + idx * 3.05)
        add_card(s10, left, Inches(1.75), Inches(2.88), Inches(3.85), border_color=st_col)
        tb = s10.shapes.add_textbox(left + Inches(0.10), Inches(1.88), Inches(2.68), Inches(3.60))
        tf = tb.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        p1.text = st_tag.upper()
        p1.font.name = FONT_HEADING
        p1.font.size = Pt(10.5)
        p1.font.bold = True
        p1.font.color.rgb = st_col
        p1.space_after = Pt(8)

        p2 = tf.add_paragraph()
        p2.text = st_big
        p2.font.name = FONT_HEADING
        p2.font.size = Pt(14)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_WHITE
        p2.space_after = Pt(10)

        p3 = tf.add_paragraph()
        p3.text = st_txt
        p3.font.name = FONT_MAIN
        p3.font.size = Pt(10)
        p3.font.color.rgb = COLOR_MUTED

    add_card(s10, Inches(0.65), Inches(5.85), Inches(12.03), Inches(1.00), border_color=COLOR_CYAN)
    tbe = s10.shapes.add_textbox(Inches(0.85), Inches(6.02), Inches(11.63), Inches(0.70))
    pe = tbe.text_frame.paragraphs[0]
    pe.text = "Obrigado pela atenção! Estamos à disposição para perguntas.  •  Kevin Lima & Lázaro Santos"
    pe.alignment = PP_ALIGN.CENTER
    pe.font.name = FONT_HEADING
    pe.font.size = Pt(15)
    pe.font.bold = True
    pe.font.color.rgb = COLOR_WHITE

    register_slide(
        s10, 10, "Lázaro Santos & Kevin Lima", "09:15 – 09:50 (35s)",
        "Síntese da Jornada e Encerramento",
        "Para concluir dentro dos nossos 10 minutos: saímos de uma base bruta de 884 mil registros e 108 colunas, eliminamos todos os vazamentos temporais e casos pós-óbito, selecionamos 22 variáveis clínicas e sociais no diagnóstico, corrigimos o protocolo de balanceamento para atuar estritamente dentro de cada dobra da validação cruzada e chegamos ao Random Forest capaz de identificar 77,46% dos óbitos por tuberculose pulmonar logo na entrada do paciente no SUS. Muito obrigado pela atenção e ficamos à disposição para dúvidas!"
    )

    prs.save(OUTPUT_PPTX)
    print(f"Apresentação salva com sucesso: {OUTPUT_PPTX} ({len(prs.slides)} slides)")

    # Salvar também o roteiro de fala de 10 minutos em Markdown
    md_lines = [
        "# Roteiro de Apresentação Final (Máx. 10 Minutos) — Modelagem Baseada em Árvores (SINAN TB)\n",
        "**Arquivo de Slides**: `apresentacao_final_modelos_tb.pptx` (10 slides widescreen 16:9)  ",
        "**Duração Planejada**: ~09m50s (margem de segurança para o teto de 10 minutos)  ",
        "**Divisão Equilibrada**:",
        "- **Kevin Luís Alves de Lima**: Slides 1 a 5 (00:00 – 04:40 | Protocolo, Atividade 5 completa e configuração da Atividade Final)",
        "- **Lázaro Felipe da Rocha Santos**: Slides 6 a 10 (04:40 – 09:50 | Validação cruzada, 4 matrizes de confusão, métricas no teste e escolha do Random Forest)\n",
        "---\n"
    ]
    for num, speaker, time_window, title, script in roteiro_sections:
        md_lines.append(f"## Slide {num:02d} — {title}")
        md_lines.append(f"- **Apresentador**: {speaker}")
        md_lines.append(f"- **Tempo**: `{time_window}`")
        md_lines.append(f"- **Fala sugerida**:\n  > {script}\n")

    with open("roteiro_apresentacao_final_10min.md", "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))
    print("Roteiro salvo com sucesso: roteiro_apresentacao_final_10min.md")


if __name__ == "__main__":
    main()
