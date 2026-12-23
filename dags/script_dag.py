from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT_PATH = os.path.join(BASE_DIR, "scripts", "script.py")

default_args = {
	'owner': 'temin',
	'depends_on_past': False,
	'start_date': datetime(2020, 7, 15),
	'retries': 0 
}

dag = DAG('hello_dag',
	default_args=default_args,
	catchup=False,
	schedule='00 12 * * *')

t1 = BashOperator(
	task_id='bash_task',
	bash_command=f"python3 {SCRIPT_PATH}",
	dag=dag
)

