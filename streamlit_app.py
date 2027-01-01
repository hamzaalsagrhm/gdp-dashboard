import streamlit as st
height = st.number_input("ادخل طولك (cm)", min_value=1, max_value=250, value=1)
if height>=200:
        st.write("شني شبة")
elif height >= 190:
        st.write("طويل كلش")
elif height>=185:
        st.write("مثالي والله عدا الشقة")
elif height >= 180:
          st.write("عاشت ايدك")
elif height >= 175:
         st.write("شوي اعلى من الوسط")
elif height >= 170:
         st.write("وسط")
elif height >= 165:
         st.write("اقل من الوسط")
elif height >= 160:
         st.write("اقل من الوسط بوضوح(شوفلك جارة كابتن)")
elif height>= 150:
        st.write("انت 3 كاشيات عدل")
else:
          st.write("كلش كصير شماكل بصغرك يورانيوم")
