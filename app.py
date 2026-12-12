from pathlib import Path
from urllib.parse import quote
import streamlit as st
from settings import PHONE, EMAIL, WEBSITE, YOUTUBE

ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="SRI AI Academy | Agentic AI Masterclass",
    page_icon="🎓",
    layout="wide"
)

# PAGE DESIGN

st.markdown("""
<style>
.stApp {
    background: #ffffff;
    color: #10254d;
}

[data-testid="stHeader"] {
    background: #ffffff;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

h1, h2, h3 {
    color: #10254d !important;
}

.hero {
    background: linear-gradient(120deg, #071b47, #1456a5);
    border-radius: 24px;
    padding: 36px;
    color: white;
    margin: 14px 0;
}

.hero h1 {
    color: white !important;
    font-size: 2.8rem;
    line-height: 1.15;
}

.eyebrow {
    color: #f5cf70;
    letter-spacing: 2px;
    font-weight: 700;
}

.tile {
    background: #f4f8ff;
    border: 1px solid #dbe6f5;
    border-top: 4px solid #d3a642;
    border-radius: 16px;
    padding: 20px;
    min-height: 155px;
    margin-bottom: 12px;
}

.tile b {
    color: #12366b;
    font-size: 1.1rem;
}

.banner {
    background: #fff4d8;
    border-radius: 12px;
    padding: 22px;
    color: #10254d;
    font-weight: 600;
}

a {
    color: #1856aa;
}
</style>
""", unsafe_allow_html=True)


def whatsapp(message):
    return f"https://wa.me/{PHONE}?text={quote(message)}"


# ACADEMY LOGO AND NAME

logo, title = st.columns([1, 5], vertical_alignment="center")

with logo:
    st.image(str(ROOT / "images/logo.webp"), width=115)

with title:
    st.title("SRI AI Academy")
    st.caption("LEARN • CREATE • APPLY • EARN")


# HERO SECTION AND FOUNDER PHOTO

# HERO SECTION AND FOUNDER PHOTO

intro, photo = st.columns([3, 2])

with intro:
    st.markdown("""
    <div class="hero">
        <div class="eyebrow">AGENTIC AI MASTERCLASS</div>
        <h1>Master AI from Basics to Agentic AI</h1>
        <p>Build practical AI skills. Create smarter workflows.
        Explore AI agents and automation — one step at a time.</p>
    </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Join the Masterclass",
        whatsapp("Hello! I am interested in the Agentic AI Masterclass."),
        type="primary"
    )

with photo:
    st.image(
        str(ROOT / "images/founder.png"),
        use_container_width=True
    )

    st.markdown("""
    <div style="text-align:center; padding:15px;">
        <h2 style="color:#10254d;">G. Srilatha</h2>
        <p style="font-size:18px; color:#1456a5;">
            <b>Founder – SRI AI Academy</b>
        </p>
        <p style="font-size:17px; color:#10254d;">
            <b>Microsoft Certified</b>
        </p>
    </div>
    """, unsafe_allow_html=True)

# AI LEARNING BANNER

st.image(
    str(ROOT / "images/ai_learning.png"),
    use_container_width=True
)


# COURSES SECTION

st.header("Explore our learning paths")

courses = [
    (
        "AI Foundations",
        "Understand AI concepts and everyday applications."
    ),
    (
        "Generative AI & Prompting",
        "Work with AI tools and write effective prompts."
    ),
    (
        "AI Content Creation",
        "Explore AI-assisted writing, design and video workflows."
    ),
    (
        "AI for Productivity",
        "Use AI for research, communication and daily tasks."
    ),
    (
        "AI Automation",
        "Learn how to connect tools and simplify repetitive work."
    ),
    (
        "Agentic AI",
        "Explore intelligent agents, planning and multi-step workflows."
    )
]

for i in range(0, len(courses), 3):
    for col, (name, desc) in zip(
        st.columns(3), courses[i:i+3]
    ):
        with col:
            st.markdown(
                f'<div class="tile"><b>{name}</b><p>{desc}</p></div>',
                unsafe_allow_html=True
            )


# SERVICES SECTION

st.header("Our services")

services = [
    (
        "AI Training",
        "Beginner-friendly, practical AI learning."
    ),
    (
        "AI Workflow Guidance",
        "Explore productivity and automation use cases."
    ),
    (
        "Project-Based Learning",
        "Apply AI concepts to practical projects."
    )
]

for col, (name, desc) in zip(st.columns(3), services):
    with col:
        st.markdown(
            f'<div class="tile"><b>{name}</b><p>{desc}</p></div>',
            unsafe_allow_html=True
        )


# STUDENT BANNER

st.markdown("""
<div class="banner">
Ready to start your AI journey?
Enquire about courses and upcoming batches today.
</div>
""", unsafe_allow_html=True)


# STUDENT ENQUIRY FORM

st.header("Student enquiry & registration")

st.write(
    "Fill in your details, then send your enquiry through WhatsApp. "
    "Your details are not stored by this website."
)

with st.form("enquiry"):

    name = st.text_input("Full name *")

    mobile = st.text_input("Mobile number *")

    course = st.selectbox(
        "Interested course",
        [x[0] for x in courses]
    )

    message = st.text_area("Your question (optional)")

    consent = st.checkbox(
        "I agree to share these details with SRI AI Academy via WhatsApp."
    )

    submit = st.form_submit_button(
        "Prepare enquiry",
        type="primary"
    )

if submit:

    st.session_state.pop("enquiry_url", None)

    if not name.strip() or not mobile.strip() or not consent:

        st.warning(
            "Please enter your name and mobile number and confirm consent."
        )

    else:

        enquiry = (
            f"Hello SRI AI Academy!\n"
            f"Name: {name}\n"
            f"Mobile: {mobile}\n"
            f"Course: {course}\n"
            f"Question: {message}"
        )

        st.session_state["enquiry_url"] = whatsapp(enquiry)

if "enquiry_url" in st.session_state:

    st.link_button(
        "Send enquiry on WhatsApp",
        st.session_state["enquiry_url"],
        type="primary"
    )


# CONTACT DETAILS - BOTTOM OF THE PAGE

st.divider()

st.header("Contact SRI AI Academy")

st.write("Have questions? Connect with us.")

st.write("Phone: +91 9989281864")
st.write("Email: " + EMAIL)

contact = st.columns(4)

with contact[0]:
    st.link_button(
        "WhatsApp",
        whatsapp("Hello SRI AI Academy! I would like course details.")
    )

with contact[1]:
    st.link_button("YouTube", YOUTUBE)

with contact[2]:
    st.link_button("Website", WEBSITE)

with contact[3]:
    st.link_button("Email", f"mailto:{EMAIL}")


# FOOTER

st.divider()

st.caption(
    "© SRI AI Academy • Learn • Create • Apply • Earn"
)
