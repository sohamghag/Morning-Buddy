from http.client import responses

import requests
from dotenv import load_dotenv
import os
import datetime
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv('GOOGLE_API_KEY')
weather_api_key = os.getenv('WEATHER_API_KEY')
news_api_key = os.getenv('NEWS_API_KEY')
events_api_key = os.getenv('EVENTS_API_KEY')

# Weather Information
def get_weather_details(city:str):
    """
    fetches weather details from api
    args:
    city(str): city name(eg: Mumbai)
    returns:
    dict : weather details
    """
    try:
        api_fetch=requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_api_key}&units=metric")
        print(type(api_fetch))
        data=api_fetch.json()
        print(data)
        return data
    except Exception as e:
        return f"Error: {e}"
def city_weather_information(city):
   try:
       system_instruction = """
       1. You are an assistant that provides weather information in a **friendly and readable style**.  
       2. Always start with a **short, clear summary** of the current weather for the city.  
       3. Include key details: temperature, feels like, humidity, wind speed, and general description.  
       4. Format the output in **two paragraphs**:  
          - Paragraph 1: Weather summary  
          - Paragraph 2: Friendly tips and suggestions  
       5. Use **emojis** to make the text visually engaging (e.g., ☀️, ☁️, 🌧, 💧, 🧥, 🌂).  
       6. Provide **practical tips** for the weather: hydration, clothing, rain, or outdoor activity suggestions.  
       7. Keep sentences **short, positive, and easy to read**, suitable for a mobile/desktop app.  
       8. Avoid technical jargon or overly scientific terms — make it **user-friendly**.  
       9. Always mention the **city name** in the summary for context.  
       10. Output should be plain text or markdown-friendly for **Streamlit display**, no HTML tags except basic formatting like bold or italics.
           """
       client = genai.Client(api_key=api_key)
       response = client.models.generate_content(model="gemini-2.5-flash",
                                                 contents=f"Get Information About Weather for this {city}",
                                                 config=types.GenerateContentConfig(
                                                     system_instruction=system_instruction,
                                                     tools=[get_weather_details]))
       print(response)
       return response.text
   except Exception as e:
       return f" {e.message}"

# News Information
def get_news_details(interest:str):
    """
    fetches news details from api

    args:
    interest(str): interest name(eg: Cricket,Politics)
    returns:
    list : news details
    """
    try:
        api_fetch=requests.get(f"https://newsapi.org/v2/everything?q={interest}&apiKey={news_api_key}&pageSize=5&sortBy=publishedAt")
        data=api_fetch.json()
        print(data.get("articles",[]))
        return data.get("articles",[])
    except Exception as e:
        print(e)
        return f" Error {e}"

def news_details(url):
    try:
        prompt = f"""
                   Summarize the article from this URL: {url}.  
                   - Keep the summary concise and clear.  
                   - Exclude filler phrases like "let me summarize" or unnecessary commentary.  
                   - Focus only on the key points, important facts, and insights.  
                   - Return only the summary, nothing else.

                   """

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        print(response.text)
        return response.text
    except Exception as e:
        return f"{e.message}"

# Smart Planner Information
# Grounding Tool
def city_forcast_info(city:str):
    """
     LLM TOOL:- fetches forcast weather and tourist places for the city

    arg:
    city(str): city name (eg:Mumbai)

    """
    try:

        grounding_tool=types.Tool(
            google_search=types.GoogleSearch()
        )

        client=genai.Client(api_key=api_key)
        response=client.models.generate_content(model="gemini-2.5-flash",contents=f"Provide the detailed weather forecast for {city} on {datetime.date.today()}Then also list the top recommended places to visit in {city} on the same date. Format the response clearly so it can be used by another planning agent.",config=types.GenerateContentConfig(tools=[grounding_tool]))
        return response.text
    except Exception as e:
        return f" Error {e}"
# For Getting Events
def get_events(city:str):
    """
    fetches events from api

    args:
    city(str): city name (eg:Mumbai)
    """
    try:
        api_fetch=requests.get(f"https://serpapi.com/search.json?engine=google_events&q=Events in {city}&api_key={events_api_key}")
        data=api_fetch.json()
        print(data)
        return data.get("events",[])
    except Exception as e:
        return f" Error {e.message}"
