import streamlit as st

#Page Setup
st.set_page_config(page_title="Escape the Castle", page_icon="🏰", layout="centered")

st.title("🏰 Escape the Castle")

#Game Setup
if "game_started" not in st.session_state:
    st.session_state.game_started = False

def start_game(name):
    """Set the same starting values and seven-room route as the final app."""
    st.session_state.game_started = True
    st.session_state.player_name = name
    st.session_state.health = 5
    st.session_state.max_health = 5
    st.session_state.inventory = []
    st.session_state.rooms = ["cell", "corridor", "crypt", "library", "guard_room", "dungeon", "castle_gate"]
    st.session_state.room_number = 0
    st.session_state.result_type = ""
    st.session_state.result_message = ""
    st.session_state.result_value = ""
    st.session_state.action_complete = False

def restart_game():
    st.session_state.clear()
    st.rerun()

def continue_game():
    st.session_state.room_number +=1
    st.session_state.action_complete = False
    st.session_state.result_type = ""
    st.session_state.result_message = ""
    st.session_state.result_value = ""
    st.rerun()

def get_current_room():
    return st.session_state.rooms[st.session_state.room_number]

#Display Functions
def show_room(title, description):
    st.header(title)
    st.write(description)

def show_player_info():
    st.subheader(f"🤴 {st.session_state.player_name}")
    leftCol, rightCol = st.columns(2)
    with leftCol:
        st.write(f"❤️ Health: {st.session_state.health} / {st.session_state.max_health}")
    with rightCol:
        st.write(f"🎒 Inventory: {', '.join(st.session_state.inventory)}")
    st.caption(
        f"Room {st.session_state.room_number + 1}"
        f"of {len(st.session_state.rooms)}"
    )
    st.divider()

def set_result(result_type, message, value=""):
    st.session_state.result_type = result_type
    st.session_state.result_message = message
    st.session_state.result_value = value
    st.session_state.action_complete = True
    st.rerun()

def show_result():
    kind = st.session_state.result_type
    message = st.session_state.result_message
    if kind == "item":
        st.success(f"NEW ITEM: {st.session_state.result_value}")
        st.write(message)
    elif kind == "success":
        st.success(message)
    else:
        st.info(message)

def show_continue_button(text = "Continue"):
    if st.button(text):
        continue_game()

def add_item(item):
    if item not in st.session_state.inventory:
        st.session_state.inventory.append(item)

#Start screen
if not st.session_state.game_started:
    st.write("You wake beneath an ancient castle. Your goal is to escape")
    st.subheader("Character Creation")
    name = st.text_input("What is your name?")
    if st.button("Start Adventure"):
        if name.strip():
            start_game(name.strip())
            st.rerun()
        else:
            st.warning("Please enter your name to start the adventure.")

else:
    show_player_info()
    room = get_current_room()

#Cell Scene
    if room == "cell":
        show_room("The Cell", "You wake up in a dark castle cell. The iron door creeks open, you can leave")
        show_continue_button("Leave the cell")

        # if st.button("Examine the Door"):
        #     st.session_state.result = "The door is locked. You need a key to open it."
        # if st.button("Examine the Window"):
        #     st.session_state.result = "The window is too small to climb through."
        # if st.button("Examine the Bed"):
        #     if "Small Key" not in st.session_state.inventory:
        #         st.session_state.inventory.append("Small Key")
        #         st.session_state.result = "You found a small key under the bed!"
        #         st.rerun()
        #     else:
        #         st.session_state.result = "You've already taken the key from under the bed."

        # if st.session_state.result:
        #     st.info(st.session_state.result)

        # if "Small Key" in st.session_state.inventory:
        #     if st.button("Unlock the door and continue"):
        #         st.session_state.scene = "Corridor"
        #         st.session_state.result = ""
        #         st.rerun()

    #Corridor Scene
    elif room == "corridor":
        show_room("The Corridor", "You enter a long dark corridor and see an old wooden cabinet")
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                if st.button("Open the cabinet"):
                    add_item("Rusty Dagger")
                    set_result("item", "You found a Rusty Dagger!", "Rusty Dagger")

            with right:
                if st.button("Leave the cabinet"):
                    set_result("story", "You decide to leave the cabinet alone")

        else:
            show_result()
            show_continue_button()

#Crypt

#a metal object glimers 