import streamlit as st
import pandas as pd

# IMP:
import requests
from PIL import Image
from io import BytesIO

from sql_operation.sql_db_puller import fn_data_puller, fn_carsIMG_puller

st.set_page_config(layout="wide")
st.markdown(f"### This is a Veichile type Page")


cars_dft= fn_data_puller()
crs_img_dft= fn_carsIMG_puller()


df_success= cars_dft[cars_dft['Booking_Status']=='Success']

crs_img_uni = pd.DataFrame(
    crs_img_dft
    .groupby(['Vehicle_Type', 'Vehicle Images'])
    .size()
    .reset_index(name='Count')
)

# st.write(crs_img_uni)

# cols1_1, cols1_2= st.columns(spec=[3,2], 
#                                         gap= "small", 
#                                         vertical_alignment= "center", 
#                                         border = True, 
#                                         width = "stretch"
#                                         )

cars_img_arr=[]
total_Booking_Value_arr=[]
success_Booking_Value_arr=[]
avg_Distance_travelled_arr=[]
total_Distance_Travelled_arr=[]

list_vech_type= list(df_success['Vehicle_Type'].unique())
i=0
cars_dt_dataG=[]
Veichle_Type_dt_holder= pd.DataFrame()

for i, cols in enumerate(list_vech_type):
    vehicle_Type_val=crs_img_uni[crs_img_uni['Vehicle_Type']==cols]['Vehicle Images']

    image_src=vehicle_Type_val.iloc[0]
    try:
        response = requests.get(image_src)
        img = Image.open(BytesIO(response.content))
        # cars_img_arr.append(img)   # store PIL image
    except Exception as e:
        cars_img_arr.append(None)

    success_Booking_Value= df_success[df_success['Vehicle_Type']== cols]['Booking_Value'].sum()
    success_Booking_Value_arr.append(success_Booking_Value)

    avg_Distance_travelled= df_success[df_success['Vehicle_Type']== cols]['Ride_Distance'].mean()
    avg_Distance_travelled_arr.append(avg_Distance_travelled)

    total_Distance_Travelled= df_success[df_success['Vehicle_Type']== cols]['Ride_Distance'].sum()
    total_Distance_Travelled_arr.append(total_Distance_Travelled)

    total_Booking_Value= df_success[cars_dft['Vehicle_Type']== cols]['Booking_Value'].sum()
    total_Booking_Value_arr.append(total_Booking_Value)
    
    cars_dt_dataF= {'Total Booking Value': total_Booking_Value,
                    'Success Booking Value': success_Booking_Value,
                    'Avg Distance Travelled': avg_Distance_travelled,
                    'Total Distance Travelled': total_Distance_Travelled
                    }
    Veichle_Type_dt_holder=pd.DataFrame(cars_dt_dataF, index=[i])
    with st.container(border= True):
        a,b,c = st.columns(spec=[1,4,3],
                        gap= "small", 
                        vertical_alignment= "top", 
                        border = True, 
                        width = "stretch"
                        )
        with a:
            cars_img_DtF=st.image(img, width=110, caption=f"{cols}") if img else "No image"
        with b:
            st.write(Veichle_Type_dt_holder)
        with c:
            Veichle_Type_dt_holder['cars']=cols
            st.bar_chart(data=Veichle_Type_dt_holder, 
                            x= f"{'cars'}", y=['Total Booking Value',
                                            'Success Booking Value',
                                            'Avg Distance Travelled',
                                            'Total Distance Travelled'], horizontal=True
                                            )  
    i+=1



