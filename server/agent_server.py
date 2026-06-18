# from flask import Flask

# # Initialize the Flask application
# app = Flask(__name__)

# # Define the root route to handle basic requests
# @app.route("/")
# def home():
#     return "Hello, World!"

# # Start the server locally when executing this file
# if __name__ == "__main__":
#     app.run(debug=True)


from models.chat.chat import Chat


chat_api = Chat()


while True:
    user_input = input("\nYou: ")
    chat_api(user_input)
