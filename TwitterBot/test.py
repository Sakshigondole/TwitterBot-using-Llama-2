import tweepy
import os
from dotenv import load_dotenv

load_dotenv()

print("Consumer key:", os.getenv("CONSUMER_KEY"))  # Temporary test

client = tweepy.Client(
    consumer_key=os.getenv("CONSUMER_KEY"),
    consumer_secret=os.getenv("CONSUMER_SECRET"),
    access_token=os.getenv("ACCESS_TOKEN"),
    access_token_secret=os.getenv("ACCESS_TOKEN_SECRET")
)

client.create_tweet(text="Testing my AI Twitter Bot 🚀")