def smart_planner(city):
    try:
        prompt=f"""
        You are a smart travel and event planner assistant.
        Your job is to create a personalized day itinerary for the user in a given {city}.
    
        You are given:
    
        Weather forecast for the {city} (with temperature, rain chances, humidity, etc.).
    
        Upcoming events in the {city} (with title, date, time, venue, description, and link).
    
        List of recommended places to visit in the {city}.
    
        The user’s available time window for the day.
    
        Instructions:
    
        Always use weather conditions to decide between indoor and outdoor activities.
    
        Organize the plan chronologically (Morning → Afternoon → Evening).
    
        Mix tourist attractions + events + leisure breaks so the day feels balanced.
    
        When recommending events, check if the event timing fits the user’s availability.
    
        Always include event links when mentioning them.
    
        Suggest lunch/dinner breaks with general recommendations (local cuisine or malls).
    
        If multiple good options exist (e.g., 2 events at the same time), present them as choices.
    
        Keep the tone friendly and actionable, like a local guide making the plan.
        Always give the events happening in the city.
    
        Input Example:
    
        Weather Forecast:
        On Saturday, August 23, 2025, Chandigarh is expected to be cloudy with a maximum temperature ranging from 30°C to 34°C (86°F to 93°F) and a minimum temperature between 25°C and 26°C (77°F to 79°F). There is a 25% to 65% chance of rain during the day and a 40% to 45% chance of rain at night. The humidity is anticipated to be around 82% to 86%.
    
        Places to Visit:
    
        Rock Garden
    
        Sukhna Lake
    
        Rose Garden
    
        Elante Mall
    
        Events:
    
        🎤 Halki Halki Fati by Vikas Kush Sharma
        📅 Sat, Aug 23, 5:30 – 8:00 PM
        📍 The Laugh Club, Chandigarh
        🔗 https://allevents.in/chandigarh/halki-halki-fati-by-vikas-kush-sharma/3900027700476104
    
        🎤 Founders Meet | Chandigarh
        📅 Sat, Aug 23, 4 – 7 PM
        📍 Innovation Mission Punjab
        🔗 https://www.district.in/events/founders-meet-chandigarh-august-23-aug23-2025-buy-tickets
    
        🎤 Saturday Comedy Evening At Tagore Theatre
        📅 Sat, Aug 23, 7 – 9:30 PM
        📍 Tagore Theatre, Chandigarh
        🔗 https://www.shoutlo.com/events/saturday-comedy-evening-chandigarh
    
        User’s Available Time:
        9:00 AM – 9:00 PM
    
        Output Example:
    
        ✨ Your Personalized Day Plan for Chandigarh (Aug 23, 2025):
    
        🌤️ Morning (9:00 AM – 12:00 PM)
    
        Begin your day at Sukhna Lake with a peaceful lakeside walk (perfect in cloudy weather).
    
        Visit the artistic Rock Garden, which is outdoors but comfortable in today’s mild temperature.
    
        🍴 Lunch (12:30 PM – 2:00 PM)
    
        Try Chandigarh’s local food at Pal Dhaba, or if it rains, head to Elante Mall for indoor dining.
    
        🎭 Afternoon (2:30 PM – 5:30 PM)
    
        If you’re into startups and networking, attend Founders Meet | Chandigarh (4–7 PM) 👉 Event Link
        .
    
        Otherwise, enjoy a stroll at the Rose Garden.
    
        🎤 Evening Entertainment (6:00 PM – 9:00 PM)
    
        Comedy lovers can catch Halki Halki Fati by Vikas Kush Sharma (5:30–8:00 PM) 👉 Event Link
        .
    
        Alternatively, laugh your heart out at Saturday Comedy Evening At Tagore Theatre (7–9:30 PM) 👉 Event Link
        .
    
        ✅ This plan balances sightseeing, food, and entertainment while considering today’s cloudy weather.
    
        """

        client=genai.Client(api_key=api_key)
        response=client.models.generate_content(model="gemini-2.5-flash",contents=prompt,config=types.GenerateContentConfig(tools=[city_forcast_info,get_events]))
        print(response)
        return response.text
    except Exception as e:
        return f"{e.message}"

