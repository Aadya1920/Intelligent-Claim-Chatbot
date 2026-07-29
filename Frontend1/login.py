import streamlit as st

st.set_page_config(
    page_title="Insurance Claim System",
    page_icon="🛡️",
    layout="centered"
)
st.markdown("""
<style>

.stApp{
    background: linear-gradient(
        135deg,
        #FFF4F7 0%,
        #FDF2F8 50%,
        #FAE8FF 100%
    );
}

.login-card{
    background:white;
    padding:35px;
    border-radius:18px;
    box-shadow:0px 10px 25px rgba(0,0,0,0.08);
    margin-top: 20px;
}

.title{
    text-align:center;
    color:#D946EF;
    font-size:38px;
    font-weight:700;
}

.subtitle{
    text-align:center;
    color:#666;
    font-size:18px;
    margin-bottom:25px;
}

</style>
""", unsafe_allow_html=True)


st.markdown("""
<style>

.stApp{
    background:#FFF4F7;
}

.login-card{
    background:white;
    padding:25px;
    border-radius:20px;
    box-shadow:0px 6px 15px rgba(0,0,0,0.08);
}
.stButton > button{
    background:#D946EF;
    color:white;
    border:none;
    border-radius:12px;
    height:50px;
    font-size:16px;
    font-weight:600;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<div class="title">
🛡️ Insurance Claim Assistant
</div>

<div class="subtitle">
Welcome back! Sign in to access your insurance claims dashboard, track claims, and manage requests efficiently.
</div>
""", unsafe_allow_html=True)



left, center, right = st.columns([1,2,1])

with center:
    with st.container(border=True):
        
        email = st.text_input("📧 Email")

        password = st.text_input(
            "🔒 Password",
            type="password"
        )
        forgot_btn = st.button(
            "🔑 Forgot Password?",
            key="forgot_pwd",
            use_container_width=False
        )
        if forgot_btn:
            st.session_state.show_forgot = not st.session_state.get(
                "show_forgot",
                False
            )

        if st.session_state.get("show_forgot", False):
            st.info(
                "Please contact support@insurance.com to reset your password."
            )
        

        role = st.radio(
            "👤 Login As",
            ["Customer", "Claim Adjuster"],
            horizontal=True
        )
        
        if st.button("Sign In", use_container_width=True):

            st.session_state.role = role
            st.session_state.user_email = email

            if role == "Customer":
                st.switch_page("pages/customer.py")

            else:
                st.switch_page("pages/adjuster.py")
        
    