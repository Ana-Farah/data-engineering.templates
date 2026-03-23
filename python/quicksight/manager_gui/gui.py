import tkinter as tk
from tkinter import ttk, scrolledtext
import botocore.session
import json
from typing import Any, Callable, Dict, List
import os


dir_path = os.path.dirname(os.path.realpath(__file__))
path_congig_json = os.path.join(dir_path, 'config.json')
path_neon_ico = os.path.join(dir_path, 'neon.ico')

with open(path_congig_json) as f:
    api_methods_params = json.load(f)

def call_quicksight_api():
    access_key = access_key_entry.get()
    secret_key = secret_key_entry.get()
    region = region_entry.get()
    api_method = api_method_combobox.get()
    api_params = {}

    params_json: dict = api_methods_params[api_method]
    for i, items in enumerate(list(param_entries.items())):
        param_name, entry = items
        api_params[param_name] = eval(f"{list(params_json.values())[i]}('{entry.get().strip()}')")
    session = botocore.session.get_session()
    client = session.create_client("quicksight", region_name=region, aws_access_key_id=access_key, aws_secret_access_key=secret_key)
    func: Callable = getattr(client, api_method)

    all_responses = []

    try:
        while True:
            response = func(**api_params)
            all_responses.append(response)

            next_token = response.get('NextToken')
            if not next_token:
                break

            api_params['NextToken'] = next_token

        combined_response = {"CombinedResponses": all_responses}
        api_response_text.delete("1.0", "end")
        api_response_text.insert(
            "1.0",
            json.dumps(combined_response, indent=4)
        )

    except Exception as e:
        api_response_text.delete("1.0", "end")
        api_response_text.insert("1.0", "Erro: " + str(e))

def update_param_fields(event):
    selected_method = api_method_combobox.get()

    for entry in param_entries.values():
        entry.destroy()
    param_entries.clear()

    for label in param_labels.values():
        label.destroy()
    param_labels.clear()

    if selected_method in api_methods_params:
        params_json = api_methods_params[selected_method]
        for param_name, param_type in params_json.items():
            param_label = ttk.Label(param_frame, text=param_name)
            param_label.grid(row=len(param_entries), column=0, padx=5, pady=5)
            entry = ttk.Entry(param_frame)
            entry.grid(row=len(param_entries), column=1, padx=5, pady=5)
            param_labels[param_name] = param_label
            param_entries[param_name] = entry

window = tk.Tk()
window.title("QuickSight Manager GUI")
window.iconbitmap(path_neon_ico)

bg_color = "#45aef5"
fg_color = "black"

window.configure(bg=bg_color)

access_key_label = ttk.Label(
    window,
    text="Access Key:",
    background=bg_color,
    foreground=fg_color
)
access_key_label.pack(pady=5)
access_key_entry = ttk.Entry(window)
access_key_entry.pack(pady=5)

secret_key_label = ttk.Label(
    window,
    text="Secret Key:",
    background=bg_color,
    foreground=fg_color
)
secret_key_label.pack(pady=5)
secret_key_entry = ttk.Entry(window, show="*")
secret_key_entry.pack(pady=5)

region_label = ttk.Label(
    window,
    text="Region:",
    background=bg_color,
    foreground=fg_color
)
region_label.pack(pady=5)
region_entry = ttk.Entry(window)
region_entry.pack(pady=5)

api_method_label = ttk.Label(
    window,
    text="Método da API:",
    background=bg_color,
    foreground=fg_color
)
api_method_label.pack(pady=5)
api_methods = list(api_methods_params.keys())
api_method_combobox = ttk.Combobox(window, values=api_methods)
api_method_combobox.pack(pady=5)
api_method_combobox.bind("<<ComboboxSelected>>", update_param_fields)

param_frame = ttk.Frame(window)
param_frame.pack(pady=10)

send_button = ttk.Button(window, text="Enviar", command=call_quicksight_api)
send_button.pack(pady=10)

api_response_label = ttk.Label(
    window,
    text="Resposta da API:",
    background=bg_color,
    foreground=fg_color
)
api_response_label.pack(pady=5)
api_response_text = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    width=120,
    height=20
)
api_response_text.pack(pady=5)

param_entries = {}
param_labels = {}

window.mainloop()
