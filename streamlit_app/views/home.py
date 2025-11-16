import streamlit as st
import os
from streamlit_app.utils import apply_custom_styles

def show_home():
    st.markdown("""
    <div style='text-align: center; padding: 3rem 0;'>
        <h1 style='font-size: 3.5rem; font-weight: 700; margin-bottom: 1rem; color: #1f77b4;'>
            Face Detection & Recognition
        </h1>
        <p style='font-size: 1.5rem; color: #666; margin-bottom: 2rem;'>
            Upload photos to test face recognition against known faces
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Try Face Recognition", type="primary", use_container_width=True, 
                    key="cta_button", help="Go to test recognition page"):
            st.session_state.page = "Test Recognition"
            st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style='text-align: center; padding: 2rem 0; color: #999; font-size: 0.9rem;'>
        Scroll to learn more
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("## How It Works")