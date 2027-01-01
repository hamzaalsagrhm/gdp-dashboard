import streamlit as st

height = st.number_input("ادخل طولك (cm)", min_value=50, max_value=250, value=170)
if height >= 190:
        st.write("طويل كلش")
elif height >= 180:
          st.write("رائع")
elif height >= 175:
         st.write("امتوسط")
elif height >= 170:
         st.write("متوسط العالمي واقل من المتوسط بقليل بالعالم الغربي")
elif height >= 165:
         st.write("اقل من المتوسط")
 elif height >= 160:
         st.write("اقل من المتوسط بوضوح")
else:
          st.write("قصير جدا")
