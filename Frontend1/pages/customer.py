import streamlit as st
import requests
import pandas as pd
import psycopg2
import os
import re
import html
st.set_page_config(
    page_title="Insurance Claim Assistant",
    page_icon="🛡️",
    layout="wide"
)
conn = psycopg2.connect(
    host="localhost",
    database="insurance_db",
    user="postgres",
    password="cfg1234"
)
if st.session_state.get("role") != "Customer":
    st.warning("Please login first")
    st.stop()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "menu" not in st.session_state:
    st.session_state.menu = "Chat"    
if "claim_data" not in st.session_state:
    st.session_state.claim_data = {}

if "current_step" not in st.session_state:
    st.session_state.current_step = 0

questions = [
    ("policy_number", "Could you please provide your Policy Number?"),
    ("customer_name", "What is your Full Name?"),
    ("claim_type", "What type of claim is this? (Motor / Health / Travel)"),
    ("incident_date", "What is the Date of Incident?"),
    ("incident_time", "What is the Time of Incident?"),
    ("location", "Where did the incident occur?"),
    ("description", "Please describe what happened."),
    ("estimated_loss", "What is the estimated loss amount?"),
    ("contact_number", "What is your Contact Number?"),
    ("email", "What is your Email Address?")
]    

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}

.stApp{
    background:#FFF4F7;
}
.sidebar-card{
    background: linear-gradient(
    180deg,
    #D946EF 0%,
    #C084FC 50%,
    #F472B6 100%
    );
    padding:20px;
    border-radius:25px;
    color:white;
    min-height:430px;
    margin-bottom:-250px;
}

.white-card{
    background:#FFF4F7;
    padding:14px;
    border-radius:22px;
    box-shadow:0px 6px 15px rgba(0,0,0,0.05);
    margin-bottom:12px;
}
[data-testid="stFileUploaderDropzone"] {
    min-height: 25px !important;
    padding: 2px !important;
    font-size: 12px !important;
}


</style>
""", unsafe_allow_html=True)

left, center, right = st.columns([1.1,3,1.3])


with left:

    st.markdown("""
    <div class="white-card" style="padding:12px;">
    <h4 style="margin-bottom:8px;">
    👤 User Profile
    </h4>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-card">

    <h2 style="
    font-size:18px;
    line-height:1.3;
    margin-bottom:8px;
    ">
    🛡️ Insurance Claim
    <br>
    Assistant
    </h2>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    chat_btn = st.button("💬 Chat Assistant", use_container_width=True)

    claims_btn = st.button("📋 My Claims", use_container_width=True)

    history_btn = st.button("🕒 Claim History", use_container_width=True)

    help_btn = st.button("❓ Help & Support", use_container_width=True)
    st.markdown("""
    </div>
    """, unsafe_allow_html=True)
if chat_btn:
    st.session_state.menu = "Chat"

if claims_btn:
    st.session_state.menu = "Claims"

if history_btn:
    st.session_state.menu = "History"

if help_btn:
    st.session_state.menu = "Help"    
if st.session_state.menu == "Claims":

    query = """
    SELECT claim_id,
           customer_name,
           claim_type,
           status
    FROM claims
    WHERE email = %s
    ORDER BY claim_id DESC
    """

    df = pd.read_sql(
        query,
        conn,
        params=[st.session_state.user_email]
    )

    st.subheader("📋 My Claims")

    st.dataframe(df, use_container_width=True)

if history_btn:

    query = """
    SELECT
        claim_id,
        claim_type,
        incident_date,
        location,
        status,
        created_at
    FROM claims
    WHERE email = %s
    ORDER BY claim_id DESC
    """

    df = pd.read_sql(
        query,
        conn,
        params=[st.session_state.user_email]
    )

    st.subheader("🕒 Claim History")

    st.dataframe(df, use_container_width=True)
if st.session_state.menu == "Help":

    st.markdown("""
    <div class="white-card">
    <h4>🎧 Help & Support</h4>

    📞 Helpline: 1800-123-456<br><br>

    📧 support@insurance.com<br><br>

    🕒 Monday - Friday 9 AM - 6 PM

    </div>
    """, unsafe_allow_html=True)    
