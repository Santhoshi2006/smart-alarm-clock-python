# ⏰ Smart Alarm Clock (Python Project)
A simple and user-friendly **desktop alarm clock application** built using **Python and Tkinter GUI**.  
This application displays a live digital clock and allows users to set multiple alarms that notify them with a sound when the specified time is reached.


## Overview
The **Smart Alarm Clock** is a simple desktop application built using **Python and Tkinter**.
It displays a live digital clock and allows users to set multiple alarms for specific times.
When the current system time matches the alarm time, the application plays an alarm sound to alert the user. 
The program also provides options to start and stop alarm monitoring and shows a list of all added alarms.
This project demonstrates basic **GUI development, time handling, and multithreading in Python**, making it a good beginner project for learning desktop application development.


## 🎯 Project Objectives
- To develop a simple **desktop alarm clock application**
- To understand **GUI development using Tkinter**
- To implement **real-time time monitoring**
- To learn how **threads work in Python**
- To build a beginner-level **interactive Python application**

  
## ✨ Features
- 🕒 Live digital clock display  
- ⏰ Add multiple alarms  
- ▶ Start alarm monitoring  
- ⏹ Stop alarm functionality  
- 📋 Alarm list display  
- 🔔 Alarm sound notification  
- 💻 Simple and user-friendly interface


## 🛠 Technologies Used
- **Python**
- **Tkinter** – GUI Development  
- **Datetime** – Handling current time  
- **Time Module** – Continuous time checking  
- **Winsound** – Playing alarm sound  
- **Threading** – Running alarm monitoring in background 


## ⚙ How It Works
1. The application displays the **current system time** using the `datetime` module.
2. Users can **enter a specific alarm time** in the input field.
3. When the alarm is added, it is stored in a list and displayed in the alarm list.
4. The program continuously checks the current time using a background thread.
5. When the current time matches the alarm time, the program **plays the alarm sound**.
