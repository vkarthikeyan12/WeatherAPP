import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
import io

# -------------------------------
# Replace with your OpenWeatherMap API key
API_KEY = "9ce72ca017014d5e99075602250609"
BASE_URL = "http://api.weatherapi.com/v1/forecast.json?key=9ce72ca017014d5e99075602250609&q=Nagpur&days=3"


# -------------------------------
def get_weather():
    city = city_entry.get()
    if not city:
        messagebox.showerror("Error", "Please enter a city name!")
        return

    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        weather = data["weather"][0]["main"]
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"].capitalize()
        icon_code = data["weather"][0]["icon"]

        # Update labels
        weather_label.config(text=f"{weather} ({desc})")
        temp_label.config(text=f"🌡️ {temp}°C")

        # Fetch weather icon
        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_response = requests.get(icon_url)
        if icon_response.status_code == 200:
            img_data = icon_response.content
            img = Image.open(io.BytesIO(img_data))
            img = img.resize((80, 80), Image.Resampling.LANCZOS)
            weather_icon = ImageTk.PhotoImage(img)
            icon_label.config(image=weather_icon)
            icon_label.image = weather_icon  # prevent garbage collection
    else:
        messagebox.showerror("Error", f"City not found: {city}")


# -------------------------------
# GUI Setup
root = tk.Tk()
root.title("Weather App")
root.geometry("300x350")
root.resizable(False, False)

tk.Label(root, text="🌍 Enter City:", font=("Arial", 12)).pack(pady=10)
city_entry = tk.Entry(root, font=("Arial", 14))
city_entry.pack(pady=5)

tk.Button(root, text="Get Weather", font=("Arial", 12), command=get_weather).pack(pady=10)

icon_label = tk.Label(root)
icon_label.pack()

weather_label = tk.Label(root, text="", font=("Arial", 14))
weather_label.pack(pady=5)

temp_label = tk.Label(root, text="", font=("Arial", 16, "bold"))
temp_label.pack(pady=5)

root.mainloop()