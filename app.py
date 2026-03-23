import streamlit as st

st.title("Gallery")

if "animals" not in st.session_state:
    st.session_state.animals = []

st.header("Add New")
name = st.text_input("Name of animal")
description = st.text_area("Description")
image_url = st.text_input("URL of image")

if st.button("Add"):
    if name and description and image_url:
        st.session_state.animals.append({
            "name": name,
            "description": description,
            "image": image_url
        })
        st.success("Added!")
        st.rerun() # Обновява страницата веднага, за да се появи новото животно
    else:
        st.warning("Enter all fields")

if st.session_state.animals:
    st.header("Remove")
    # Използваме list comprehension за по-чист код
    names = [a["name"] for a in st.session_state.animals]
    remove_name = st.selectbox("Choose animal to remove", names)
    
    if st.button("Remove"):
        for a in st.session_state.animals:
            if a["name"] == remove_name:
                st.session_state.animals.remove(a)
                break
        st.success("Removed!")
        st.rerun() # Важно: презарежда интерфейса, за да изчезне името от списъка веднага

st.header("Gallery")
if st.session_state.animals:
    cols = st.columns(3)
    for idx, animal in enumerate(st.session_state.animals):
        with cols[idx % 3]:
            st.subheader(animal["name"])
            # КОРЕКЦИЯ: Параметърът е 'use_container_width', а не 'use_colum_width'
            st.image(animal["image"], use_container_width=True)
            st.write(animal["description"])
else:
    st.info("Gallery is empty")
