import mysql.connector 

def get_connection():
    connection = mysql.connector.connect(host="localhost", user="root", password="kodkod",database = "bulls_cows")
    return connection


def update_game(game_id, attempts_used, status):
    pass


def create_table():
    try:
        connection = get_connection()
        query = """CREATE TABLE IF NOT EXIST games(
        id int NOT NULL PRIMARY KEY AUTO_INCREMENT,
        secret_code VARCHAR (255),
        attempts_used int DEFAULT 0,
        status ENUM('lost','won','in_progress') DEFAULT 'in_progress')"""
        cursor = connection.cursor()
        cursor.execute(query)
        connection.commit()
    finally:
        connection.close()

def insert_game(secret_code):
    game_colors_string = f"{secret_code[0]} {secret_code[1]} {secret_code[2]} {secret_code[3]}"
    try:
        connection = get_connection()
        query = f"INSERT INTO `games`(secret_code) VALUES('{game_colors_string}')"
        cursor = connection.cursor()
        cursor.execute(query)
        connection.commit()
    finally:
        connection.close()

def get_game_status(game_id):
    try:
        connection = get_connection()
        query = f"SELECT * FROM games WHERE id = {game_id}"
        cursor = connection.cursor(dictionary = True)
        cursor.execute(query)
        response = cursor.fetchone()
        if response:
            return response
        else:
            return None
    finally:
        connection.close()

def get_secret_code(game_id):
    try:
        connection = get_connection()
        query = f"SELECT secret_code FROM games WHERE id = {game_id}"
        cursor = connection.cursor(dictionary = True)
        cursor.execute(query)
        response = cursor.fetchone()
        if response:
            return response
        else:
            return None
    finally:
            connection.close()


