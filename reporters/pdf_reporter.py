"""Gera relatórios PDF com ReportLab + Jinja2."""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import pandas as pd
from datetime import datetime


def generate_pdf(data: pd.DataFrame, config: dict, output_path: str):
    doc = SimpleDocTemplate(output_path, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    # Título
    story.append(Paragraph(config.get("name", "Relatório"), styles["Title"]))
    story.append(Paragraph(f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}", styles["Normal"]))
    story.append(Spacer(1, 20))

    # KPIs
    if "kpis" in config.get("sections", [{}])[0].get("type", ""):
        for col in data.select_dtypes("number").columns[:4]:
            story.append(Paragraph(f"<b>{col}:</b> {data[col].sum():,.2f}", styles["Normal"]))

    # Tabela de dados
    if len(data) > 0:
        table_data = [list(data.columns)] + data.head(20).values.tolist()
        table = Table(table_data)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2E86AB")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F5F5")]),
        ]))
        story.append(table)

    doc.build(story)
    print(f"✅ PDF gerado: {output_path}")
