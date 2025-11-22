"""Chatbot module"""
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

def create_chatbot():
    bot = ChatBot(
        "SimpleChatBot",
        logic_adapters=["chatterbot.logic.BestMatch"],
        read_only=True
    )
    trainer = ChatterBotCorpusTrainer(bot)
    trainer.train("chatterbot.corpus.english")
    return bot
