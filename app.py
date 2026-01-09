import streamlit as st
import time

st.set_page_config(page_title="NIM Game", layout="centered")
st.title(" NIM Game — User vs Computer")

# -------------------- INITIAL STATE --------------------
if "game_started" not in st.session_state:
    st.session_state.game_started = False
    st.session_state.message = ""
    st.session_state.winner = ""

# -------------------- SETUP --------------------
if not st.session_state.game_started:
    st.subheader("Game Setup")

    num_piles = st.selectbox("Number of piles", [2, 3, 4])

    piles = []
    for i in range(num_piles):
        piles.append(
            st.number_input(
                f"Size of pile {i}",
                min_value=1,
                max_value=10,
                value=3
            )
        )

    if st.button("Start Game"):
        st.session_state.piles = piles
        st.session_state.turn = "User"
        st.session_state.game_started = True
        st.session_state.message = ""
        st.session_state.winner = ""
        st.rerun()

    st.stop()

# -------------------- NIM LOGIC --------------------
def nim_sum(piles):
    result = 0
    for p in piles:
        result ^= p
    return result

def computer_move(piles):
    ns = nim_sum(piles)

    # Losing position → remove 1 from first non-zero pile
    if ns == 0:
        for i in range(len(piles)):
            if piles[i] > 0:
                piles[i] -= 1
                return piles, f"Computer removed 1 object from pile {i}"

    # Winning move
    for i in range(len(piles)):
        target = piles[i] ^ ns
        if target < piles[i]:
            removed = piles[i] - target
            piles[i] = target
            return piles, f"Computer removed {removed} objects from pile {i}"

# -------------------- DISPLAY --------------------
st.subheader("Current Piles")
for i, p in enumerate(st.session_state.piles):
    st.write(f"Pile {i}: {p}")

st.markdown(f"###  Turn: **{st.session_state.turn}**")

if st.session_state.message:
    st.info(st.session_state.message)

if st.session_state.winner:
    if st.session_state.winner == "User":
        st.success(" YOU WIN THE GAME!")
    else:
        st.error(" COMPUTER WINS THE GAME!")

# -------------------- USER MOVE --------------------
if st.session_state.turn == "User" and not st.session_state.winner:
    st.subheader("Your Move")

    pile_index = st.selectbox(
        "Choose a pile",
        [i for i, p in enumerate(st.session_state.piles) if p > 0]
    )

    remove = st.number_input(
        "Objects to remove",
        min_value=1,
        max_value=st.session_state.piles[pile_index],
        value=1
    )

    if st.button("Make Move"):
        st.session_state.piles[pile_index] -= remove
        st.session_state.message = f"You removed {remove} from pile {pile_index}"

        if all(p == 0 for p in st.session_state.piles):
            st.session_state.winner = "User"
        else:
            st.session_state.turn = "Computer"

        st.rerun()

# -------------------- COMPUTER MOVE --------------------
if st.session_state.turn == "Computer" and not st.session_state.winner:
    st.subheader(" Computer is thinking...")
    time.sleep(1)  # makes move visible

    st.session_state.piles, msg = computer_move(st.session_state.piles)
    st.session_state.message = msg

    if all(p == 0 for p in st.session_state.piles):
        st.session_state.winner = "Computer"
    else:
        st.session_state.turn = "User"

    st.rerun()

# -------------------- RESTART --------------------
st.divider()

if st.button(" Restart Game"):
    st.session_state.clear()
    st.rerun()
