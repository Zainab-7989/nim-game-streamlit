# NIM Game – Discrete Structures Project (Streamlit)

##  Project Overview
This project is an interactive implementation of the classical **NIM Game**, developed as part of a **Discrete Structures** course.  
The game is built using **Python** and **Streamlit**, and it demonstrates how mathematical concepts from discrete mathematics can be applied to real-world problem solving and game strategy.

The application allows a user to play the NIM game against a computer that follows an **optimal winning strategy** based on mathematical rules.

---

##  Objective
- To understand and apply **Discrete Structures concepts** in a practical project
- To demonstrate **combinatorial game theory**
- To implement logical decision-making using **bitwise operations**
- To build and deploy an interactive web-based game using **Streamlit**

---

##  Discrete Structures Concepts Used

### 1. Combinatorial Game Theory
NIM is a well-known example of a combinatorial game where:
- Players take turns
- There is no randomness
- Both players have complete information about the game state

### 2. Binary Representation
Each pile size is treated as a number that can be represented in **binary form**.  
The computer analyzes these binary values to determine the winning strategy.

### 3. XOR Operation (NIM-Sum)
The key concept behind the NIM game is the **NIM-Sum**, calculated using the bitwise XOR operation.

- If **NIM-Sum = 0**, the position is a **losing position**
- If **NIM-Sum ≠ 0**, the position is a **winning position**

The computer always tries to make a move that results in a NIM-Sum of zero for the opponent.

### 4. Invariants
The NIM-Sum acts as an **invariant** that determines whether a player is in a winning or losing position.

---

##  Game Rules

1. The game starts with **multiple piles** of objects.
2. Two players take turns:
   - **User**
   - **Computer**
3. In one turn:
   - A player selects **only one pile**
   - Removes **one or more objects** from that pile
4. A player **must remove at least one object** on their turn.
5. The player who removes the **last object** from the piles **wins the game**.

---

##  Computer Strategy
The computer does not play randomly.

- It calculates the **NIM-Sum** of the current piles.
- If the NIM-Sum is not zero, it makes an **optimal move** to force the NIM-Sum to zero.
- If the NIM-Sum is already zero, it makes a valid move (losing position).

This guarantees that the computer wins if it starts from a winning position.

---

##  Technologies Used
- **Python 3**
- **Streamlit**
- **Git & GitHub**
- **Streamlit Cloud (Deployment)**

---


