import mysql.connector as myconn

class my_sql_conn_class():
    def __init__(self, database, user, password, host, port, allow_local_infile):
        self.database= database
        self.user= user
        self.password= password
        self.host= host
        self.port= port
        self.allow_local_infile= allow_local_infile
    
    def fn_connector(self):
        conn_ola= myconn.connect(database= self.database,
                                 user =self.user,
                                 password =self.password,
                                 host =self.host,
                                 port =self.port,
                                 allow_local_infile =self.allow_local_infile
                                 )
        cursor_ola=conn_ola.cursor()
        return cursor_ola, conn_ola
        
# D:\Data Analytics\Streamlit_tutorial\Practice\Multipage_AppFile\OLA_Analysis\pages\sql_operation\sql_connector.py

