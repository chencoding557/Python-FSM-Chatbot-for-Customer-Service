#States
INITIATION =  "INITIATION"
Q_and_A = "Q and A"
ORDER = "ORDER"
SUPPORT = "SUPPORT"
G_REQUEST = "G-REQUEST"
USER_FEEDBACK = "USER-FEEDBACK"
END = "END"

l1=[["Q and A","Hi! How can I help you today? Please enter one of the following key words: 'order', 'support', 'general request', 'feedback', 'goodbye'."]]

class Chatbot_Mark_I:
    def __init__(self):
        # Defines current state of chatbot:
        self.current_state = INITIATION
 
#Main code body
#Beginning: Initiation
    def Question_and_Response(self, u_input):
        """
        Transitions in state according to user input
        """

        if self.current_state == INITIATION:
            self.current_state = Q_and_A
            return "Hi! How can I help you today? Please enter one of the following key words: 'order', 'support', 'general request', 'feedback', 'goodbye'."
              

 #Interactive section identifying request and returning output: Q&A 
        elif self.current_state == Q_and_A:
             text = u_input.lower()

             if "order" in text:
                self.current_state = ORDER
                return "Of course, which item do you wish to order?"

             elif "support" in text:
                 self.current_state = SUPPORT
                 return "no problem, what issues are you facing?"

             elif "general request" in text:
                 self.current_state = G_REQUEST
                 return "Understood, please consult the FAQ page. Thank you!"

             elif "feedback" in text:
                 self.current_state = USER_FEEDBACK
                 return "Thank you! Please enter your feedback."

             elif "goodbye" in text:
                 self.current_state = END
                 return "Thank you! Have a great day!"

             else:
                 return "Sorry, I didn't understand. Please type 'order', 'support', 'general request', 'feedback' or 'goodbye'."
 
        elif self.current_state == ORDER:
            self.current_state = END
            return "Sure! I've placed an order for " + u_input + ", Goodbye!"
 
        elif self.current_state == SUPPORT:
            self.current_state = END
            return "Thanks for telling me about " + u_input + ". Our team will reach out soon. Goodbye!"

        elif self.current_state == G_REQUEST:
            self.current_state = END

        elif self.current_state == USER_FEEDBACK:
            self.current_state = END
            return "Acknowledged, thank you for your feedback! Our team will keep this in consideration for the future."
 
        elif self.current_state == END:
            return "The conversation has ended."
            
 #Defines current state:
    def __str__(self):
        return "[Current State: " + self.current_state + "]"
 
 
# Allows for running/testing of a sample conversation.
if __name__ == "__main__":
    bot = Chatbot_Mark_I()
    print(bot.Question_and_Response(""))   # Starts at INITIATION
 
    while bot.current_state != END:
        user = input("You: ")
        response = bot.Question_and_Response(user)
        print("Bot:", response)
