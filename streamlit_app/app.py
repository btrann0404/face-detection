import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from streamlit_app.utils import apply_custom_styles
from streamlit_app.views import home, test_photo, manage_database, evaluation_results, about

st.set_page_config(
    page_title="Face Detection & Recognition",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_custom_styles()

def main():
    if 'page' not in st.session_state:
        st.session_state.page = None
    
    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Select page:",
        ["Home", "Test Recognition", "Manage Database", "Evaluation Results", "About"]
    )
    
    if st.session_state.get('page') == "Test Recognition":
        page = "Test Recognition"
        st.session_state.page = None
    
    if page != "Home":
        st.markdown('<h1 class="main-header">Face Detection & Recognition</h1>', unsafe_allow_html=True)
        st.markdown('<p class="sub-header">Upload photos to test face recognition against known faces</p>', unsafe_allow_html=True)
    
    if page == "Home":
        home.show_home()
    elif page == "Test Recognition":
        test_photo.show_test_photo()
    elif page == "Manage Database":
        manage_database.show_manage_database()
    elif page == "Evaluation Results":
        evaluation_results.show_evaluation_results()
    elif page == "About":
        about.show_about()

if __name__ == "__main__":
    main()

