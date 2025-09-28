from .sql_connector import my_sql_conn_class
import pandas as pd
import streamlit as st

data_puller= my_sql_conn_class(database='ola_eda',
                               user='lab001DA',
                               password='labMySql_pro',
                               host='localhost',
                               port='3306',
                               allow_local_infile= True
                               )

cursr, conn=data_puller.fn_connector()

# @st.cache_data(ttl=12*60*60)
def fn_data_puller():
    query_table="""SELECT * FROM ola_july;"""
    cursr.execute(query_table)
    rows=cursr.fetchall()
    df_july=pd.DataFrame(rows, columns=['Date','Time','Booking_ID','Booking_Status','Customer_ID'
                                        ,'Vehicle_Type'	,'Pickup_Location', 'Drop_Location', 'V_TAT', 'C_TAT', 
                                        'Canceled_Rides_by_Customer', 'Canceled_Rides_by_Driver','Incomplete_Rides',
                                        'Incomplete_Rides_Reason','Booking_Value', 'Payment_Method', 'Ride_Distance',
                                        'Driver_Ratings', 'Customer_Rating']
                                        )
    conn.commit()
    return df_july

def fn_carsIMG_puller():
    query_table="""SELECT * FROM ola__cars_img;"""
    cursr.execute(query_table)
    rowsIMG=cursr.fetchall()
    df_IMG_july=pd.DataFrame(rowsIMG, columns=['Booking_ID','Customer_ID','Vehicle_Type', 'Vehicle Images'])
    conn.commit()
    return df_IMG_july

# st_dm=fn_data_puller()

# st.write(st_dm)
# # print(df_july)


# D:\Data Analytics\Streamlit_tutorial\Practice\Multipage_AppFile\OLA_Analysis\pages\sql_operation\sql_db_puller.py

# Multipage_AppFile\OLA_Analysis\pages\sql_operation\sql_db_puller.py