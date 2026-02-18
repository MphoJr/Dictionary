import tkinter as tk
import requests
import webbrowser

BASE_URL = "https://api.dictionaryapi.dev/api/v2/entries/en/"

def get_definition():
    word = word_entry.get().strip()
    if not word:
        result_label.config(text="Please enter a word.")
        synonyms_label.config(text="")
        antonyms_label.config(text="")
        pronounce_btn.config(state="disabled")
        return
    
    url = BASE_URL + word
    try:
        response = requests.get(url)
        data = response.json()
    except Exception as e:
        result_label.config(text=f"Error fetching data: {e}")
        return

    if isinstance(data, list):
        meanings = data[0].get("meanings", [])
        phonetics = data[0].get("phonetics", [])
        
        # Collect definitions
        definitions = []
        synonyms = set()
        antonyms = set()
        for meaning in meanings:
            part_of_speech = meaning.get("partOfSpeech", "")
            for d in meaning.get("definitions", []):
                definitions.append(f"{part_of_speech}: {d['definition']}")
                synonyms.update(d.get("synonyms", []))
                antonyms.update(d.get("antonyms", []))
        
        result_label.config(text="\n".join(definitions[:5]))  # show up to 5 definitions

        # Show synonyms and antonyms
        synonyms_label.config(text="Synonyms: " + ", ".join(list(synonyms)[:10]) if synonyms else "Synonyms: None")
        antonyms_label.config(text="Antonyms: " + ", ".join(list(antonyms)[:10]) if antonyms else "Antonyms: None")

        # Handle pronunciation audio
        audio_url = ""
        for p in phonetics:
            if "audio" in p and p["audio"]:
                audio_url = p["audio"]
                break
        
        if audio_url:
            pronounce_btn.config(state="normal")
            pronounce_btn.audio_url = audio_url
        else:
            pronounce_btn.config(state="disabled")
            pronounce_btn.audio_url = None
    else:
        result_label.config(text="Word not found.")
        synonyms_label.config(text="")
        antonyms_label.config(text="")
        pronounce_btn.config(state="disabled")

def play_pronunciation():
    if pronounce_btn.audio_url:
        webbrowser.open(pronounce_btn.audio_url)

# Tkinter UI
root = tk.Tk()
root.title("Dictionary App")
root.geometry("500x400")

tk.Label(root, text="Enter Word:", font=("Arial", 12)).pack(pady=5)
word_entry = tk.Entry(root, font=("Arial", 12))
word_entry.pack(pady=5)

tk.Button(root, text="Get Definition", command=get_definition, font=("Arial", 12)).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), justify="left", wraplength=480)
result_label.pack(pady=10)

synonyms_label = tk.Label(root, text="", font=("Arial", 12), justify="left", wraplength=480)
synonyms_label.pack(pady=5)

antonyms_label = tk.Label(root, text="", font=("Arial", 12), justify="left", wraplength=480)
antonyms_label.pack(pady=5)

pronounce_btn = tk.Button(root, text="🔊 Pronounce", command=play_pronunciation, font=("Arial", 12), state="disabled")
pronounce_btn.pack(pady=5)

root.mainloop()
