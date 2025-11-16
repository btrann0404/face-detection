import streamlit as st
import os
import shutil
from PIL import Image
from face_detection import detect_face
from streamlit_app.utils import load_known_faces_cached

def show_manage_database():
    st.markdown("## Manage Face Database")
    st.markdown("All changes are saved permanently. Uses a separate database folder that won't modify your original project files.")
    
    app_database_folder = "app_database"
    original_preset_folder = "4CelebritiesPreset"
    
    if not os.path.exists(app_database_folder):
        os.makedirs(app_database_folder)
        st.info(f"Created app database folder: {app_database_folder}")
    
    app_person_folders = []
    if os.path.exists(app_database_folder):
        app_person_folders = [f for f in os.listdir(app_database_folder) 
                             if os.path.isdir(os.path.join(app_database_folder, f)) and not f.startswith('.')]
        app_person_folders.sort()
    
    original_person_folders = []
    if os.path.exists(original_preset_folder):
        original_person_folders = [f for f in os.listdir(original_preset_folder) 
                                  if os.path.isdir(os.path.join(original_preset_folder, f)) and not f.startswith('.')]
        original_person_folders.sort()
    
    all_person_folders = app_person_folders + original_person_folders
    
    if 'db_changed' not in st.session_state:
        st.session_state.db_changed = False
    if 'expanded_person' not in st.session_state:
        st.session_state.expanded_person = None
    if 'show_add_person' not in st.session_state:
        st.session_state.show_add_person = False
    
    with st.expander("View All People and Images", expanded=True):
        st.markdown("### Add New Person")
        col1, col2 = st.columns([2, 1])
        
        with col1:
            new_person_name = st.text_input(
                "Person Name",
                value=st.session_state.get("new_person_input", ""),
                placeholder="e.g., John Doe",
                help="Enter the name of the person to add",
                key="new_person_input"
            )
        
        with col2:
            uploaded_images_new = st.file_uploader(
                "Upload Face Images",
                type=['jpg', 'jpeg', 'png'],
                accept_multiple_files=True,
                help="Upload face images",
                key="upload_new_person",
                label_visibility="collapsed"
            )
        
        if st.button("Add Person", type="primary", key="add_person_btn"):
            if not new_person_name:
                st.error("Please enter a person name")
            elif not uploaded_images_new:
                st.error("Please upload at least one image")
            else:
                safe_name = "".join(c for c in new_person_name if c.isalnum() or c in (' ', '-', '_')).strip()
                safe_name = safe_name.replace(' ', '_')
                
                if not safe_name:
                    st.error("Invalid person name")
                else:
                    person_folder = os.path.join(app_database_folder, safe_name)
                    
                    if os.path.exists(person_folder):
                        st.warning(f"Person '{safe_name}' already exists.")
                    else:
                        os.makedirs(person_folder, exist_ok=True)
                        success_count = 0
                        failed_count = 0
                        
                        for uploaded_file in uploaded_images_new:
                            try:
                                temp_path = f"temp_add_{uploaded_file.name}"
                                image = Image.open(uploaded_file).convert("RGB")
                                image.save(temp_path)
                                
                                face_tensor = detect_face(temp_path)
                                if face_tensor is None:
                                    st.warning(f"No face detected in {uploaded_file.name}. Skipping.")
                                    failed_count += 1
                                    os.remove(temp_path)
                                    continue
                                
                                dest_path = os.path.join(person_folder, uploaded_file.name)
                                image.save(dest_path)
                                success_count += 1
                                os.remove(temp_path)
                            except Exception as e:
                                st.error(f"Error processing {uploaded_file.name}: {e}")
                                failed_count += 1
                        
                        if success_count > 0:
                            st.success(f"Added person '{safe_name}' with {success_count} image(s)")
                            load_known_faces_cached.clear()
                            st.session_state.new_person_input = ""
                            st.session_state.upload_new_person = None
                            st.rerun()
                        if failed_count > 0:
                            st.warning(f"{failed_count} image(s) failed to process")
        
        st.markdown("---")
        
        if not all_person_folders:
            st.info("No people in the database yet. Add someone above!")
        else:
            if app_person_folders:
                st.markdown(f"### Your Database ({len(app_person_folders)} person(s)) - Editable")
            
            if original_person_folders:
                st.markdown(f"### Original Preset ({len(original_person_folders)} person(s)) - Read Only")
            
            for person_name in all_person_folders:
                is_from_app_db = person_name in app_person_folders
                if is_from_app_db:
                    person_path = os.path.join(app_database_folder, person_name)
                    is_readonly = False
                else:
                    person_path = os.path.join(original_preset_folder, person_name)
                    is_readonly = True
                images = [f for f in os.listdir(person_path) 
                         if f.lower().endswith(('.jpg', '.jpeg', '.png')) and not f.startswith('.')]
                
                person_key = f"person_{person_name}"
                is_expanded = st.session_state.get(f"expanded_{person_key}", False)
                
                if is_readonly:
                    header_col1, header_col2 = st.columns([5, 1])
                    readonly_label = " (Read-only)"
                else:
                    header_col1, header_col2, header_col3, header_col4, header_col5 = st.columns([3, 1, 1, 1, 1])
                    readonly_label = ""
                
                with header_col1:
                    if st.button(f"{person_name}{readonly_label} ({len(images)} images)", 
                                key=f"expand_{person_key}", use_container_width=True):
                        st.session_state[f"expanded_{person_key}"] = not st.session_state.get(f"expanded_{person_key}", False)
                        st.rerun()
                
                if not is_readonly:
                    with header_col2:
                        if st.button("Rename", key=f"rename_btn_{person_key}", help="Rename person"):
                            st.session_state[f"rename_mode_{person_key}"] = True
                            st.rerun()
                    
                    with header_col3:
                        if st.button("Add", key=f"add_img_btn_{person_key}", help="Add images"):
                            st.session_state[f"add_img_mode_{person_key}"] = True
                            st.rerun()
                    
                    with header_col4:
                        if st.button("Remove", key=f"remove_img_btn_{person_key}", help="Remove images"):
                            st.session_state[f"remove_img_mode_{person_key}"] = True
                            st.rerun()
                    
                    with header_col5:
                        if st.button("Delete", key=f"delete_btn_{person_key}", help="Delete person"):
                            st.session_state[f"delete_mode_{person_key}"] = True
                            st.rerun()
                else:
                    with header_col2:
                        st.caption("Read-only")
                
                if st.session_state.get(f"expanded_{person_key}", False):
                    if is_readonly:
                        st.info("This person is from the original preset database and is read-only. Add people to your own database to edit them.")
                    
                    if not is_readonly and st.session_state.get(f"rename_mode_{person_key}", False):
                        rename_col1, rename_col2 = st.columns([3, 1])
                        with rename_col1:
                            new_name = st.text_input(
                                "New Name",
                                value=person_name,
                                key=f"rename_input_{person_key}"
                            )
                        with rename_col2:
                            if st.button("Save", key=f"save_rename_{person_key}"):
                                if new_name and new_name != person_name:
                                    safe_new_name = "".join(c for c in new_name if c.isalnum() or c in (' ', '-', '_')).strip()
                                    safe_new_name = safe_new_name.replace(' ', '_')
                                    if safe_new_name:
                                        new_person_path = os.path.join(app_database_folder, safe_new_name)
                                        if not os.path.exists(new_person_path):
                                            try:
                                                os.rename(person_path, new_person_path)
                                                st.success(f"Renamed to '{safe_new_name}'")
                                                load_known_faces_cached.clear()
                                                st.session_state[f"rename_mode_{person_key}"] = False
                                                st.rerun()
                                            except Exception as e:
                                                st.error(f"Error: {e}")
                                        else:
                                            st.error("Name already exists")
                                else:
                                    st.session_state[f"rename_mode_{person_key}"] = False
                                    st.rerun()
                            if st.button("Cancel", key=f"cancel_rename_{person_key}"):
                                st.session_state[f"rename_mode_{person_key}"] = False
                                st.rerun()
                    
                    elif not is_readonly and st.session_state.get(f"add_img_mode_{person_key}", False):
                        uploaded_add = st.file_uploader(
                            "Upload images to add",
                            type=['jpg', 'jpeg', 'png'],
                            accept_multiple_files=True,
                            key=f"upload_add_{person_key}"
                        )
                        col1, col2 = st.columns([1, 1])
                        with col1:
                            if st.button("Add Images", key=f"save_add_{person_key}"):
                                if uploaded_add:
                                    success_count = 0
                                    failed_count = 0
                                    for uploaded_file in uploaded_add:
                                        try:
                                            temp_path = f"temp_add_{uploaded_file.name}"
                                            image = Image.open(uploaded_file).convert("RGB")
                                            image.save(temp_path)
                                            face_tensor = detect_face(temp_path)
                                            if face_tensor is None:
                                                st.warning(f"No face detected in {uploaded_file.name}")
                                                failed_count += 1
                                                os.remove(temp_path)
                                                continue
                                            dest_path = os.path.join(person_path, uploaded_file.name)
                                            if os.path.exists(dest_path):
                                                base, ext = os.path.splitext(uploaded_file.name)
                                                counter = 1
                                                while os.path.exists(dest_path):
                                                    dest_path = os.path.join(person_path, f"{base}_{counter}{ext}")
                                                    counter += 1
                                            image.save(dest_path)
                                            success_count += 1
                                            os.remove(temp_path)
                                        except Exception as e:
                                            st.error(f"Error: {e}")
                                            failed_count += 1
                                    if success_count > 0:
                                        st.success(f"Added {success_count} image(s)")
                                        load_known_faces_cached.clear()
                                        st.session_state[f"add_img_mode_{person_key}"] = False
                                        st.rerun()
                                    if failed_count > 0:
                                        st.warning(f"{failed_count} image(s) failed")
                                else:
                                    st.error("Please upload images")
                        with col2:
                            if st.button("Cancel", key=f"cancel_add_{person_key}"):
                                st.session_state[f"add_img_mode_{person_key}"] = False
                                st.rerun()
                    
                    elif not is_readonly and st.session_state.get(f"remove_img_mode_{person_key}", False):
                        if images:
                            selected_remove = st.multiselect(
                                "Select images to remove",
                                images,
                                key=f"select_remove_{person_key}"
                            )
                            col1, col2 = st.columns([1, 1])
                            with col1:
                                if st.button("Remove Selected", key=f"save_remove_{person_key}"):
                                    if selected_remove:
                                        removed = 0
                                        for img_name in selected_remove:
                                            try:
                                                os.remove(os.path.join(person_path, img_name))
                                                removed += 1
                                            except Exception as e:
                                                st.error(f"Error: {e}")
                                        if removed > 0:
                                            st.success(f"Removed {removed} image(s)")
                                            load_known_faces_cached.clear()
                                            st.session_state[f"remove_img_mode_{person_key}"] = False
                                            st.rerun()
                                    else:
                                        st.error("Select images to remove")
                            with col2:
                                if st.button("Cancel", key=f"cancel_remove_{person_key}"):
                                    st.session_state[f"remove_img_mode_{person_key}"] = False
                                    st.rerun()
                        else:
                            st.info("No images to remove")
                            if st.button("Cancel", key=f"cancel_remove_empty_{person_key}"):
                                st.session_state[f"remove_img_mode_{person_key}"] = False
                                st.rerun()
                    
                    elif not is_readonly and st.session_state.get(f"delete_mode_{person_key}", False):
                        st.warning(f"This will permanently delete '{person_name}' and all {len(images)} images")
                        confirm = st.text_input(
                            f"Type '{person_name}' to confirm",
                            key=f"confirm_delete_{person_key}"
                        )
                        col1, col2 = st.columns([1, 1])
                        with col1:
                            if st.button("Delete", type="primary", key=f"save_delete_{person_key}"):
                                if confirm == person_name:
                                    try:
                                        shutil.rmtree(person_path)
                                        st.success(f"Deleted '{person_name}'")
                                        load_known_faces_cached.clear()
                                        st.rerun()
                                    except Exception as e:
                                        st.error(f"Error: {e}")
                                else:
                                    st.error("Confirmation doesn't match")
                        with col2:
                            if st.button("Cancel", key=f"cancel_delete_{person_key}"):
                                st.session_state[f"delete_mode_{person_key}"] = False
                                st.rerun()
                    
                    else:
                        if images:
                            cols = st.columns(min(4, len(images)))
                            for idx, img_name in enumerate(images[:16]):
                                with cols[idx % 4]:
                                    img_path = os.path.join(person_path, img_name)
                                    try:
                                        img = Image.open(img_path)
                                        st.image(img, caption=img_name[:25], use_container_width=True)
                                    except Exception as e:
                                        st.error(f"Error: {e}")
                            if len(images) > 16:
                                st.info(f"... and {len(images) - 16} more images")
                        else:
                            st.info("No images in this folder")

