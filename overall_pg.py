import streamlit as st
import pandas as pd
from sql_operation.sql_db_puller import fn_data_puller, fn_carsIMG_puller
st.set_page_config(layout="wide")
st.markdown(f"### This is a Graph Page")

main_dataPuller= fn_data_puller()
img_data_puller= fn_carsIMG_puller()

# st.markdown(
#     """
#     <style>
#     .stColumns {
#         display: flex;
#         align-items: stretch;
#     }
#     .stColumn > div {
#         height: 100%;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True
# )
st.markdown(
    """
    <style>
    .stColumns {
        display: flex;
        align-items: stretch;
    }
    .stColumn > div {
        min-height: 480px; /* 🔑 Set your desired minimum height */
    }
    </style>
    """,
    unsafe_allow_html=True
)


cols1_1, cols1_2= st.columns(spec=[3,2], 
                                        gap= "small", 
                                        vertical_alignment= "center", 
                                        border = True, 
                                        width = "stretch"
                                        )

list_vech_type= list(main_dataPuller['Vehicle_Type'].unique())

datapuler_copy=main_dataPuller.copy() #coping main_dataPuller dataframe
datapuler_copy['Time']= pd.to_datetime( datapuler_copy['Time'],format="%H:%M:%S").dt.time
datapuler_copy['hour']= [tm.hour for tm in datapuler_copy['Time']]

bins = [0, 6, 12, 18, 24]  # 0-6, 6-12, 12-18, 18-24
labels = ["Night", "Morning", "Afternoon", "Evening"]

datapuler_copy['time_frame']=pd.cut(datapuler_copy['hour'], bins= bins, labels= labels, right=False )
list_type_cpy=list(datapuler_copy['Vehicle_Type'].unique())


datapuler_copy['days']= pd.to_datetime(datapuler_copy['Date']).dt.day
bins_d = [1, 7, 14, 21, 28, 31]  # 0-6, 6-12, 12-18, 18-24
labels_d = ["1st_7days", "2nd_7days", "3rd_7days", "4th_7days","Last Week"]
datapuler_copy['days_of month']=pd.cut(datapuler_copy['days'], bins=bins_d,labels=labels_d)


