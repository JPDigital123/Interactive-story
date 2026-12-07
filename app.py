import streamlit as st

#Game Values
if "name" not in st.session_state:
    st.session_state.name = ""

if "health" not in st.session_state:
    st.session_state.health = 100

if "inventory" not in st.session_state:
    st.session_state.inventory = []

if "scene" not in st.session_state:
    st.session_state.scene = "start"

if "result" not in st.session_state:
    st.session_state.result = ""


#Game Title and Player Info
st.title("Escape the Castle")

if st.session_state.name:
    st.write(f"Welcome, {st.session_state.name}!")
    st.write(f"Health: {st.session_state.health}")
    st.write(f"Inventory: {st.session_state.inventory}")

#Start screen
if st.session_state.scene == "start":
    st.subheader("Character Creation")
    name = st.text_input("What is your name?")
    if st.button("Start Adventure"):
        if name:
            st.session_state.name = name.strip()
            st.session_state.scene = "cell"
            st.session_state.result = ""
            st.rerun()
        else:
            st.warning("Please enter your name to start the adventure.")

#Cell Scene
elif st.session_state.scene == "cell":
    st.subheader("The Cell")
    st.write("You wake up in a dark castle cell.")
    st.write("You can see a door, a window, and an old bed.")

    if st.button("Examine the Door"):
        st.session_state.result = "The door is locked. You need a key to open it."
    if st.button("Examine the Window"):
        st.session_state.result = "The window is too small to climb through."
    if st.button("Examine the Bed"):
        if "Small Key" not in st.session_state.inventory:
            st.session_state.inventory.append("Small Key")
            st.session_state.result = "You found a small key under the bed!"
            st.rerun()
        else:
            st.session_state.result = "You've already taken the key from under the bed."

    if st.session_state.result:
        st.info(st.session_state.result)

    if "Small Key" in st.session_state.inventory:
        if st.button("Unlock the door and continue"):
            st.session_state.scene = "Corridor"
            st.session_state.result = ""
            st.rerun()

#Corridor Scene
elif st.session_state.scene == "Corridor":
    st.subheader("The Corridor")
    st.write("You enter a long dark corridor and see an old wooden cabinet")

    if st.button("Open the cabinet"):
        if "Rusty Dagger" not in st.session_state.inventory:
            st.session_state.inventory.append("Rusty Dagger")
            st.session_state.result = "You found a Rusty Dagger"
            st.rerun()
    else:
        st.session_state.result = "The cabinet is empty"
    if st.button("Leave the cabinet"):
        st.session_state.result = "You decide to leave the cabinet alone"

    if st.session_state.result:
        st.info(st.session_state.result)