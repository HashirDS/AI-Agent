import os
import requests
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain.agents import initialize_agent, Tool
from langchain.memory import ConversationBufferMemory

# Load environment variables
load_dotenv()

# 🌦 Weather API
def get_weather(city: str) -> str:
    api_key = os.getenv("OPENWEATHER_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        res = requests.get(url)
        data = res.json()
        if res.status_code != 200:
            return f"Error: {data.get('message', 'Unable to fetch weather')}"
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        return f"The weather in {city} is {temp}°C with {desc}."
    except Exception as e:
        return f"Error fetching weather: {e}"

# 📰 News API
def get_news(topic: str) -> str:
    api_key = os.getenv("NEWSDATA_API_KEY")
    url = f"https://newsdata.io/api/1/news?apikey={api_key}&q={topic}&language=en"
    try:
        res = requests.get(url)
        data = res.json()
        if data.get("status") != "success" or not data.get("results"):
            return "No news found for that topic."
        articles = data["results"][:3]  # top 3
        headlines = [f"- {a['title']}" for a in articles]
        return f"Top news about {topic}:\n" + "\n".join(headlines)
    except Exception as e:
        return f"Error fetching news: {e}"

# 💰 Crypto API
def get_crypto_price(coin: str) -> str:
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin.lower()}&vs_currencies=usd"
    try:
        res = requests.get(url)
        data = res.json()
        if coin.lower() not in data:
            return f"No price found for {coin}."
        price = data[coin.lower()]["usd"]
        return f"The current price of {coin} is ${price} USD."
    except Exception as e:
        return f"Error fetching crypto price: {e}"

# 😂 Joke API
def get_joke(_: str = "") -> str:
    url = "https://v2.jokeapi.dev/joke/Any?type=single"
    try:
        res = requests.get(url)
        data = res.json()
        return data.get("joke", "Couldn't fetch a joke right now.")
    except Exception as e:
        return f"Error fetching joke: {e}"

# 🌍 Country Facts API
def get_country_fact(country: str) -> str:
    url = f"https://restcountries.com/v3.1/name/{country}"
    try:
        res = requests.get(url)
        data = res.json()
        if isinstance(data, dict) and data.get("status") == 404:
            return f"No facts found for {country}."
        country_data = data[0]
        name = country_data["name"]["common"]
        capital = country_data.get("capital", ["Unknown"])[0]
        population = country_data.get("population", "Unknown")
        region = country_data.get("region", "Unknown")
        return f"{name} is in {region}, its capital is {capital}, and it has a population of {population}."
    except Exception as e:
        return f"Error fetching country facts: {e}"

# 🛠 Tools list
tools = [
    Tool(name="Weather", func=get_weather, description="Fetch current weather for a city."),
    Tool(name="News", func=get_news, description="Fetch latest news headlines for a topic."),
    Tool(name="Crypto Price", func=get_crypto_price, description="Fetch current price of a cryptocurrency."),
    Tool(name="Joke", func=get_joke, description="Tell a random joke."),
    Tool(name="Country Facts", func=get_country_fact, description="Give facts about a country."),
]

# 💾 Memory
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

# 🤖 Azure OpenAI LLM
llm = AzureChatOpenAI(
    azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    temperature=0.7
)

# 🧠 Agent
agent = initialize_agent(
    tools, llm, memory=memory,
    agent="chat-conversational-react-description",
    verbose=True
)

# ✅ Function for both CLI & Streamlit
def run_agent(query: str) -> str:
    return agent.run(query)

# CLI loop
if __name__ == "__main__":
    print("🤖 Contextual AI Assistant (type 'exit' to quit)")
    while True:
        query = input("You: ")
        if query.lower() in ["exit", "quit"]:
            break
        response = run_agent(query)
        print("Assistant:", response)

