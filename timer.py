# timer.py

import tkinter as tk

timer_seconds = 60
timer_label = None
timer_id = None
timeout_callback = None

def set_timer_label(label):
    global timer_label
    timer_label = label

def start_timer(on_timeout, duration=60):
    global timer_seconds, timer_id, timeout_callback
    timer_seconds = duration
    timeout_callback = on_timeout
    update_timer()

def update_timer():
    global timer_seconds, timer_id
    if timer_label:
        timer_label.config(text=f"Time Left: {timer_seconds}")
    if timer_seconds <= 0:
        timeout_callback()
        return
    timer_seconds -= 1
    timer_id = timer_label.after(1000, update_timer)

def stop_timer():
    global timer_id
    if timer_id:
        timer_label.after_cancel(timer_id)
        timer_id = None
