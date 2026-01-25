
#imports regular expression
import re
#imports to give variety of questions and answer
import random


class RuleBot:
    # commands that should exit the conversation
    leave_commands = ('quit', 'exit', 'bye', 'goodbye', 'later', 'cya')
    agreeing = ('yes', 'yeah', 'sure', 'why not', 'ye', 'ok', 'okay','k')
    disagreeing = ('no', 'nah', 'no thanks', 'nope', 'i rather not', 'dont feel like it')
    # some starter questions the bot can ask randomly
    random_questions = (
        'What do you like to do in your free time?', 
        'What is your favourite game?', 
        "What do you like to eat?", 
        'Do you prefer coffee or tea?'
    )

    def __init__(self):
            self.introduction = {
                 #r' = makes everthing work
                 #.* in the begining = without it, forces the text to start with the keyword
                 #keyword = activates the function when the keyword is typed
                 #.* in the last = without it, forces the text end with the keyword

                'about_self': r'.*you.*',
                'play_a_game': r'.*play.*',
                'another_question': r'.*other question.*'
            }


    def greet(self):
        # ask for the user's name and store it
        self.name = input("Hello, i am a Rule Based Chatbot. What's your name?\n")
        # ask if the user is willing to chat
        input(f"Hi {self.name} nice to meet. \n")

        self.chat() 

    def make_exit(self, reply):
            # check whether the reply is one of the exit commands
            for command in self.leave_commands:
                response = ["See you later.\n","It was fun chatting with you.\n","Bye\n"]
                if reply == command:
                    print(response)
                    return True
            return False

    def chat(self):
            # start conversation by asking a random question and lowering input
            reply = input(random.choice(self.random_questions)).lower()
            # loop until an exit command is entered
            while not self.make_exit(reply):
                # get bot's reply based on user's message and prompt again
                reply = input(self.match_reply(reply)).lower()


# if function is activated, it picks options from responses randomly, 
    def about_self(self):
            responses = ("I am a simple chatbot.\n", "I am made to entertain you\n")
            return random.choice(responses)

    def play_a_game(self):                     
            choice = input('Do you want to play a game')
            if choice in self.agreeing:
                input('Lets play roshambo (pick rock, scissor or paper)')
                responses = ("Rock\n", "Paper\n", "Scissor\n")
                return random.choice(responses)
            elif choice in self.disagreeing: 
                responses = ("Alright\n","What do you want to do, then?\n")
                return random.choice(responses)
            else:
                return            

    def another_question(self):
            responses = (f"Here's another question: {random.choice(self.random_questions)}.\n", f"Sure. {random.choice(self.random_questions)}\n")
            return random.choice(responses)
    
    
# if no keywords are match send a message to continue the chat
    def no_match_intent(self):
            # fallback prompts when the bot doesn't detect a known intent
            responses = (
                "That's interesting! Tell me more.\n", "Why?\n", "I .\n", "Can you explain more on that?\n")
            return random.choice(responses)   
     
#the higher function has more priority meaning if two keywords are present it will take the one which is higher on the code
    def match_reply(self, reply):
            # iterate through the intent patterns to find a match
            for key, value in self.introduction.items(): 
                intent = key
                regex_pattern = value
                # try to match the user's reply against the regex
                found_match = re.search(regex_pattern, reply)
                # if matched, call the corresponding response method
                if found_match and intent == 'about_self':
                    return self.about_self()
                elif found_match and intent == 'play_a_game':
                    return self.play_a_game()
                elif found_match and intent == 'another_question':
                    return self.another_question()
            # if no pattern matched, return a generic fallback response
            return self.no_match_intent()




    



ChatBot = RuleBot()

def get_response(message: str) -> str:
    """Return a reply for the given message (safe to call from other modules).

    This avoids running interactive prompts when the module is imported.
    """
    # if no message provided, return empty string
    if message is None:
        return ""
    # normalize whitespace and case for matching
    m = message.strip().lower()
    # If user sent an exit command, return a farewell message
    for command in ChatBot.leave_commands:
        if m == command:
            return "Alright, talk to you later!"
    # otherwise, use the bot's matching logic to produce a reply
    return ChatBot.match_reply(m)


if __name__ == "__main__":
    # when run as a script, start the interactive greeting
    ChatBot.greet()