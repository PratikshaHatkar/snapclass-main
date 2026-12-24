# import streamlit as st

# def footer_home():
#     logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

#     st.markdown(f"""
#         <div style="display:flex; gap:6px; align-items:center; justify-content:center; margin-top:2rem;>
#         <p style='font-weight:bold; color:white;'>Created with Love by </p>
#         <img src='{logo_url}' style='max-height:25px;'/>

#         </div>
#     """ , unsafe_allow_html=True)

# def footer_dashboard():
#     logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

#     st.markdown(f"""
#         <div style="display:flex; gap:6px; align-items:center; justify-content:center; margin-top:2rem;>
#         <p style='font-weight:bold; color:black;'>Created with Love by </p>
#         <img src='{logo_url}' style='max-height:25px;'/>

#         </div>
#     """ , unsafe_allow_html=True)






import streamlit as st

def footer_home():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div style="
            display:flex;
            gap:6px;
            align-items:center;
            justify-content:center;
            margin-top:2rem;
            padding:1rem;
        ">
        <p style='font-weight:bold; color:white; margin:0;'>
            Created with Love by
        </p>

        <img src='{logo_url}' style='max-height:25px;'>
        </div>
    """, unsafe_allow_html=True)


def footer_dashboard():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div style="
            display:flex;
            gap:6px;
            align-items:center;
            justify-content:center;
            margin-top:2rem;
            padding:1rem;
        ">
        <p style='font-weight:bold; color:black; margin:0;'>
                Created with Love by
        </p>

         <img src='{logo_url}' style='height:25px;'>
        </div>
    """, unsafe_allow_html=True)
