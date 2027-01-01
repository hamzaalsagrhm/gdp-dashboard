import streamlit as st

height = st.number_input("ادخل طولك (cm)", min_value=50, max_value=250, value=170)
    if height >= 190:
        st.write("خربربدينك شنو هاي")
    elif height >= 180:
          st.write("رووووووووووووووعة")
    elif height >= 175:
         st.write("انت كحبة وطوللك كذلك")
    elif height >= 170:
         st.write("وعع قزم")
    elif height >= 165:
         st.write("ها العريض")
    elif height >= 160:
         st.write("ها كحبتي")
    else:
          st.write("صرمي اطول منك")
