# app.py - Main Tkinter GUI
# This file builds the Graphical User Interface (GUI) and handles user interactions.

import tkinter as tk
from tkinter import scrolledtext, messagebox
import datetime
from chatbot import get_ai_response, save_chat

# Initialize the main Window with a rose pink theme
root = tk.Tk()
root.title("SmartAssist AI Chatbot")
root.geometry("680x580")
root.configure(bg="#2A1328")  # Dark rose: rich pink background
root.resizable(False, False)

# Helper function to append messages to the chat display
def add_msg(sender, text):
    chat_box.config(state="normal")
    time_stamp = datetime.datetime.now().strftime("%I:%M %p")
    
    if sender == "User":
        chat_box.insert(tk.END, f"\n👤 You ({time_stamp}):\n", "user_lbl")
        chat_box.insert(tk.END, f"  {text}\n", "user_msg")
    else:
        chat_box.insert(tk.END, f"\n🤖 SmartAssist ({time_stamp}):\n", "bot_lbl")
        chat_box.insert(tk.END, f"  {text}\n", "bot_msg")
        
    chat_box.see(tk.END)
    chat_box.config(state="disabled")

# Send button callback function
def handle_send(event=None):
    prompt = user_entry.get().strip()
    if not prompt:
        return
    user_entry.delete(0, tk.END)
    add_msg("User", prompt)
    
    # Query Gemini API and display the result
    reply = get_ai_response(prompt)
    add_msg("SmartAssist", reply)
    save_chat(prompt, reply)

# Clear chat log display callback function
def clear_display():
    if messagebox.askyesno("Clear Chat", "Are you sure you want to clear the conversation?"):
        chat_box.config(state="normal")
        chat_box.delete("1.0", tk.END)
        chat_box.config(state="disabled")
        add_msg("SmartAssist", "Chat cleared! How can I help you?")

# UI Component: Header Label
tk.Label(root, text="🤖 SmartAssist AI", font=("Trebuchet MS", 18, "bold"), bg="#2A1328", fg="#F9A8D4").pack(pady=12)

# UI Component: Scrolled Text Box for Chat History
chat_box = scrolledtext.ScrolledText(root, font=("Segoe UI", 10), bg="#2A1328", fg="#FCE7F3", insertbackground="#FCE7F3", bd=0, height=20, wrap=tk.WORD, state="disabled")
chat_box.pack(padx=20, fill=tk.BOTH, expand=True)

# Add custom tags for modern text coloring
chat_box.tag_config("user_lbl", foreground="#F9A8D4", font=("Segoe UI", 10, "bold"))  # Rose pink
chat_box.tag_config("user_msg", foreground="#FCE7F3")
chat_box.tag_config("bot_lbl", foreground="#F472B6", font=("Segoe UI", 10, "bold"))  # Bright pink
chat_box.tag_config("bot_msg", foreground="#F8D7E0")

# UI Component: Input Field and Send Button Frame
input_frame = tk.Frame(root, bg="#2A1328")
input_frame.pack(padx=20, pady=12, fill=tk.X)

user_entry = tk.Entry(input_frame, font=("Segoe UI", 11), bg="#3F1F34", fg="#FCE7F3", insertbackground="#FCE7F3", bd=1, relief=tk.FLAT)
user_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=6, padx=(0, 10))
user_entry.bind("<Return>", handle_send)

tk.Button(input_frame, text="Send", font=("Segoe UI", 10, "bold"), bg="#EC4899", fg="white", activebackground="#BE185D", activeforeground="white", relief=tk.FLAT, width=10, command=handle_send).pack(side=tk.RIGHT)

# UI Component: Bottom Actions Frame (Clear and Exit)
action_frame = tk.Frame(root, bg="#2A1328")
action_frame.pack(pady=(0, 15))

tk.Button(action_frame, text="🗑️ Clear Chat", font=("Segoe UI", 9, "bold"), bg="#F472B6", fg="white", activebackground="#D946EF", activeforeground="white", relief=tk.FLAT, padx=12, command=clear_display).pack(side=tk.LEFT, padx=10)
tk.Button(action_frame, text="❌ Exit App", font=("Segoe UI", 9, "bold"), bg="#9333EA", fg="white", activebackground="#7C3AED", activeforeground="white", relief=tk.FLAT, padx=12, command=lambda: root.destroy() if messagebox.askyesno("Exit", "Exit application?") else None).pack(side=tk.LEFT, padx=10)

# Display default greeting and start Tkinter loop
add_msg("SmartAssist", "Hello! I am your SmartAssist AI. How can I help you today?")
root.mainloop()