from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from data import get_colors
import db
import random


def generate_secret_code():
    colors = get_colors()
    game_colors = []
    for _ in range (4):
        while True:
            index = random.randint(0,5)
            if colors[index] in game_colors:
                continue
            else:
                game_colors.append(colors[index])
                break
    
    return game_colors

class AGuess():
    guess: list[str]

app = FastAPI()
colors = get_colors()
print (colors)


@app.post("/games")
def start_game():
    secret_code = generate_secret_code()
    db.insert_game(secret_code)

        

@app.post("/games/{game_id}/guesses")
def guess(game_id:int,guess: AGuess):
    color_guess = guess.guess
    my_game = get_game_status(game_id)
    if my_game == "404":
        return 404
    elif my_game["status"] != "in_progress":
        return (409,"Game Already Over")
    else:
        if len(color_guess) != 4:
            return "Invalid color input"
        new_color_list = [color.lower().strp() for color in color_guess ]

        for color in new_color_list:
            if color not in colors:
                return 'Invalid COLORS'
    pass    


def get_secret_code(game_id):
    secret_code = db.get_secret_code(game_id)
    my_secret_code = secret_code["secret_code"].split(" ")
    return my_secret_code


def score_guess(guessed_colors, secret_code):
    bulls = 0
    hits = 0
    for  i in range (4):
        if guessed_colors[i] == secret_code[i]:
            bulls+=1
        elif guessed_colors[i] in secret_code:
            hits+=1

    return (bulls,hits)

    
@app.get("/games/{game_id}/status")
def get_game_status(game_id:int):
    game_status = db.get_game_status(game_id)
    game_status = get_game_status(game_id)
    if game_status == None:
        return ("404")
    else:
        return game_status


