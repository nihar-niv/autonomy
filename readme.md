# Autonomy – Daily Learning Log

This repository documents my **day-by-day learning journey** into autonomy concepts,
starting from **Finite State Machines (FSMs)** and progressing towards more complex
decision-making systems.

The goal is to learn by **building small things daily**, documenting them clearly,
and improving incrementally.



## 🎯 Objectives

- Understand autonomy fundamentals
- Model behavior using Finite State Machines (FSM)
- Implement FSMs in Python
- Gradually scale toward modular, extensible systems
- Maintain a clear learning log for future reference



## 🛠 Tools & Environment

- Language: **Python**
- OS: **Linux**
- Editor: **VS Code**
- Version Control: **Git + GitHub**
- Diagrams: **Mermaid / Draw.io**
- Documentation: **Markdown (README.md)**



## 📘 Daily Progress Log

> Each section below represents **one day of work**.
> Entries are appended chronologically.



## 📅 Day 01 – Thinking the Autonomy way 
**Date:** 10-12-2025

**Question 1:** What does an autonomous robot do that a remote-controlled robot doesn’t?

- Autonomy is not “freedom” — it is “bounded decision-making.
- An autonomous robot decides how to act, not what it is allowed to do.

**Question 2:** Where does control end and decision begin?
    
Control **never decides.**
Decision **never touches actuators.**

    If a controller starts deciding → system becomes unstable.

    If a decision layer controls motors → system becomes unsafe.

**Question 3:** What fails first in a real robot: hardware, control, planning, or behavior?
  
- World ≠ map
- Assumptions break
- Edge cases explode
- Timing mismatches appear
- Hardware limitations invalidate “perfect” plans

In fact, in industry:

    Most autonomy bugs are not control bugs — they are “bad plan in a bad situation” bugs.




## 📅 Day 02 –  FSM Basics
**Date:** 15-12-2025

**Question 1:** Learn what an FSM is (definition + simple examples)
- A Finite State Machine (FSM) is a model of computation with finite states, used in hardware/software for event-driven logic, like vending machines or traffic lights.
- Key Types of FSMs
  - Based on Output Generation 
    - Moore Machine: The output is determined solely by the current state. Transitions between states don't change the output until the new state is reached. 
    - Mealy Machine: The output depends on both the current state and the current input. Changes can happen immediately with input changes. 
  - Based on Transition Certainty
    - Deterministic Finite Automaton (DFSM): For any given state and input, there is exactly one possible next state and output.
    - Nondeterministic Finite Automaton (NFSM): A state can have multiple possible next states (or none) for the same input, or even transition without input (epsilon transition). 
- How They Work (Common Concepts)
  - States: The machine's conditions (e.g., "Idle," "Moving Up").
  - Inputs: Events triggering state changes (e.g., coins inserted, button pressed).
  - Transitions: The movement from one state to another.
  - Outputs: The machine's response (e.g., dispensing product, opening door). 

**Question 2:** On paper (or notes), design an FSM for this robot:
    
  - A mobile robot that:
    - Starts idle
    - Moves forward
    - Detects obstacle
    - Avoids it
    - Resumes movement
    - Stops on failure

![Day 02 FSM Diagram](diagrams/day02.png)



## 📅 Day 03 –  
**Date:** 15-12-2025

**Question 1:**  Goal:
  - Write a fake robot brain in Python that:
    - Has states
    - Switches states
    - Logs decisions
    - Has NO physics, NO ROS, NO simulation
  - Just logic.
  - States to implement:
    - START
    - MOVE_FORWARD
    - ROTATE
    - STOP
  - Inputs (fake):
    - obstacle_detected = True/False
    - failure = True/False
    - rotation_done = True/False
  - Output:
    - Print statements like:
    - STATE: MOVE_FORWARD
    - EVENT: Obstacle detected
    - TRANSITION → ROTATE

[Day 03 FSM python code](robot_fsm.py)



## 📅 Day 04 –  
**Date:** 15-12-2025

**Objective:**

Make your FSM behave more like a real robot by introducing time and non-instant actions.

**What you need to do conceptually:**

- The robot should stay in MOVE_FORWARD for multiple cycles before an obstacle appears.

- When an obstacle appears, the robot should stay in ROTATE for multiple cycles before rotation is considered complete.

- The FSM should not assume anything happens instantly.

- Decisions should be based on conditions becoming true over time, not single-step logic.

**Constraints (important):**

- No math

- No ROS

- No new states

- No classes or refactoring

- Only extend your existing FSM logic

- Use time / counters / persistence, not randomness

**Success condition:**
When you run the program, you can clearly observe:

- Repeated MOVE_FORWARD prints

- Then repeated ROTATE prints

- Then MOVE_FORWARD again

…all driven by time passing, not scripted steps.

