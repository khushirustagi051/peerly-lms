import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Peerly LMS",
    page_icon="📚",
    layout="wide",
)

PAGE_BG = "#FFEFD3"
CARD_BG = "#FFFEE4"
ACCENT_BG = "#D0ECEA"
SOFT_ACCENT = "#9FD6D2"
TEXT_ACCENT = "#8B7A5E"
TEXT_DARK = "#2b2b2b"
TEXT_BODY = "#4a4133"

st.markdown(
    f"""
    <style>
        :root {{
            --bg-1: {PAGE_BG};
            --card: {CARD_BG};
            --accent: {ACCENT_BG};
            --soft: {SOFT_ACCENT};
            --brown: {TEXT_ACCENT};
            --text-dark: {TEXT_DARK};
            --text-body: {TEXT_BODY};
        }}

        html, body, [data-testid="stAppViewContainer"] {{
            background: linear-gradient(135deg, var(--bg-1) 0%, #fffdf7 100%);
            color: var(--text-dark);
        }}

        /* Force dark text everywhere by default, since the base Streamlit
           theme this is layered on top of assumes light text on dark bg */
        [data-testid="stAppViewContainer"] * {{
            color: var(--text-dark);
        }}

        [data-testid="stSidebar"] {{
            background: linear-gradient(180deg, var(--card) 0%, var(--accent) 100%);
        }}

        [data-testid="stSidebar"] * {{
            color: var(--text-dark) !important;
        }}

        [data-testid="stHeader"] {{
            background: transparent;
        }}

        .block-container {{
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1400px;
        }}

        /* Metrics */
        div[data-testid="stMetric"] > div {{
            background: var(--card);
            border: 1px solid rgba(139, 122, 94, 0.2);
            border-radius: 16px;
            padding: 0.8rem 1rem;
            box-shadow: 0 6px 18px rgba(139, 122, 94, 0.08);
        }}

        div[data-testid="stMetric"] label,
        div[data-testid="stMetricLabel"],
        div[data-testid="stMetricValue"] {{
            color: var(--text-dark) !important;
        }}

        /* Headers / banner */
        .peerly-header {{
            background: linear-gradient(135deg, var(--accent) 0%, var(--soft) 100%);
            border-radius: 20px;
            padding: 1.4rem 1.5rem;
            border: 1px solid rgba(139, 122, 94, 0.14);
            box-shadow: 0 10px 25px rgba(139, 122, 94, 0.08);
        }}

        .peerly-header * {{
            color: var(--text-dark) !important;
        }}

        /* Resource cards */
        .resource-card {{
            background: var(--card);
            border: 1px solid rgba(139, 122, 94, 0.1);
            border-radius: 18px;
            padding: 1rem 1rem 0.8rem;
            box-shadow: 0 8px 20px rgba(139, 122, 94, 0.06);
            margin-bottom: 1rem;
            height: 100%;
        }}

        .resource-card * {{
            color: var(--text-dark);
        }}

        .resource-card p {{
            color: var(--text-body) !important;
        }}

        .resource-badge {{
            display: inline-block;
            background: var(--soft);
            color: #173b3a !important;
            border-radius: 999px;
            padding: 0.3rem 0.7rem;
            font-size: 0.72rem;
            font-weight: 600;
            margin-bottom: 0.7rem;
        }}

        /* Buttons (incl. form submit buttons like Login / Create Account) */
        .stButton > button,
        .stFormSubmitButton > button,
        button[kind="primary"],
        button[kind="secondary"],
        button[kind="formSubmit"] {{
            background: linear-gradient(135deg, var(--brown) 0%, #75614f 100%) !important;
            border: none !important;
            border-radius: 12px;
            padding: 0.55rem 1rem;
            font-weight: 600;
        }}

        .stButton > button *,
        .stButton > button p,
        .stFormSubmitButton > button *,
        .stFormSubmitButton > button p,
        button[kind="primary"] *,
        button[kind="primary"] p,
        button[kind="secondary"] *,
        button[kind="secondary"] p,
        button[kind="formSubmit"] *,
        button[kind="formSubmit"] p {{
            color: #ffffff !important;
        }}

        .stButton > button:hover,
        .stFormSubmitButton > button:hover {{
            background: linear-gradient(135deg, #75614f 0%, var(--brown) 100%) !important;
        }}

        /* Password show/hide eye icon button (rendered inside the input) */
        [data-testid="stTextInput"] button,
        [data-testid="stTextInputRootElement"] button {{
            background: transparent !important;
        }}

        [data-testid="stTextInput"] button svg,
        [data-testid="stTextInputRootElement"] button svg {{
            fill: var(--text-dark) !important;
            color: var(--text-dark) !important;
        }}

        /* Selectbox (e.g. Role) closed state + its dropdown popover.
           The popover is rendered in a portal attached to <body>, outside
           stAppViewContainer, so it needs its own un-scoped rules. */
        div[data-baseweb="select"] > div {{
            background-color: #ffffff !important;
            color: var(--text-dark) !important;
            border-color: rgba(139, 122, 94, 0.3) !important;
        }}

        div[data-baseweb="select"] * {{
            color: var(--text-dark) !important;
        }}

        div[data-baseweb="popover"] {{
            background-color: #ffffff !important;
        }}

        div[data-baseweb="popover"] li,
        div[data-baseweb="popover"] div,
        ul[role="listbox"] li {{
            background-color: #ffffff !important;
            color: var(--text-dark) !important;
        }}

        ul[role="listbox"] li:hover {{
            background-color: var(--accent) !important;
        }}

        .stDownloadButton > button {{
            background: linear-gradient(135deg, var(--soft) 0%, var(--accent) 100%);
            color: #173b3a !important;
            border: 1px solid rgba(139, 122, 94, 0.15);
            border-radius: 12px;
            font-weight: 600;
        }}

        .stDownloadButton > button * {{
            color: #173b3a !important;
        }}

        /* Tabs */
        .stTabs [role="tablist"] button[role="tab"] {{
            color: var(--brown) !important;
            font-weight: 600;
        }}

        .stTabs [role="tablist"] button[role="tab"] p {{
            color: var(--brown) !important;
        }}

        .stTabs [role="tablist"] button[aria-selected="true"] {{
            color: var(--text-dark) !important;
            border-bottom-color: var(--brown) !important;
        }}

        /* Form labels, text inputs, selectboxes, textareas */
        label, .stTextInput label, .stSelectbox label, .stTextArea label,
        .stFileUploader label, .stRadio label {{
            color: var(--text-dark) !important;
        }}

        .stTextInput input, .stTextArea textarea {{
            color: var(--text-dark) !important;
            background-color: #ffffff !important;
        }}

        .stSelectbox div[data-baseweb="select"] > div {{
            color: var(--text-dark) !important;
            background-color: #ffffff !important;
        }}

        /* Radio / navigation options in sidebar */
        [data-testid="stSidebar"] .stRadio label p {{
            color: var(--text-dark) !important;
        }}

        /* Captions */
        [data-testid="stCaptionContainer"], .stCaption, small {{
            color: var(--text-body) !important;
        }}

        /* Info / success / warning boxes: keep their own readable text */
        div[data-testid="stAlert"] p {{
            color: var(--text-dark) !important;
        }}

        /* File uploader drop zone text */
        [data-testid="stFileUploaderDropzoneInstructions"] * {{
            color: var(--text-dark) !important;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

if "users" not in st.session_state:
    st.session_state.users = {
        "student@peerly.com": {
            "name": "Aisha Sharma",
            "role": "Student",
            "password": "student123",
        },
        "teacher@peerly.com": {
            "name": "Rohit Mehta",
            "role": "Teacher",
            "password": "teacher123",
        },
        "admin@peerly.com": {
            "name": "Admin Peerly",
            "role": "Admin",
            "password": "admin123",
        },
    }

if "materials" not in st.session_state:
    st.session_state.materials = [
        {
            "title": "Data Structures Notes",
            "type": "Notes",
            "course": "DSA",
            "uploaded_by": "Rohit Mehta",
            "date": "2026-08-15",
            "description": "Comprehensive notes covering arrays, stacks, queues, and linked lists.",
            "file_name": "dsa_notes.pdf",
            "content": b"Sample notes content",
            "mime": "application/pdf",
        },
        {
            "title": "Operating Systems Mid-Semester Paper",
            "type": "Test Papers",
            "course": "Operating Systems",
            "uploaded_by": "Rohit Mehta",
            "date": "2026-08-12",
            "description": "Mid-semester question paper with answer key included.",
            "file_name": "os_testpaper.pdf",
            "content": b"Sample test paper content",
            "mime": "application/pdf",
        },
        {
            "title": "Python Programming PYQ 2024",
            "type": "PYQs",
            "course": "Python Programming",
            "uploaded_by": "Admin Peerly",
            "date": "2026-08-10",
            "description": "Previous year questions with recommended solving pattern.",
            "file_name": "python_pyq_2024.pdf",
            "content": b"Sample PYQ content",
            "mime": "application/pdf",
        },
    ]

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = None


def login_user(email, password):
    user = st.session_state.users.get(email.lower())
    if user and user["password"] == password:
        st.session_state.logged_in = True
        st.session_state.current_user = user
        return True
    return False


def signup_user(name, email, password, role):
    email_key = email.lower().strip()
    if email_key in st.session_state.users:
        st.error("This email is already registered. Please log in instead.")
        return False

    if not name.strip() or not email_key or not password:
        st.error("Please fill all signup fields.")
        return False

    st.session_state.users[email_key] = {
        "name": name.strip(),
        "role": role,
        "password": password,
    }
    st.session_state.logged_in = True
    st.session_state.current_user = st.session_state.users[email_key]
    st.success("Account created successfully!")
    return True


def add_material(title, material_type, course, uploaded_by, description, uploaded_files):
    if not uploaded_files:
        st.warning("Please choose at least one file before uploading.")
        return

    for file in uploaded_files:
        st.session_state.materials.append(
            {
                "title": title or file.name,
                "type": material_type,
                "course": course,
                "uploaded_by": uploaded_by,
                "date": datetime.now().strftime("%Y-%m-%d"),
                "description": description or "Uploaded via Peerly LMS",
                "file_name": file.name,
                "content": file.getvalue(),
                "mime": file.type or "application/octet-stream",
            }
        )

    st.success(f"{len(uploaded_files)} resource(s) uploaded successfully.")


def filter_materials(material_type):
    if material_type == "All":
        return st.session_state.materials
    return [item for item in st.session_state.materials if item["type"] == material_type]


def render_resource_card(item):
    st.markdown(
        f"""
        <div class="resource-card">
            <div class="resource-badge">{item['type']}</div>
            <h4 style='margin: 0 0 0.35rem 0; color: {TEXT_DARK};'>{item['title']}</h4>
            <p style='margin: 0; color: {TEXT_BODY};'>{item['course']} · {item['uploaded_by']}</p>
            <p style='margin-top: 0.7rem; color: {TEXT_BODY};'>{item['description']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def logout():
    st.session_state.logged_in = False
    st.session_state.current_user = None
    st.rerun()


if not st.session_state.logged_in:
    st.markdown(
        f"""
        <div class="peerly-header">
            <h1 style='margin: 0; color: {TEXT_DARK};'>📚 Peerly LMS</h1>
            <p style='margin: 0.5rem 0 0 0; color: {TEXT_BODY};'>Learn, revise, and share course material in one place.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    tab_login, tab_signup = st.tabs(["Login", "Sign Up"])

    with tab_login:
        with st.form("login_form"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Login", use_container_width=True)

            if submit:
                if login_user(email, password):
                    st.rerun()
                else:
                    st.error("Invalid email or password.")

    with tab_signup:
        with st.form("signup_form"):
            name = st.text_input("Full Name")
            email = st.text_input("Email")
            role = st.selectbox("Role", ["Student", "Teacher", "Admin"])
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Create Account", use_container_width=True)

            if submit:
                signup_user(name, email, password, role)
                if st.session_state.logged_in:
                    st.rerun()

    st.write("")
    st.info("Demo accounts: student@peerly.com / student123 | teacher@peerly.com / teacher123 | admin@peerly.com / admin123")
    st.stop()


st.sidebar.title("Peerly")
st.sidebar.caption("Learning Management System")
st.sidebar.write(f"**User:** {st.session_state.current_user['name']}")
st.sidebar.write(f"**Role:** {st.session_state.current_user['role']}")

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Upload", "Library", "My Uploads", "Notes", "Test Papers", "PYQs"],
)

st.sidebar.divider()
if st.sidebar.button("Refresh"):
    st.rerun()
if st.sidebar.button("Logout"):
    logout()

st.markdown(
    f"""
    <div class="peerly-header">
        <h1 style='margin: 0; color: {TEXT_DARK};'>📚 Peerly LMS</h1>
        <p style='margin: 0.5rem 0 0 0; color: {TEXT_BODY};'>Your digital study hub for classes, notes, tests, and previous-year papers.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")

if menu == "Dashboard":
    total_items = len(st.session_state.materials)
    notes_count = len([m for m in st.session_state.materials if m["type"] == "Notes"])
    test_count = len([m for m in st.session_state.materials if m["type"] == "Test Papers"])
    pyq_count = len([m for m in st.session_state.materials if m["type"] == "PYQs"])

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Total resources", total_items)
    with c2:
        st.metric("Notes", notes_count)
    with c3:
        st.metric("Test Papers", test_count)
    with c4:
        st.metric("PYQs", pyq_count)

    st.subheader("Recent uploads")
    recent = sorted(st.session_state.materials, key=lambda x: x["date"], reverse=True)[:4]
    for item in recent:
        render_resource_card(item)

    st.subheader("Overview")
    col1, col2 = st.columns(2)
    with col1:
        st.info("Students can access notes, PYQs, and test papers anytime for revision and exam preparation.")
    with col2:
        st.success("Teachers and admins can upload academic materials and keep the learning library organized.")

elif menu == "Upload":
    if st.session_state.current_user["role"] not in ["Teacher", "Admin"]:
        st.warning("Only teachers and admins can upload documents.")
    else:
        st.header("Upload learning material")
        with st.form("upload_form", clear_on_submit=True):
            col1, col2 = st.columns(2)
            with col1:
                title = st.text_input("Resource title")
                material_type = st.selectbox(
                    "Resource type",
                    ["Notes", "Test Papers", "PYQs", "Assignments", "Reference Material"],
                )
                course = st.text_input("Course / Subject")
            with col2:
                uploaded_by = st.text_input("Uploaded by", value=st.session_state.current_user["name"])
                description = st.text_area("Description")

            uploaded_files = st.file_uploader(
                "Choose files",
                type=["pdf", "docx", "pptx", "txt", "png", "jpg", "jpeg"],
                accept_multiple_files=True,
            )

            submitted = st.form_submit_button("Upload to Peerly", use_container_width=True)
            if submitted:
                add_material(title, material_type, course, uploaded_by, description, uploaded_files)

elif menu == "Library":
    st.header("Resource library")
    filter_choice = st.selectbox(
        "Filter by type",
        ["All", "Notes", "Test Papers", "PYQs", "Assignments", "Reference Material"],
    )
    items = filter_materials(filter_choice)

    if not items:
        st.info("No materials found in this category.")
    else:
        cols = st.columns(3)
        for index, item in enumerate(items):
            with cols[index % 3]:
                render_resource_card(item)
                st.caption(f"Uploaded by {item['uploaded_by']} on {item['date']}")
                st.download_button(
                    label="Download",
                    data=item["content"],
                    file_name=item["file_name"],
                    mime=item["mime"],
                    key=f"download-{index}-{item['file_name']}",
                )

elif menu == "My Uploads":
    st.header("My uploads")
    my_uploads = [
        item for item in st.session_state.materials if item["uploaded_by"] == st.session_state.current_user["name"]
    ]
    if not my_uploads:
        st.info("You have not uploaded any resource yet.")
    else:
        for item in my_uploads:
            render_resource_card(item)
            st.download_button(
                label=f"Download {item['file_name']}",
                data=item["content"],
                file_name=item["file_name"],
                mime=item["mime"],
                key=f"my-upload-{item['file_name']}",
            )

elif menu == "Notes":
    st.header("Study notes")
    notes = [item for item in st.session_state.materials if item["type"] == "Notes"]
    if not notes:
        st.info("No notes uploaded yet.")
    else:
        for item in notes:
            render_resource_card(item)
            st.download_button(
                label=f"Download {item['file_name']}",
                data=item["content"],
                file_name=item["file_name"],
                mime=item["mime"],
                key=f"download-note-{item['file_name']}",
            )

elif menu == "Test Papers":
    st.header("Test papers")
    tests = [item for item in st.session_state.materials if item["type"] == "Test Papers"]
    if not tests:
        st.info("No test papers uploaded yet.")
    else:
        for item in tests:
            render_resource_card(item)
            st.download_button(
                label=f"Download {item['file_name']}",
                data=item["content"],
                file_name=item["file_name"],
                mime=item["mime"],
                key=f"download-test-{item['file_name']}",
            )

elif menu == "PYQs":
    st.header("Previous year questions")
    pyqs = [item for item in st.session_state.materials if item["type"] == "PYQs"]
    if not pyqs:
        st.info("No PYQs uploaded yet.")
    else:
        for item in pyqs:
            render_resource_card(item)
            st.download_button(
                label=f"Download {item['file_name']}",
                data=item["content"],
                file_name=item["file_name"],
                mime=item["mime"],
                key=f"download-pyq-{item['file_name']}",
            )

st.caption("Peerly LMS · Built for coursework, revision, and academic collaboration")