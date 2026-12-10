# Catálogo das Variáveis do Modelo — Predição de Óbito por Tuberculose Pulmonar (SINAN 2014–2024)

**Coorte Final Limpa**: `599.318` pacientes (`479.454` no Treino | `119.864` no Teste)  
**Total de Variáveis no Modelo**: **22 Variáveis Preditoras** (21 categóricas + 1 numérica) + **1 Variável Alvo (`TARGET`)**

---

## 1. Variável Alvo (Target)

| Variável | Papel | Tipo | Origem | Codificação e Distribuição (Coorte Limpa) |
| :--- | :---: | :---: | :--- | :--- |
| **`TARGET`** | **Alvo** | Binária | Derivada de `SITUA_ENCE` | **`0` = Cura**: `568.774` casos (`94,90%`)<br>**`1` = Óbito por TB** *(classe positiva)*: `30.544` casos (`5,10%`) |

> **Observação**: A coluna original `SITUA_ENCE` foi removida dos preditores para evitar vazamento direto do desfecho, assim como os `4.095` registros de entrada `TRATAMENTO == 'Pós-óbito'` (`99,85%` de óbitos por causalidade reversa).

---

## 2. As 22 Variáveis Preditoras Selecionadas (Ordenadas por Associação no Treino)

Todas as variáveis abaixo estão disponíveis **no momento do diagnóstico** (sem vazamento temporal) e foram retidas na seleção univariada da Seção 10 (realizada estritamente no treino, `N = 479.454`).

| Posto | Variável | Significado | Tipo | Origem | Associação no Treino | Tratamento no Pipeline |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **1** | `TPUNINOT` | Tipo de Unidade Notificadora (perfil do estabelecimento de saúde) | Categórica | Original | $V = 0,2125$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **2** | `FAIXA_ETARIA` | Faixa Etária Oficial (`Jovens 0–19`, `Adultos 20–59`, `Idosos 60+`, `Faltante`) | Categórica | Derivada (`NU_IDADE_N`) | $V = 0,1417$ | Discretização legal (ECA / Estatuto do Idoso) + One-Hot |
| **3** | `AGRAVALCOO` | Agravo Associado: Alcoolismo | Categórica | Original | $V = 0,1056$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **4** | `CS_ESCOL_N` | Nível de Escolaridade | Categórica | Original | $V = 0,1012$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **5** | `HIV` | Resultado da Sorologia para HIV | Categórica | Original | $V = 0,0953$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **6** | `POP_RUA` | População em Situação de Rua | Categórica | Original | $V = 0,0847$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **7** | `TRATAMENTO` | Tipo de Ingresso (Caso Novo, Recidiva, Reingresso após Abandono, Transferência) | Categórica | Original | $V = 0,0756$ | Remoção de `'Pós-óbito'`; `'Não sabe'` → `'Faltante'` + One-Hot |
| **8** | `AGRAVOUTRA` | Presença de Outros Agravos Associados | Categórica | Original | $V = 0,0743$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **9** | `POP_LIBER` | População Privada de Liberdade | Categórica | Original | $V = 0,0710$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **10** | `AGRAVTABAC` | Agravo Associado: Tabagismo | Categórica | Original | $V = 0,0644$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **11** | `AGRAVDOENC` | Agravo Associado: Doença Mental | Categórica | Original | $V = 0,0608$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **12** | `AGRAVDIABE` | Agravo Associado: Diabetes Mellitus | Categórica | Original | $V = 0,0602$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **13** | `NU_COMU_EX` | Número de Contatos Examinados (busca ativa intradomiciliar) | **Numérica** | Original | $\|r\| = 0,0594$ | Sentinelas `99`/`999`/`>200` → `NaN`; imputação pela **mediana** intra-dobra (`1,0`) |
| **14** | `AGRAVDROGA` | Agravo Associado: Uso de Drogas Ilícitas | Categórica | Original | $V = 0,0502$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **15** | `SG_UF` | Unidade Federativa (UF) de Residência | Categórica | Original | $V = 0,0483$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **16** | `CRITERIO_LABORATORIAL` | Critério de Confirmação Diagnóstica (com vs. sem critério laboratorial) | Categórica | Original | $V = 0,0456$ | One-Hot Encoding (sem faltantes) |
| **17** | `RAIOX_TORA` | Resultado da Radiografia de Tórax no Diagnóstico | Categórica | Original | $V = 0,0414$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **18** | `ANO_DIAG` | Ano do Diagnóstico (`2014` a `2024`) | Categórica | Derivada (`DT_DIAG`) | $V = 0,0400$ | Extração do ano de `DT_DIAG` + One-Hot Encoding |
| **19** | `AGRAVAIDS` | Agravo Associado: AIDS | Categórica | Original | $V = 0,0340$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **20** | `REGIAO` | Macrorregião Geográfica de Residência | Categórica | Original | $V = 0,0339$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **21** | `CS_SEXO` | Sexo Biológico do Paciente | Categórica | Original | $V = 0,0325$ | Rótulo `'Faltante'` + One-Hot Encoding |
| **22** | `BENEF_GOV` | Beneficiário de Programa de Transferência de Renda do Governo | Categórica | Original | $V = 0,0325$ | Rótulo `'Faltante'` + One-Hot Encoding |

---

## 3. Agrupamento Temático das 22 Preditoras (Resumo para Apresentação)

* **Demográficas e Geográficas (5)**: `FAIXA_ETARIA`, `CS_SEXO`, `CS_ESCOL_N`, `SG_UF`, `REGIAO`.
* **Vulnerabilidade Social e Econômica (3)**: `POP_RUA`, `POP_LIBER`, `BENEF_GOV`.
* **Comorbidades e Hábitos de Risco (8)**: `HIV`, `AGRAVAIDS`, `AGRAVALCOO`, `AGRAVDIABE`, `AGRAVDOENC`, `AGRAVDROGA`, `AGRAVTABAC`, `AGRAVOUTRA`.
* **Diagnóstico, Histórico Clínico e Serviço de Saúde (6)**: `TPUNINOT`, `TRATAMENTO`, `RAIOX_TORA`, `CRITERIO_LABORATORIAL`, `NU_COMU_EX`, `ANO_DIAG`.

---

## 4. Variáveis Candidatas Descartadas na Seleção de Atributos (Seção 10)

Das `26` preditoras que chegaram à Atividade 4, `4` foram descartadas no corte Top 22 por apresentarem a menor força de associação univariada no treino:
* `BACILOSC_E` (Baciloscopia de escarro inicial — $V = 0,0308$)
* `POP_SAUDE` (Profissional de saúde — $V = 0,0263$)
* `POP_IMIG` (População imigrante — $V = 0,0201$)
* `CS_RACA` (Raça/cor autodeclarada — $V = 0,0189$)
