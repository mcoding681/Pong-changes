from random import choice, random
from turtle import *
from freegames import vector

# Set drawing color
color('#FFDC00')  # Set drawing color to light yellow

state = {1: 0, 2: 0}
hits = {1: 0, 2: 0}
FRAME_RATE = 30  # Frame rate for game updates (milliseconds)
key_pressed = {1: '', 2: ''}  # Store pressed keys for continuous movement


def value():
  """Randomly generate value between (-5, -3) or (3, 5)."""
  return (3 + random() * 2) * choice(
      [1, -1])  # Random value within range (-5, -3) or (3, 5)


ball = vector(0, 0)
ball2 = vector(0, 0)
aim = vector(value(), value())
aim2 = vector(value(), value())


def move(player, change):
  """Move player's paddle position by the specified change."""
  state[player] += change
  state[player] = max(-200, min(
      200, state[player]))  # Limit paddle movement within the game area


def rectangle(x, y, width, height):
  """Draw a rectangle at (x, y) with given width and height."""
  up()
  goto(x, y)
  down()
  begin_fill()
  for _ in range(2):
    forward(width)
    left(90)
    forward(height)
    left(90)
  end_fill()


def draw_paddle_2():
  """Draw the right-side paddle."""
  rectangle(190, state[2], 10, 100)  # Draw the paddle on the right side
  update()
  ontimer(draw_paddle_2, FRAME_RATE)  # Redraw the paddle continuously


def ai_move():
  """Move the AI paddle based on the balls' positions."""
  # Calculate the distance between the AI paddle and each ball
  distance_ball1 = abs(ball.y - state[2])
  distance_ball2 = abs(ball2.y - state[2])

  # Choose the closest ball
  if distance_ball1 <= distance_ball2:
    target = ball.y
  else:
    target = ball2.y

  # Gradually adjust the AI paddle towards the target
  if state[2] < target:
    move(2, min(20, target - state[2]))
  elif state[2] > target:
    move(2, max(-20, target - state[2]))

  ontimer(ai_move, FRAME_RATE)  # Continuously update AI paddle movement


def draw():
  """Draw the game elements and move the pong balls."""
  clear()

  rectangle(-200, state[1], 10, 100)  # Draw left-side paddle
  rectangle(190, state[2], 10, 100)  # Draw right-side paddle

  ball.move(aim)
  ball2.move(aim2)

  x = ball.x
  y = ball.y
  up()
  goto(x, y)
  dot(10)  # Draw ball 1

  x2 = ball2.x
  y2 = ball2.y
  up()
  goto(x2, y2)
  dot(10)  # Draw ball 2

  update()

  # Ball 1 bouncing off walls
  if y < -200 or y > 200:
    aim.y = -aim.y

  # Ball 1 - reset to center if it goes out of bounds horizontally
  if x < -210:
    ball.x = 0
    ball.y = 0
    aim.x = value()
    aim.y = value()
  elif x > 210:
    ball.x = 0
    ball.y = 0
    aim.x = value()
    aim.y = value()

  # Ball 2 bouncing off walls
  if y2 < -200 or y2 > 200:
    aim2.y = -aim2.y

  # Ball 2 - reset to center if it goes out of bounds horizontally
  if x2 < -210:
    ball2.x = 0
    ball2.y = 0
    aim2.x = value()
    aim2.y = value()
  elif x2 > 210:
    ball2.x = 0
    ball2.y = 0
    aim2.x = value()
    aim2.y = value()

  # Ball 1 bouncing off paddles
  if -200 < x < -190 and state[1] - 50 < y < state[1] + 50:
    aim.x = -aim.x
  if 190 < x < 200 and state[2] - 50 < y < state[2] + 50:
    aim.x = -aim.x

  # Ball 2 bouncing off paddles
  if -200 < x2 < -190 and state[1] - 50 < y2 < state[1] + 50:
    aim2.x = -aim2.x
  if 190 < x2 < 200 and state[2] - 50 < y2 < state[2] + 50:
    aim2.x = -aim2.x

  ontimer(draw, FRAME_RATE)  # Update game state every FRAME_RATE milliseconds


# Adjustment: Change the movement speed for continuous movement
CONTINUOUS_MOVE_INCREMENT = 1.0  # Increment value for continuous movement
CONTINUOUS_MOVE_DELAY = 10  # Delay in milliseconds for continuous movement


def move_continuous():
  """Move the paddles continuously if keys are pressed."""
  if key_pressed[1] == 'w':
    move(1, CONTINUOUS_MOVE_INCREMENT)
  elif key_pressed[1] == 's':
    move(1, -CONTINUOUS_MOVE_INCREMENT)

  if key_pressed[2] == 'Up':
    move(2, CONTINUOUS_MOVE_INCREMENT)
  elif key_pressed[2] == 'Down':
    move(2, -CONTINUOUS_MOVE_INCREMENT)

  ontimer(move_continuous,
          CONTINUOUS_MOVE_DELAY)  # Introduce a delay for continuous movement


def on_key_press(player, key):
  """Function to handle key press events."""
  key_pressed[player] = key


def on_key_release(player, key):
  """Function to handle key release events."""
  key_pressed[player] = ''


# Set up the game window
screen = Screen()
screen.setup(width=420, height=420)  # Set up the game window size
screen.bgcolor('#001F3F')  # Set background color to dark blue
screen.title("Pong Game")
hideturtle()  # Hide the turtle icon
tracer(False)  # Disable screen updates
listen()  # Listen for events

# Set up key controls for player movements
onkeypress(lambda: on_key_press(1, 'w'),
           'w')  # Player 1 moves up with 'w' key press
onkeypress(lambda: on_key_press(1, 's'),
           's')  # Player 1 moves down with 's' key press
onkeyrelease(lambda: on_key_release(1, 'w'),
             'w')  # Player 1 stops moving up with 'w' key release
onkeyrelease(lambda: on_key_release(1, 's'),
             's')  # Player 1 stops moving down with 's' key release

# Optional player 2 controls (if you want 2-player mode instead of AI)
onkeypress(lambda: on_key_press(2, 'Up'),
           'Up')  # Player 2 moves up with arrow up key
onkeypress(lambda: on_key_press(2, 'Down'),
           'Down')  # Player 2 moves down with arrow down key
onkeyrelease(lambda: on_key_release(2, 'Up'),
             'Up')  # Player 2 stops moving up
onkeyrelease(lambda: on_key_release(2, 'Down'),
             'Down')  # Player 2 stops moving down

ai_move()  # Start AI movement
draw_paddle_2()  # Start drawing the paddle on the right side
draw()  # Start the game loop
move_continuous()  # Start the continuous movement
screen.mainloop()  # Keep the game window open and responsive