with center:
    if st.session_state.menu == "Chat":
        st.markdown("""
        <h2 style="
        font-size:30px;
        font-weight:700;
        color:#2F3348;
        margin-bottom:10px;
        ">
        💬 Chat Assistant
        </h2>
        """, unsafe_allow_html=True)
    
    
    
        if st.button("🚪 Logout"):

            st.session_state.clear()

            st.switch_page("login.py")
    
        st.markdown("""
        <div class="white-card" style="padding:18px;">

        <h4 style="
        font-size:20px;
        font-weight:600;
        margin:0 0 8px 0;
        color:#2F3348;
        ">
        Hello 👋
        </h4>

        <p style="
        font-size:16px;
        color:#666;
        line-height:1.7;
        margin:0;
        ">

        I'm your Insurance Claim Assistant.
        Tell me what happened and I'll guide you through the claim submission process.

        </p>
        </div>
    
        """, unsafe_allow_html=True)
    

   
   
        col1,col2,col3,col4=st.columns(4)

        with col1:
            upload_btn = st.button("📄 Upload")
            

        with col2:
            st.button("📋 Documents")

        with col3:
            status_btn = st.button("📈 Status")


        #with col4:
            #st.button("🎧 Support")
        if upload_btn:

            st.subheader("📄 Upload Claim Documents")

            uploaded_file = st.file_uploader(
                "Choose a file",
                type=["pdf", "png", "jpg", "jpeg"]
            )

            st.write("UPLOADED FILE =", uploaded_file)

            if uploaded_file is not None:

                st.success(f"✅ Uploaded Successfully: {uploaded_file.name}")
        
             
        if status_btn:

            query = """
            SELECT
                claim_id,
                claim_type,
                status
            FROM claims
            WHERE email = %s
            ORDER BY claim_id DESC
            """

            df = pd.read_sql(
                query,
                conn,
                params=[st.session_state.user_email]
            )

            st.subheader("📈 Claim Status")

            st.dataframe(df, use_container_width=True)
        st.session_state.messages = [
            msg for msg in st.session_state.messages
            if str(msg["content"]).strip() != "</div>"
        ]
        for msg in st.session_state.messages:

            clean_content = str(msg["content"])

            clean_content = html.unescape(clean_content)

            clean_content = re.sub(r"<[^>]+>", "", clean_content)

            if clean_content.strip() == "":
                continue
    
            if msg["role"] == "user":
                st.markdown(f"""
                <div class="white-card">
                👤 {clean_content}
                </div>
                """, unsafe_allow_html=True)

            else:
                st.markdown(f"""
                <div class="white-card">
                🤖 {clean_content}
                </div>
                """, unsafe_allow_html=True)
   
        user_input = st.chat_input("Type your message...")

    

        if user_input:


            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={
                    "message": user_input,
                    "email": st.session_state.user_email
                }
            )
            bot_reply = response.json()["response"]

            bot_reply = html.unescape(bot_reply)

            bot_reply = re.sub(r"<[^>]+>", "", bot_reply)
            

            st.session_state.messages.append(
                {
                    "role": "user",
                    "content": user_input
                }
            )
            clean_reply = html.unescape(str(bot_reply))

            clean_reply = re.sub(
                r"<[^>]+>",
                "",
                clean_reply
            )

            #clean_reply = str(bot_reply)
            #clean_reply = clean_reply.replace("&lt;div&gt;", "")
            #clean_reply = clean_reply.replace("&lt;/div&gt;", "")
            #clean_reply = clean_reply.replace("<div>", "")
            #clean_reply = clean_reply.replace("</div>", "")

            st.session_state.messages.append(
                {
                   "role": "assistant",
                   "content": clean_reply
                }
            )
        

            st.rerun()

    

with right:
    st.markdown("""
    <div class="white-card" style="padding:15px;">

    <h4 style="
    margin-bottom:10px;
    font-size:17px;
    ">
    📊 Claim Overview
    </h4>

    <p style="
    font-size:15px;
    line-height:1.8;
    margin:0;
    ">

    Status : In Progress<br>
    Claim Type : Motor<br>
    Priority : Medium

    </p>

    </div>
    """, unsafe_allow_html=True)
    
    
   

    
    
    st.markdown("""
    <div class="white-card">
    <h4>🎧 Contact Support</h4>

    support@insurance.com
    </div>
    """, unsafe_allow_html=True)
