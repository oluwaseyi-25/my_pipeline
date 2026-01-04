from airflow.models import DagBag
from airflow.www.security import ApplessUser

ApplessUser().add_user(
    username='airflow',
    password='password',
    role_name='Admin',
    email='admin@example.com',
    first_name='first_name',
    last_name='last_name'
)

