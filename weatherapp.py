from tkinter import *
import tkinter as tk
from tkinter import messagebox
import requests
GUI = Tk()
GUI.config(background = "snow")
GUI.title("Calendar")
GUI.geometry("700x900")

def Info():
    city = cityentry.get().strip()
    if city == "":
        messagebox.showwarning("Not applicable",f"Please enter a city")

    else:
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
        geo_response = requests.get(geo_url)
        geo_data = geo_response.json()

        if "results" not in geo_data:
            messagebox.showwarning("Not applicable",f"{city} is not present in list. Please enter another city.")
        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather_response = requests.get(weather_url)
        weather_data = weather_response.json()
        current = weather_data["current_weather"]
        info.config(
            text = f"{city}\n"
            f"Temperature:{current["temperature"]}°C\n"
            f"Wind Speed:{current["windspeed"]}km/h\n"
            f"Weather Code:{current["weathercode"]}\n"

        )


title=Label(GUI,text="🌧️ Weather App ☀",bg="white",fg="navy",font=("times",50,"bold"))
title.place(x=130,y=100)

sub=Label(GUI,text="Please enter city name",bg="white",fg="navy",font=("times",30,"bold"))
sub.place(x=200,y=200)

cityentry = Entry(bg = "white", fg = "navy")
cityentry.place(x=240,y=250)

search = Button (GUI,text="Find Weather",bg="white",fg="navy",font=("times",30,"bold"),command = Info)
search.place (x=230,y=300)

info=Label(GUI,text="",bg="white",fg="navy",font=("times",25,"bold"))
info.place(x=200,y=400)

GUI.mainloop()