# import streamlit as st

# st.title("Input your files", anchor=False)
# st.divider()

# images = st.file_uploader("Enter images", type=['jpg','jpeg','png'], accept_multiple_files = True)

# if images:
#    cols = st.columns(len(images))


#    for i  , img in enumerate(images):
#         with cols[i]:
#             st.image(img)


import streamlit as st;

images =st.file_uploader("Ener your image", type=["jpg","jpeg","png"],accept_multiple_files=True)

if images:
   cols = st.columns(len(images))

   for i , img in  enumerate(images):
    with cols[i]:
        st.image(img)