with cols1_1:
    # with st.container(border= True, horizontal_alignment= "center", horizontal= True):
    st.markdown(f"<h3 style=text-align:center;> KPI Stats</h3>", unsafe_allow_html=True)
    cols1,cols2,cols3=st.columns(spec=[1,1,1], 
                                   gap= "small", 
                                   vertical_alignment= "top", 
                                   border = True, 
                                   width = "stretch"
                                   )
    with cols1:
        option=st.selectbox("Pick the cars type", options= list_vech_type, index= 3, key= "ABC")
        KPI_df=main_dataPuller[(main_dataPuller['Booking_Status']=='Success') & (main_dataPuller['Vehicle_Type']==option)].copy()
        max_revenue= KPI_df['Booking_Value'].max()
        best_rating=KPI_df['Driver_Ratings'].max()
        max_distance=KPI_df['Ride_Distance'].max()
        booking_percentage= round((KPI_df.shape[0]/main_dataPuller[main_dataPuller['Booking_Status']=='Success'].shape[0])*100, 2)
        _canceltion=main_dataPuller[(main_dataPuller['Booking_Status'].isin(["Canceled by Driver",
                                                                             "Canceled by Customer"])) & (main_dataPuller['Vehicle_Type']==option)]
        total_canceltion= _canceltion.shape[0] # type: ignore
        list_values=[max_revenue,best_rating, max_distance, booking_percentage, total_canceltion]
        list_name= ['Maximum Revenue:','Maximum Driver Ratings:','Maximum Ride Distance:','Booking Percentage:','Total Cancelation:']
        for kp_name, kp_stats in zip(list_name, list_values):
            with st.container(border=True):
                st.markdown(f"**{kp_name}** ***{kp_stats}***")


                    # st.markdown(f"""<div style="display: flex; gap: 20px;"> 
                    #             <div style="flex: 1; padding: 5px; border-radius: 8px; border: 1px solid #ccc;"> 
                    #             Box 1 </div>
                    #             <div style="flex: 1; padding: 5px; border-radius: 8px; border: 1px solid #ccc;">
                    #             Box 2 </div>""", unsafe_allow_html=True
                    #             )


        # st.write(succ_bookCount)

    with cols2:
        option2=st.selectbox("Pick the cars type", options=list_vech_type, index= 0,  key= "Bc_d")
        if option2 in list_vech_type:
            KPI_df2=main_dataPuller[(main_dataPuller['Booking_Status']=='Success') & (main_dataPuller['Vehicle_Type']==option2)].copy()
            max_revenue_m= KPI_df2['Booking_Value'].min()
            best_rating_m=KPI_df2['Driver_Ratings'].min()
            max_distance_m=KPI_df2['Ride_Distance'].min()
            minimum_cus_rating= KPI_df2['Customer_Rating'].min()
            total_canceltion=main_dataPuller[(main_dataPuller['Booking_Status'].isin(["Canceled by Driver",
                                                                                      "Canceled by Customer"])) & (main_dataPuller['Vehicle_Type']==option2)]  # type: ignore
            cancel_rate=round((total_canceltion.shape[0]/KPI_df2.shape[0])*100,2)

            list_values_m=[max_revenue_m,best_rating_m, max_distance_m,minimum_cus_rating, cancel_rate]
            list_name_m= ['Minimum Revenue:','Minimum Driver Ratings:','Minimum Ride Distance:', 'Minimum Customer Ratings:','Canceltion Rate:']

            for kp_name_m, kp_stats_m in zip(list_name_m, list_values_m):
                with st.container(border=True):
                    st.markdown(f"**{kp_name_m}** ***{kp_stats_m}***")
    
    with cols3:
        option3=st.selectbox("Pick the cars type", options= list_vech_type, index= 2, key= "3cd")
        KPI_df3=main_dataPuller[(main_dataPuller['Booking_Status']=='Success') & (main_dataPuller['Vehicle_Type']==option3)].copy()
        max_revenue_av= round(KPI_df3['Booking_Value'].mean(),2)
        best_rating_av= round(KPI_df3['Driver_Ratings'].mean(),2)
        max_distance_av= round(KPI_df3['Ride_Distance'].mean(),2)
        cust_rating_av= round(KPI_df3['Customer_Rating'].mean(),2)
        non_driver=main_dataPuller[(main_dataPuller['Booking_Status']=="Driver Not Found") & (main_dataPuller['Vehicle_Type']==option2)]  # type: ignore
        # driver_nf=round((non_driver.shape[0]/KPI_df2.shape[0])*100,2)
        driver_nf=non_driver.shape[0]
        list_values_av=[max_revenue_av,best_rating_av, max_distance_av, cust_rating_av, driver_nf]
        list_name_av= ['Average Revenue:','Average Driver Ratings:','Average Ride Distance:', 'Average Customer Ratings:','Driver Not Found:']

        for kp_name_av, kp_stats_av in zip(list_name_av, list_values_av):
            with st.container(border=True):
                st.markdown(f"**{kp_name_av}** ***{kp_stats_av}***")            

with cols1_2:
    
    option_map=st.selectbox("Pick the cars type", options= list_type_cpy, index= 2, key= "cols_map")
    KPI_df3=datapuler_copy[(datapuler_copy['Booking_Status']=='Success') & (datapuler_copy['Vehicle_Type']==option_map)].copy()
    
    r_option= st.radio(label="", options=['Ride Volume', 'Booking Status'])

    if r_option=="Booking Status":
        st.markdown(f"#### Booking Status Breakdown")
        KPI_counts = KPI_df3.groupby('time_frame')['time_frame'].count().reset_index(name='count')
        st.bar_chart(data=KPI_counts, x='time_frame' ,y='count')
    
    else:
        st.markdown(f"#### Ride Distance Breakdown")
        KPI_c_RD = KPI_df3.groupby('time_frame')['Ride_Distance'].sum().reset_index(name='Total_Riding')
        # KPI_c_Pvt=pd.pivot(KPI_c_RD,columns='time_frame',values='Total_Riding')
        # KPI_c_RD
        st.bar_chart(data=KPI_c_RD, x='time_frame', y='Total_Riding')
        # st.line_chart(data=KPI_c_Pvt, y=["Night", "Morning", "Afternoon", "Evening"])

col_a,col_b,col_c,col_d,col_e=st.columns([1,1,1,1,1],
                                         gap= "small",
                                         vertical_alignment= "center",
                                         border = True,
                                         width = "stretch")

with col_a:
    st.markdown(f"#### Payement method")
    option_maP=st.selectbox("Vechile Type", options=list_type_cpy,index=0,key= "cols_makp4")
    payment_meth= datapuler_copy[datapuler_copy['Vehicle_Type']==option_maP].groupby('Payment_Method')['Booking_Value'].sum().reset_index(name="Riding Price")
    rdo_btn=st.radio("",options=["Chart Format","Table Format"], index= 0)
    if rdo_btn=="Chart Format":
        st.bar_chart(data=payment_meth, x='Payment_Method', y='Riding Price')
    else:
        payment_meth

