# import streamlit as st

# # st.title("My Favourite Animals")
# # st.subheader("Penguins")

# # st.write("Penguins are flightless birds")
# # st.write("I've seen 3")

# # name = st.text_input("What is your name? ")

# # if name:
# #     st.write(f"Hello, {name}!")

# # st.title('Doorbell')

# # if st.button('Press the doorbell'):
# #     st.write('Ding Dong! Someone is at the door.')

# # st.title('Tea or Coffee?')

# # if st.button('Tea'):
# #     st.write('You chose Tea! How many sugars?')

# # if st.button('Coffee'):
# #     st.write('You chose Coffee! How dark do you like it?')

# # points = 0

# # st.write(f'Points: {points}')

# # if st.button('Add Point'):
# #     st.session_state.points += 1

# # st.write(f'Points: {st.session_state.points}')

# # if 'points' not in st.session_state:
# #     st.session_state.points = 0

# # PRACTISE — adapt the counter to represent health starting at 100.
# # Add a button that subtracts 10 health each time it is clicked.
 
# # CHALLENGE — stop health falling below zero.
 
 
# # st.title("Health Counter")
 
# # if "health" not in st.session_state:
# #     st.session_state.health = 100
 
# # if "isDead" not in st.session_state:
# #     st.session_state.isDead = False
 
# # if st.button("Take Damage", disabled=st.session_state.isDead):
# #     if st.session_state.health > 0:
# #         st.session_state.health -= 10
# #     else:
# #         st.session_state.isDead = True
# #         st.session_state.health = 0
# #         st.write("You Have Died")
 
# # st.write(f"Current Health: {st.session_state.health}")

# # if "badges" not in st.session_state:
# #     st.session_state.badges = []

# # if 'message' not in st.session_state:
# #     st.session_state.message = "Choose a badge to add to your collection. "

# # if st.button("Add blue badge"):
# #     if "Blue" not in st.session_state.badges:
# #         st.session_state.badges.append("Blue")
# #         st.session_state.message = "You have added a blue badge to your collection."
# #     else:
# #         st.session_state.message = "You already have a blue badge."

# # st.write(st.session_state.message)
# # st.write(f"Current badges: {st.session_state.badges}")

# if "galaxy" not in st.session_state:
#     st.session_state.galaxy = []

# if 'message' not in st.session_state:
#     st.session_state.message = "Choose a planet to add to your collection. "

# if st.button("Add Mars"):
#     if "Mars" not in st.session_state.galaxy:
#         st.session_state.galaxy.append("Mars")
#         st.session_state.message = "You have added Mars to your collection."
#     else:
#         st.session_state.message = "You already have Mars in your collection."

# if st.button("Add Jupiter"):
#     if "Jupiter" not in st.session_state.galaxy:
#         st.session_state.galaxy.append("Jupiter")
#         st.session_state.message = "You have added Jupiter to your collection."
#     else:
#         st.session_state.message = "You already have Jupiter in your collection."

# st.write(st.session_state.message)
# st.write(f"Current planets: {st.session_state.galaxy}")