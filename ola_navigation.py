import streamlit as st
import pandas as pd

Overall_page= st.Page(page="overall_pg.py", title= "Overall", icon= ":material/analytics:")
Vehicle_Type_page= st.Page(page="vehicle_type.py", title="Vehicle_Type", icon=":material/directions_car:")
# Revenue_page= st.Page(page="revenue_pg.py", title="Revenue", icon=":material/currency_rupee:")
# Cancellation_page= st.Page(page="cancellation_pg.py", title="Cancellation", icon=":material/car_crash:")
# Ratings_page= st.Page(page="ratings_pg.py", title="Ratings", icon=":material/map_pin_review:")

pg_nav= st.navigation(pages=[Overall_page, Vehicle_Type_page], position="sidebar")
pg_nav.run()


# D:\Data Analytics\Streamlit_tutorial\Practice\Multipage_AppFile\OLA_Analysis\pages\cancellation_pg.py
# D:\Data Analytics\Streamlit_tutorial\Practice\Multipage_AppFile\OLA_Analysis\pages\overall_pg.py
# D:\Data Analytics\Streamlit_tutorial\Practice\Multipage_AppFile\OLA_Analysis\pages\ratings_pg.py
# D:\Data Analytics\Streamlit_tutorial\Practice\Multipage_AppFile\OLA_Analysis\pages\revenue_pg.py
# D:\Data Analytics\Streamlit_tutorial\Practice\Multipage_AppFile\OLA_Analysis\pages\vehicle_type.py
#  D:\Data Analytics\Streamlit_tutorial\Practice\.venv\Scripts\Activate.ps1

# D:\Data Analytics\Streamlit_tutorial\Practice\Multipage_AppFile\OLA_Analysis\pages\ola_navigation.py
# D:\Data Analytics\Streamlit_tutorial\Practice\.venv\Scripts\Activate.ps1