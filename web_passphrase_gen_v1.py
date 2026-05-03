import streamlit as st
import random
import string
import urllib.request

# --- NEW: The Auto-Fetching Dictionary ---
# @st.cache_data is Streamlit magic. It tells the app: 
# "Only run this function once, save the result, and don't download it again!"
@st.cache_data
def load_words():
    # A secure link to a popular, safe, developer-standard English word list
    url = "https://raw.githubusercontent.com/first20hours/google-10000-english/master/google-10000-english-no-swears.txt"
    
    # Reach out to the internet and read the file
    response = urllib.request.urlopen(url)
    
    # Decode the text from the web and split it into a list of words
    all_words = response.read().decode('utf-8').splitlines()
    
    # Filter out tiny words (like "a" or "to") to make the passphrases stronger
    valid_words = [word for word in all_words if len(word) >= 4]
    
    # Return exactly the top 1000 words!
    return valid_words[:1000] 

# Load our massive new dictionary
WORD_LIST = load_words()

# --- USER INTERFACE ---
st.set_page_config(page_title="Custom Passphrase Generator", page_icon="🔐")

st.title("🔐 Ultimate Passphrase Generator")
# Notice we added len(WORD_LIST) so the app dynamically tells you exactly how many words it has!
st.write(f"Generate highly secure passphrases using a dynamically loaded dictionary of {len(WORD_LIST)} words.")

col1, col2 = st.columns(2)

with col1:
    num_words = st.number_input("Number of Words:", min_value=1, max_value=10, value=3)
    separator = st.text_input("Special Character Separator:", value="-")
    cap_style = st.selectbox("Capitalization Style:", ["lowercase", "UPPERCASE", "Title Case"])

with col2:
    number_position = st.radio("Include a Random Number:", ["none", "prefix", "suffix"])
    if number_position != "none":
        num_digits = st.number_input("How many digits?", min_value=1, max_value=10, value=3)
    else:
        num_digits = 0 

# --- LOGIC ---
if st.button("Generate Passphrase", type="primary"):
    chosen_words = random.choices(WORD_LIST, k=num_words)
    
    if cap_style == "UPPERCASE":
        chosen_words = [word.upper() for word in chosen_words]
    elif cap_style == "Title Case":
        chosen_words = [word.capitalize() for word in chosen_words]
        
    passphrase = separator.join(chosen_words)
    
    if number_position != "none":
        random_num = "".join(random.choices(string.digits, k=num_digits)) 
        if number_position == "prefix":
            passphrase = f"{random_num}{separator}{passphrase}"
        elif number_position == "suffix":
            passphrase = f"{passphrase}{separator}{random_num}"
            
    st.subheader("Your Secure Passphrase:")
    st.code(passphrase, language="text")