with col_b:
    st.markdown(f"#### Top 5 Customers")
    # Top 5 Customers by Total Booking Value
    option_maQ=st.selectbox("Vechile Type", options=list_type_cpy,index=0,key= "cols_map2")
    top_cust=datapuler_copy[datapuler_copy['Vehicle_Type']==option_maQ].groupby('Customer_ID')['Booking_Value'].sum().sort_values(ascending=False) .reset_index(name="Total Value")
    top_cust_g=top_cust.iloc[:5]
    rdo_btn=st.radio("",options=["Chart Format","Table Format"], index= 0,key= "_2")
    if rdo_btn=="Chart Format":
        st.bar_chart(data=top_cust_g, x='Customer_ID', y='Total Value')
    else:
        top_cust_g
        


with col_c:
    # - Cancelled Rides Reasons (Customer)- cancelled Rides Reasons(Drivers)
    st.markdown(f"#### Ride Cancelled Reasons")
    option_maR=st.selectbox("Vechile Type", options=list_type_cpy,index=0,key= "cols_map3")
    datapuler_cncl_df= datapuler_copy[(datapuler_copy['Booking_Status'].isin(['Canceled by Driver',
                                                                              'Canceled by Customer'])) & (datapuler_copy['Vehicle_Type']==option_maR)]
    
    datapuler_cncl_df2=datapuler_cncl_df.groupby(['Booking_Status','days_of month'])['days_of month'].count().reset_index(name="Cancel Count")
    cancel_tot_pv =pd.pivot(datapuler_cncl_df2,
                              index="days_of month", 
                              columns='Booking_Status',
                              values= "Cancel Count"
                              )
    rdo_btn=st.radio("",options=["Chart Format","Table Format"], index= 0,key= "_3.0_1")
    if rdo_btn=="Chart Format":
        st.bar_chart(data=datapuler_cncl_df2, x='Booking_Status', y='Cancel Count')
    else:
        cancel_tot_pv

with col_d:
    st.markdown(f"#### Ride Distance/Day")
    # Ride Distance Distribution Per Day
    # option_maS=st.selectbox("Vechile Type", options=list_type_cpy,index=0,key= "cols_map4")
    
    day_label=list(datapuler_copy['days'].unique())
    Select_Day= st.slider("Select Day", min_value=1, max_value=31)

    rdo_btn=st.radio("",options=["Chart Format","Table Format"], index= 0,key= "_3")

    rd_df3=datapuler_copy[datapuler_copy['Booking_Status']=='Success']

    Rid_Dis_df=rd_df3[rd_df3['days']==Select_Day].groupby('Vehicle_Type')['Ride_Distance'].sum().reset_index(name="Ridding_Distance")

    if rdo_btn=="Chart Format":
        st.bar_chart(data=Rid_Dis_df, x='Vehicle_Type', y='Ridding_Distance')
    else:
        Rid_Dis_df


with col_e:
    # - Driver Ratings- Customer Ratings
    st.markdown("#### Driver/Customer Ratings")
    option_maT=st.selectbox("Vechile Type", options=list_type_cpy,index=0,key= "cols_map5")
    dc_Rating_data= datapuler_copy[datapuler_copy['Vehicle_Type']==option_maT]

    mX_ratng_df=dc_Rating_data['Driver_Ratings'].max()
    miN_ratng_df=dc_Rating_data['Driver_Ratings'].min()
    avG_ratng_df=round(dc_Rating_data['Driver_Ratings'].mean(),2)

    cuSmX_ratng_df=dc_Rating_data['Customer_Rating'].max()
    cuSmiN_ratng_df=dc_Rating_data['Customer_Rating'].min()
    cuSavG_ratng_df=round(dc_Rating_data['Customer_Rating'].mean(),2)

    rating_dtD={'agg_value':[mX_ratng_df, miN_ratng_df, avG_ratng_df],
               'agg_value_by':['Maximum','Minimum','Average']}
    rating_dtD_df=pd.DataFrame(rating_dtD)
    
    rating_dtC={'agg_value':[cuSmX_ratng_df, cuSmiN_ratng_df, cuSavG_ratng_df],
               'agg_value_by':['Maximum','Minimum','Average']}
    rating_dtC_df=pd.DataFrame(rating_dtC)
    dvr_df = st.checkbox("Driver Rating")
    cusR_df = st.checkbox("Cutomer Rating")

    if dvr_df:
        rdo_btn=st.radio("",options=["Chart Format", "Table Format"], index= 0,key= "_5")
        if rdo_btn=="Chart Format":
            st.bar_chart(data=rating_dtD_df, x='agg_value', y='agg_value_by')
        else:
            rating_dtD_df
    
    if cusR_df:
        rdo_btn=st.radio("",options=["Chart Format", "Table Format"], index= 0,key= "_5_2")
        if rdo_btn=="Chart Format":
            st.bar_chart(data=rating_dtC_df, x='agg_value', y='agg_value_by')
        else:
            rating_dtC_df



