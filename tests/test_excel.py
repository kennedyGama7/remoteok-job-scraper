"""Testes da exportação para Excel (rode com: pytest)."""
from openpyxl import load_workbook

from src.excel import salvar_excel
from src.models import Vaga


def criar_vagas():
    return [
        Vaga("Python Developer", "Empresa A", "Remote", "https://remoteok.com/1", "Python, Django"),
        Vaga("Data Analyst", "Empresa B", "Worldwide", "https://remoteok.com/2", "Python, SQL"),
    ]


def test_cria_a_pasta_e_o_arquivo(tmp_path):
    pasta = tmp_path / "saida_que_nao_existe"

    caminho = salvar_excel(criar_vagas(), "Python", pasta=pasta)

    assert caminho.exists()
    assert caminho.name == "vagas_python.xlsx"


def test_planilha_tem_cabecalho_e_uma_linha_por_vaga(tmp_path):
    caminho = salvar_excel(criar_vagas(), "Python", pasta=tmp_path)

    aba = load_workbook(caminho)["Vagas"]
    linhas = list(aba.iter_rows(values_only=True))

    assert linhas[0] == ("Título", "Empresa", "Localização", "Link", "Tags")
    assert len(linhas) == 3  # cabeçalho + 2 vagas
    assert linhas[1][0] == "Python Developer"


def test_link_da_vaga_fica_clicavel(tmp_path):
    caminho = salvar_excel(criar_vagas(), "Python", pasta=tmp_path)

    aba = load_workbook(caminho)["Vagas"]

    assert aba.cell(row=2, column=4).hyperlink.target == "https://remoteok.com/1"
