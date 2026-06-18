from tools.tool_utils import Utils
import requests, json
from datetime import datetime

class Tools:
    def __init__(self):
        self.uts = Utils()
        self.all_countries, self.all_cities = self.uts._get_all_countries_and_cities_()

        # print(self.all_cities)

    def get_current_location_info(self):
        location = requests.get("https://ipinfo.io/json").json()

        return json.dumps({"city": location["city"],
                            "region": location["region"],
                            "country": location["country"]})


        

    def get_weather(self, location=None):
        if location is None:
            return "No location is passed. Please pass a location to the weather info"
        
        # city = ""
        # if location in self.all_countries:
        #     # get the capital for that country
        #     pass

        # if location in self.all_cities:
        city = location.lower()

        print("city : ", city)
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count":1}
        ).json()

        # print(geo)

        if "results" in geo:
            lat = geo["results"][0]["latitude"]
            lon = geo["results"][0]["longitude"]

            weather = requests.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": lat,
                    "longitude": lon,
                    "current": ["temperature_2m",
                                "wind_speed_10m",
                                "cloud_cover"
                    ]
                }
            ).json()

            print("\n\n", weather, "\n\n")

            temperature = str(weather["current"]["temperature_2m"]) + " deg celsius"
            wind_speed = str(weather["current"]["wind_speed_10m"]) + " km/hr"
            cloud_cover = str(weather["current"]["cloud_cover"])

            response = {"city": city,
                        "temperature": temperature,
                        "wind_speed": wind_speed,
                        "cloud_cover": cloud_cover}
            

            return json.dumps(response)
        
        return f"invalid location name : {location}"
        # return f"The weather in {city} is cold."

    def get_time(self, location=None):
        if not location:
            return "No location is passed. Please pass a location."

        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": location, "count": 1}
        ).json()

        if "results" not in geo or not geo["results"]:
            return f"Location '{location}' not found."

        result = geo["results"][0]

        lat = result["latitude"]
        lon = result["longitude"]
        name = result["name"]

        info = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m"
            }
        ).json()

        dt = datetime.fromisoformat(info["current"]["time"])

        response = {
            "location": name,
            "time": dt.strftime("%Y-%m-%d %I:%M %p")  # e.g. 2026-06-18 02:35 PM
        }

        return json.dumps(response)
        

    def play_music(self, artist_name, movie_name):
        return "Playing the song now"

    def web_browser(self, search_query):
        results = ["https://www.google.com/url?sa=t&source=web&rct=j&opi=89978449&url=https://docs.pytorch.org/tutorials/beginner/basics/intro.html&ved=2ahUKEwikzvbWgoWVAxWXK1kFHUnEKuQQFnoECBkQAQ&usg=AOvVaw1AfuCBDeCSPZbDz6aDiKz8",
                "https://www.google.com/url?sa=t&source=web&rct=j&opi=89978449&url=https://www.learnpytorch.io/&ved=2ahUKEwikzvbWgoWVAxWXK1kFHUnEKuQQFnoECB0QAQ&usg=AOvVaw1VDU2-SEv9r0wwUIEBuCZd"]
        return f"here are the search results : {results}"


    def control_drone(self, lat, long):
        return "the drone is going to this lat and long"

    def control_humanoid(self, query):
        return f"executing the command - {query}"

    def mail_access(self, to, content):
        return "sent mail successfully"

    def home_control(self, command):
        return f"successfully executed the command {command}"


    def video_control(self, video_query):
        return f"successfully playing the requested video"

    def pc_control(self, pc_query):
        return f"successfully executing the pc query"
