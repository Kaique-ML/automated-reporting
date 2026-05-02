"""DAG Airflow para relatório diário de vendas."""
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.email import EmailOperator

default_args = {
    "owner": "gabriel-kaique",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}


def collect_data(**kwargs):
    import pandas as pd
    import psycopg2
    # conn = psycopg2.connect(os.getenv("DATABASE_URL"))
    # df = pd.read_sql("SELECT * FROM vendas WHERE data = CURRENT_DATE - 1", conn)
    df = pd.DataFrame({"produto": ["A", "B"], "receita": [1000, 2000]})
    df.to_parquet("/tmp/vendas_ontem.parquet")
    return "/tmp/vendas_ontem.parquet"


def generate_report(**kwargs):
    import pandas as pd
    import yaml
    from reporters.pdf_reporter import generate_pdf

    df = pd.read_parquet("/tmp/vendas_ontem.parquet")
    with open("config/reports/vendas_diario.yaml") as f:
        config = yaml.safe_load(f)

    output = f"/tmp/relatorio_vendas_{datetime.now().strftime('%Y%m%d')}.pdf"
    generate_pdf(df, config, output)
    return output


with DAG(
    dag_id="relatorio_diario_vendas",
    default_args=default_args,
    schedule_interval="0 7 * * 1-5",
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=["reporting", "vendas"],
) as dag:

    t1 = PythonOperator(task_id="collect_data", python_callable=collect_data)
    t2 = PythonOperator(task_id="generate_report", python_callable=generate_report)

    t1 >> t2
