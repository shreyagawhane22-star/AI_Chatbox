# app.py - Main Tkinter GUI
# This file builds the Graphical User Interface (GUI) and handles user interactions.

import tkinter as tk
from tkinter import scrolledtext, messagebox
import datetime
from chatbot import get_ai_response, save_chat

# Initialize the main Window with a sleek dark slate background
root = tk.Tk()
root.title("SmartAssist AI Chatbot")
root.geometry("680x580")
root.configure(bg="#0F172A")  # Slate 900: Dark slate background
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
tk.Label(root, text="🤖 SmartAssist AI", font=("Trebuchet MS", 18, "bold"), bg="#0F172A", fg="#38BDF8").pack(pady=12)

# UI Component: Scrolled Text Box for Chat History
chat_box = scrolledtext.ScrolledText(root, font=("Segoe UI", 10), bg="#1E293B", fg="#F1F5F9", insertbackground="white", bd=0, height=20, wrap=tk.WORD, state="disabled")
chat_box.pack(padx=20, fill=tk.BOTH, expand=True)

# Add custom tags for modern text coloring
chat_box.tag_config("user_lbl", foreground="#60A5FA", font=("Segoe UI", 10, "bold"))  # Light blue
chat_box.tag_config("user_msg", foreground="#E2E8F0")
chat_box.tag_config("bot_lbl", foreground="#34D399", font=("Segoe UI", 10, "bold"))  # Emerald green
chat_box.tag_config("bot_msg", foreground="#F1F5F9")

# UI Component: Input Field and Send Button Frame
input_frame = tk.Frame(root, bg="#0F172A")
input_frame.pack(padx=20, pady=12, fill=tk.X)

user_entry = tk.Entry(input_frame, font=("Segoe UI", 11), bg="#1E293B", fg="white", insertbackground="white", bd=1, relief=tk.FLAT)
user_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=6, padx=(0, 10))
user_entry.bind("<Return>", handle_send)

tk.Button(input_frame, text="Send", font=("Segoe UI", 10, "bold"), bg="#0284C7", fg="white", activebackground="#0369A1", activeforeground="white", relief=tk.FLAT, width=10, command=handle_send).pack(side=tk.RIGHT)

# UI Component: Bottom Actions Frame (Clear and Exit)
action_frame = tk.Frame(root, bg="#0F172A")
action_frame.pack(pady=(0, 15))

tk.Button(action_frame, text="🗑️ Clear Chat", font=("Segoe UI", 9, "bold"), bg="#DC2626", fg="white", activebackground="#B91C1C", activeforeground="white", relief=tk.FLAT, padx=12, command=clear_display).pack(side=tk.LEFT, padx=10)
tk.Button(action_frame, text="❌ Exit App", font=("Segoe UI", 9, "bold"), bg="#475569", fg="white", activebackground="#334155", activeforeground="white", relief=tk.FLAT, padx=12, command=lambda: root.destroy() if messagebox.askyesno("Exit", "Exit application?") else None).pack(side=tk.LEFT, padx=10)

# Display default greeting and start Tkinter loop
add_msg("SmartAssist", "Hello! I am your SmartAssist AI. How can I help you today?")
root.mainloop()