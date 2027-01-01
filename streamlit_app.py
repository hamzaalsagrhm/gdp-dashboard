import streamlit as st

height = st.number_input("دخل طولك هنا هي دثو (cm)", min_value=0, max_value=250, value=170)

if st.button("شوفلنة طولي الله عليك"):
    if height >= 190:
        st.write("شني شبة")
    elif height>=185:
        st.write("تخبل خالي والله العظيم عدا الشقة")
    elif height >= 180:
        st.write("كلش حلو")
    elif height>=175:
        st.write("جماعة السبعينات كلكم تنيجون لكن لابأس")
    elif height>=170:
        st.write("وعع قزم")
    elif height>=165:
        st.write("ها العريض")
    elif height>=160:
        st.write("بعلي فرخ انتة")
    elif height>=150:
        st.write("كلك 3 كاشيات تدري بروحك")
    elif height>=100:
        st.write("زبي اطول منك")
    else:
        st.write("حط طولك الصدكي رب الكواد")
   
