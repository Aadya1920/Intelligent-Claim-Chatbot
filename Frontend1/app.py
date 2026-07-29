import streamlit as st
import requests

st.set_page_config(
    page_title="Insurance Claim Assistant",
    page_icon="🛡️",
    layout="wide"
)
if "messages" not in st.session_state:
    st.session_state.messages = []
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
    min-height:520px;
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

    persona = st.selectbox(
        "Select Role",
        ["Customer", "Claim Adjuster"]
    )

    if persona == "Customer":
        st.success("✅ Logged in as Customer")
    else:
        st.info("📝 Logged in as Claim Adjuster")
    st.markdown("""
    <div class="sidebar-card">

    <h2 style="
    font-size:18px;
    line-height:1.3;
    margin-bottom:30px;
    ">
    🛡️ Insurance Claim
    <br>
    Assistant
    </h2>

    <br>

    💬 Chat Assistant<br><br>
    📋 My Claims<br><br>
    📄 Upload Documents<br><br>
    🕒 Claim History<br><br>
    ❓ Help & Support

    <br><br>

    <b>Need Help?</b><br>
    Contact Support Team

    </div>
    """, unsafe_allow_html=True)

with center:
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
    persona = st.radio(
    "👤 Who are you?",
    ["Customer", "Claim Adjuster"],
    horizontal=True
    )

    if persona == "Customer":
        st.success("✅ Customer Portal - Submit and Track Claims")

    else:
        st.info("📝 Claim Adjuster Portal - Review and Manage Claims")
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
        st.button("📄 Upload")

    with col2:
        st.button("📋 Documents")

    with col3:
        st.button("📈 Status")

    with col4:
        st.button("🎧 Support")
    st.session_state.messages = [
        msg for msg in st.session_state.messages
        if str(msg["content"]).strip() != "</div>"
    ]
    for msg in st.session_state.messages:
        clean_content = str(msg["content"])

        clean_content = clean_content.replace("</div>", "")   
        clean_content = clean_content.replace("<div>", "")    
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
                "message": user_input
            }
        )
        
        bot_reply = response.json()["response"]

        bot_reply = bot_reply.replace("</div>", "")
        bot_reply = bot_reply.replace("<div>", "")
        

        st.session_state.messages.append(
           {
               "role": "user",
               "content": user_input
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": bot_reply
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
    
    
   

    st.file_uploader(
       "",
       type=["pdf","png","jpg","jpeg"]
    )
   
    
    st.markdown("""
    <div class="white-card">
    <h4>🎧 Contact Support</h4>

    support@insurance.com
    </div>
    """, unsafe_allow_html=True)