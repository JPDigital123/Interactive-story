import streamlit as st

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

# st.set_page_config(page_title="City Muesum", page_icon="🏛️", layout="centered")
 
# st.title("🏛️ City Museum")
# st.header("🦕 Dinosaur Gallery")
# st.write("Explore fossils from millions of years ago.")
# st.write("Our largest exhibit is a full-size dinosaur skeleton.")
# st.divider()
 
# st.subheader("🕒 Visitor information")
# st.write("Opening hours: 10:00–17:00")
# st.write("🎟️ Admission: Free")

# st.title("Choose a snack")
 
# left, right = st.columns(2)
# with left:
#     if st.button("🍎 Choose apple"):
#         st.success("You chose an apple :)")
# with right:
#     if st.button("🍌 Choose banana"):
#         st.success("You Chose a banana")

# if "rooms" not in st.session_state:
#     st.session_state.rooms = ["entrance", "gallery"]

# if "room_number" not in st.session_state:
#     st.session_state.room_number = 0

# current_room = st.session_state.rooms[st.session_state.room_number]

# st.title("Museum Tour")
# st.write(f"Current room: {current_room}")

# if current_room == "entrance":
#     st.write("Welcome to the museums entrance")
#     if st.button("Continue to Gallery"):
#         st.session_state.room_number +=1
#         st.rerun()
#     else:
#         ("You continue to Gallery")

# if "action_complete" not in st.session_state:
#     st.session_state.action_complete = False
 
# if "result_message" not in st.session_state:
#     st.session_state.result_message = ""
 
# st.title("The Mystery Box")
 
# #Same as if st.session_state.action_complete == False:
# if not st.session_state.action_complete:
#     if st.button("Open the Box"):
#         st.session_state.result_message = "You found a golden coin!"
#         st.session_state.action_complete = True
#         st.rerun()
# else:
#     st.success(st.session_state.result_message)
#     if st.button("Try Again"):
#         st.session_state.action_complete = False
#         st.session_state.result_message = ""
#         st.rerun()

#SideBar
 
# st.sidebar.header("Fruit")
# option = st.sidebar.selectbox("Pick one", ["Apple", "Banana", "Coconut"])
# st.write(f"You picked: {option}")
 
# # SideBar alternative
# with st.sidebar:
#     st.header("Fruit")
#     option = st.selectbox("Pick one", ["Apple", "Banana", "Coconut"])
 
# st.write(f"You picked: {option}")
 
# #====================================================================
# #Tabs
 
# tab1, tab2, tab3 = st.tabs(["🐱 Cats", "🐶 Dogs", "🐦 Birds"])
 
# with tab1:
#   st.write("Cats like naps.")
 
# with tab2:
#   st.write("Dogs like walks and treats.")
 
# with tab3:
#   st.write("Birds like singing.")
 
# #====================================================================
# # st.expander()
 
# art_tab, dinosaur_tab = st.tabs(["Art Gallery", "Dinosaur Exhibit"])
 
# with art_tab:
#     with st.expander("Paintings and sculptures",):
#         st.write("We have a lot of paintings and sculptures in our museuem ranging from 1600's")
 
# #====================================================================
# # st.container()    
# import numpy as np
 
# with st.container():
#     st.write("❤️‍🩹 Your Health")
#     st.line_chart(np.random.randn(100, 1))
 
 
 
# # st.selectbox()    
 
# option = st.selectbox("Pick one", ["Red", "Blue", "Green"],
#                       index=None,
#                       placeholder="Please choose a colour")
 
# if option:
#     st.write(f"You Chose: {option}")
 
 
 
# #====================================================================
# #METRIC
# # st.metric()
 
# st.title("Welcome Player")
 
# playerHealth = 70
# maxHealth = 100
# st.metric("Player Health", 100)
 
# st.metric( label= "Wind power", value = "50 MPH", delta="/20" )
# st.metric( label= "Wind power", value = "50 MPH", delta="20" )
 
# st.metric(label="Gold", value="83 Coins", icon="🪎")