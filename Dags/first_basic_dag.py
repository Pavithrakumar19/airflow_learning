import pendulum
from airflow.sdk import dag,task

@dag(
    dag_id="first_dag",
    schedule="@daily",
    start_date=pendulum.datetime(2025, 1, 1, tz="UTC"),
    catchup=False,
)
def first_dag():

    @task.python
    def first_task():
        print("This is the first task")
        

    @task.python
    def second_task():
        print("creating the second task")

    @task.python
    def third_task():
        print("This is thr last task for this dag")

    #defining task dependencies
    first=first_task()
    second=second_task()
    third=third_task()

    first>>second>>third

#instanticiating the dag

first_dag()        
