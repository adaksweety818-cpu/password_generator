import streamlit as st
import string
import random

# --- Page Configuration ---
st.set_page_config(page_title="Strong Password Generator", page_icon="🔐", layout="centered")

# --- Title ---
st.markdown("<h1 style='text-align: center;'>🔐 Strong Password Generator</h1>", unsafe_allow_html=True)
st.markdown("### Generate secure, random passwords with customizable settings.")

st.divider()

# --- Sidebar Settings ---
with st.sidebar:
    st.header("⚙️ Settings")
    length = st.slider("Password Length", min_value=4, max_value=64, value=12)

    st.write("Character Types:")
    use_upper = st.checkbox("🔠 Uppercase Letters", value=True)
    use_lower = st.checkbox("🔡 Lowercase Letters", value=True)
    use_digits = st.checkbox("🔢 Digits", value=True)
    use_symbols = st.checkbox("🔣 Symbols", value=True)

# --- Helper Functions ---
def generate_password(length, upper, lower, digits, symbols):
    all_chars = ""
    guaranteed = []

    if lower:
        all_chars += string.ascii_lowercase
        guaranteed.append(random.choice(string.ascii_lowercase))
    if upper:
        all_chars += string.ascii_uppercase
        guaranteed.append(random.choice(string.ascii_uppercase))
    if digits:
        all_chars += string.digits
        guaranteed.append(random.choice(string.digits))
    if symbols:
        all_chars += string.punctuation
        guaranteed.append(random.choice(string.punctuation))

    if not all_chars or length < len(guaranteed):
        return ""

    # Fill the rest of the password length
    remaining = [random.choice(all_chars) for _ in range(length - len(guaranteed))]
    password = guaranteed + remaining
    random.shuffle(password)
    return ''.join(password)

def get_strength(password):
    complexity = sum([
        any(c in string.ascii_lowercase for c in password),
        any(c in string.ascii_uppercase for c in password),
        any(c in string.digits for c in password),
        any(c in string.punctuation for c in password),
    ])
    if len(password) >= 12 and complexity == 4:
        return "🟢 Strong"
    elif len(password) >= 8 and complexity >= 3:
        return "🟡 Moderate"
    else:
        return "🔴 Weak"

# --- Main Interface ---
st.subheader("🛠️ Generate Password")

col1, col2 = st.columns([1, 3])
with col1:
    generate_btn = st.button("🚀 Generate", use_container_width=True)

with col2:
    copy_btn = st.button("📋 Copy to Clipboard", use_container_width=True)

# --- Password Result ---
if 'password' not in st.session_state:
    st.session_state['password'] = ""

if generate_btn:
    pwd = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
    if pwd:
        st.session_state['password'] = pwd
    else:
        st.error("❌ Please select at least one character type and ensure length is valid.")

if copy_btn:
    if st.session_state['password']:
        st.toast("Copied to clipboard!", icon="✅")
        st.code(st.session_state['password'], language="text")
        st.write(f"Password Strength: **{get_strength(st.session_state['password'])}**")
        st.write("")  # Spacer
        st.markdown(f"""<script>
        navigator.clipboard.writeText("{st.session_state['password']}");
        </script>""", unsafe_allow_html=True)
    else:
        st.warning("⚠️ No password to copy. Generate one first.")

# --- Show Password ---
if st.session_state['password']:
    st.code(st.session_state['password'], language="text")
    st.write(f"Password Strength: **{get_strength(st.session_state['password'])}**")
