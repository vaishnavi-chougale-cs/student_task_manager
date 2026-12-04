import mysql.connector

def get_database_connection():

    connection=mysql.connector.connect(

        host="gateway01.us-east-1.prod.aws.tidbcloud.com",
        username="29LHnxuGzAPnL8E.root",
        password="CgKoUognMckA7FN0",
        database="student_task_manager",
        port=4000
    )
    return connection