# datapuler_copy.to_csv(r"D:/Data Analytics/Intership/Labmentix/14th_Sept_OLA Project/CSV/Ola_sorted.csv")
# datapuler_copy[datapuler_copy['Booking_Status']=='Success'].to_csv(r"D:/Data Analytics/Intership/Labmentix/14th_Sept_OLA Project/CSV/Ola_success.csv")
# datapuler_copy[datapuler_copy['Booking_Status'].isin(['Canceled by Driver','Canceled by Customer'])].to_csv(r"D:/Data Analytics/Intership/Labmentix/14th_Sept_OLA Project/CSV/Ola_cancell.csv")
# datapuler_copy[datapuler_copy['Booking_Status']=='Driver Not Found'].to_csv(r"D:/Data Analytics/Intership/Labmentix/14th_Sept_OLA Project/CSV/Ola_No_Driver.csv")    
    
    # MUST READ HERE
    # https://docs.streamlit.io/develop/api-reference/data/st.metric

#     avg_ride_dist=main_dataPuller[main_dataPuller['Booking_Status']=='Success'].groupby(['Vehicle_Type']).agg({'Ride_Distance':'mean'}).reset_index( names="Vehicle_Type")
#     st.bar_chart(data=avg_ride_dist, x='Vehicle_Type' ,y='Ride_Distance', color='Vehicle_Type')
#     st.write("Colums are copleted")



# with cols2:

# 'Date','Time','Booking_ID','Booking_Status'	,'Customer_ID'	,'Vehicle_Type'	,'Pickup_Location', 'Drop_Location', 'V_TAT', 'C_TAT', 'Canceled_Rides_by_Customer', 'Canceled_Rides_by_Driver'	,'Incomplete_Rides'	,'Incomplete_Rides_Reason'	,'Booking_Value', 'Payment_Method', 'Ride_Distance','Driver_Ratings', 'Customer_Rating'

# 1. Retrieve all successful bookings: <
# 2. Find the average ride distance for each vehicle type: <
# 3. Get the total number of cancelled rides by customers:
# 4. List the top 5 customers who booked the highest number of rides:
# 5. Get the number of rides cancelled by drivers due to personal and car-related issues:
# 6. Find the maximum and minimum driver ratings for Prime Sedan bookings:
# 7. Retrieve all rides where payment was made using UPI:
# 8. Find the average customer rating per vehicle type:
# 9. Calculate the total booking value of rides completed successfully:
# 10. List all incomplete rides along with the reason

# D:\Data Analytics\Streamlit_tutorial\Practice\Multipage_AppFile\OLA_Analysis\pages\overall_pg.py

# Car wise best rating, max distance cover, max revenue, successfull booking percentage




    # for jk, colsK in enumerate(list_vech_type):
            
        #     with st.expander(label=colsK):
        #         # st.write(f"This is for {colsK} veicle type")
        #         KPI_df2=main_dataPuller[(main_dataPuller['Booking_Status']=='Success') & (main_dataPuller['Vehicle_Type']==colsK)].copy()
        #         max_revenue= KPI_df2['Booking_Value'].min()
        #         best_rating=KPI_df2['Driver_Ratings'].min()
        #         max_distance=KPI_df2['Ride_Distance'].min()
        #         # booking_percentage= round((KPI_df2.shape[0]/main_dataPuller[main_dataPuller['Booking_Status']=='Success'].shape[0])*100, 2)
        #         list_values=[max_revenue,best_rating, max_distance, booking_percentage]
        #         list_name= ['Maximum Revenue:','Maximum Driver Ratings:','Maximum Ride Distance:','Booking Percentage:']
        #         for kp_name, kp_stats in zip(list_name, list_values):
        #             with st.container(border=True):
        #                 st.markdown(f"**{kp_name}** ***{kp_stats}***")
        # st.write(avg_ride_dist)