# # The script of the game goes in this file.

# # Declare characters used by this game. The color argument colorizes the
# # name of the character.

# # define e = Character("Eileen")
# define matt = Character("Matt")
# define mc = Character("[mc]")
# define unknown = Character("Unknown")

# # Declare character affection point system

# # The game starts here.

# # label start:

# #     # Show a background. This uses a placeholder by default, but you can
# #     # add a file (named either "bg room.png" or "bg room.jpg") to the
# #     # images directory to show it.

# #     scene bg room

# #     # This shows a character sprite. A placeholder is used, but you can
# #     # replace it by adding a file named "eileen happy.png" to the images
# #     # directory.

# #     show eileen happy

# #     # These display lines of dialogue.

# #     e "You've created a new Ren'Py game."

# #     e "Once you add a story, pictures, and music, you can release it to the world!"

# #     # This ends the game.

# #     return

# label start:

#     # Show a background. This uses a placeholder by default, but you can
#     # add a file (named either "bg room.png" or "bg room.jpg") to the
#     # images directory to show it.

#     scene bg room

#     # This shows a character sprite. A placeholder is used, but you can
#     # replace it by adding a file named "eileen happy.png" to the images
#     # directory.

#     show matt concern

#     # These display lines of dialogue.

#     matt "Hey Bro, I think you drank a little too much."

#     unknown "Grunts"

#     matt "Do you still remember your name, at least?"

#     $ mc = renpy.input("What is your name?", "JohnDoe", length=15, exclude=" 0123456789+=,.?!<>{}[]").strip() or "JohnDoe"

#     mc "I'm [mc]"

#     # This ends the game.

#     menu:
#         "What do you want to do?"

#         "Test 1":
#             "This is a test 1"

#         "Test 2":
#             "This is a test 2"

#         "DnD":
#             jump dnd_1
        
#         "Decision":
#             jump decision_1

#     return

# label dnd_1:
#     scene bg room

#     $ numberRoll = renpy.random.randint(1, 101)

#     "This is a DnD Game 1"

#     "My roll is [numberRoll]."

#     return

# label decision_1:
#     scene bg room

#     $ char1 = 0
#     $ char2 = 0
#     $ char3 = 0

#     menu:
#         "Who do you pick?"

#         "Char1":
#             $ char1 = char1 + 5
#         "Char2":
#             $ char2 = char2 + 3
#         "Char3":
#             $ char3 = char3 + 10

#     if char1 > char2 and char1 > char3 :
#         "Char1 is your soulmate"
#     elif char2 > char1 and char2 > char3:
#         "Char2 is your soulmate"
#     elif char3 > char1 and char3 > char1:
#         "Char3 is your soulmate"
    
#     return