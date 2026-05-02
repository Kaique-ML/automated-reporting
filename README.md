# 📊 Automated Reporting System
> Pipeline de relatórios automáticos: coleta → processamento → PDF → envio por e-mail/Slack

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://python.org)
[![Airflow](https://img.shields.io/badge/Airflow-2.9-017CEE?logo=apacheairflow)](https://airflow.apache.org)
[![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker)](https://docker.com)

## 🎯 Sobre

Sistema que gera e distribui relatórios gerenciais **totalmente automatizados** — sem nenhuma intervenção humana. Coleta dados de múltiplas fontes, processa com pandas, gera PDFs formatados e envia por e-mail e Slack no horário configurado.

**Impacto:** Elimina 8h/semana de trabalho manual de geração de relatórios.

## 🛠️ Stack

| Componente | Tech |
|-----------|------|
| Orquestração | Apache Airflow 2.9 |
| Processamento | pandas + Polars |
| PDF | ReportLab + Jinja2 |
| Gráficos | Matplotlib + Plotly |
| Envio | smtplib + Slack API |

## 🚀 Rodando

```bash
git clone https://github.com/Kaique-ML/automated-reporting
cd automated-reporting

docker compose up --build
# Airflow: http://localhost:8080 (admin/admin)
```

## ⚙️ Configurando um Relatório

```yaml
# config/reports/vendas_diario.yaml
name: "Relatório Diário de Vendas"
schedule: "0 7 * * 1-5"
data_sources:
  - type: postgresql
    query: "SELECT * FROM vendas WHERE data = CURRENT_DATE - 1"
sections:
  - title: "Resumo Executivo"
    type: kpi_cards
distribution:
  email: ["gestor@empresa.com"]
  slack: "#relatorios-diarios"
```

---
**Gabriel Kaique Portel Silva** | [LinkedIn](https://linkedin.com/in/gabriel-kaique-881475284) | [GitHub](https://github.com/Kaique-ML)
