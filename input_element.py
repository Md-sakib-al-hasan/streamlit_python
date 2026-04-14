# import streamlit as st

# st.title("Input your Informations",anchor=False)
# st.divider()

# name = st.text_input("Enter your name")
# st.write("Your name is :",name)

# st.divider()
# age = st.number_input("Enter you age", value=None, placeholder="Type your age .." )
# st.write("you age is ", age)

# pressed = st.button("Enter your confram") 


# if pressed :
#     st.write(f"your name is {name} and age {age}")


import streamlit as st

# st.title("Enter your infromations")
# st.divider()
# name = st.text_input("Enter your name:",placeholder="sakib al hasa")
# password = st.text_input("Enter your password", type="password", placeholder="Enter your password")
# age = st.number_input("Enter your  age",placeholder="Enter your age", value=None)
# pressed = st.button("confram that ", type="primary")

# if pressed :
#     st.write(f"you name is the {name} and age {age} you are succrsffu crate your account you passwrod is {password}")


selection = st.selectbox("Chonces your profession", ["studne","serxz"],index=1, accept_new_options= True)
multiplseletions = st.multiselect("chocise you skilles", ["human","gl"],)
st.write(selection)