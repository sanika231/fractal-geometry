## Note: This file is excluded from the repository's MIT-licensed scripts 
## and remains subject to the original author's copyright.

## The following code draws a fractal tree image using Python.

## Required imports
from turtle import *

## Setup
shape("turtle") ## Sets the cursor icon to a turtle shape.
speed(0) ##Sets drawing speed to maximum - changes animation speed.

def tree(size, levels, angle):
    """
    Recursively draws a symmetrical fractal tree.
    
    Parameters:
    size: Length of the current branch in pixels.
    levels: Remaining recursion depth (higher numbers create more branches).
    angle: Angle in degrees at which new branches split off.
    """
    # Base Case: Stop branching when recursion reaches the final level (0)
    if levels==0:
        color("green")
        dot(size) # Draw a green leaf at the tip of the final branch
        color("black") # Reset pen color to black for the branches
        return # Exits this branch call and backtracks to the previous fork

    forward(size) ## Draws the main trunk or current branch segment
    right(angle) ## Turns right to recursively draw the entire right subtree

    tree(size*0.8,levels-1,angle) ## Recursively draws the right subtree

    left(angle*2) ## Turns left past the center line (2 * angle) to draw left side of tree

    tree(size*0.8,levels-1,angle)  ## Recursively draws the left subtree

    ## Backtracking: restores original orientation (angle and position)
    right(angle) 
    backward(size)

## Call for execution
left(90)
tree(70,8,30)

## Positions turtle at top left corner of the screen
color("green")
up()
x=-300
y=275
left(90)
goto(x,y)
down()
mainloop() ## Keeps graphics window open unless closed by user
