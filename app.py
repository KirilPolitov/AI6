import streamlit as st
st.title("galery")
if "animals" not in st.session_state:
  st.session_state.animals = []
st.header("add new")
name = st.text_input("name of animal")
description = st.text_area("description")
image_url = st.text_input("URL of image")
if st.button("add"):
  if name and description and image_url:
    st.session_state.animals.append({
      "name" : name,
      "description" : description,
      "image" : image_url
    })
    st.success("added")
  else:
    st.warning("enter all fields")
if st.session_state.animals:
  st.header("remove")
  names = []
  for a in st.session_state.animals:
    names.append(a["name"])
  remove_name = st.selectbox("choose animal to remove", names)
  if st.button("remove"):
    for a in st.session_state.animals:
      if a["name"] == remove_name:
        st.session_state.animals.remove(a)
        break
    st.success("removed")
st.header("galery")
if st.session_state.animals:
  cols = st.columns(3)
  for idx, animal in enumerate(st.session_state.animals):
    with cols[idx % 3]:
      st.subheader(animal["name"])
      st.image(animal["image"], use_colum_width=True)
      st.write(animal["description"])
else:
  st.info("galery is empty")
