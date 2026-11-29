## Note: This file is excluded from the repository's MIT-licensed scripts 
## and remains subject to the original author's copyright.

## The following code draws a recursive fractal snowflake image using Python.

## Required imports
from turtle import *

shape("turtle") ## Sets cursor icon to a turtle
speed(0) ## Sets drawing speed to maximum - changes animation speed.


def snowflake_side(length,levels):
    """
    Recursively draws a single snowflake segment.

    Parameters:
        length: Total length of the current segment.
        levels: Remaining recursion depth (number of subdivisions).
    """

    # Base Case: Draw a straight line segment when recursion reaches the final level (0)
    if levels==0:
        forward(length)
        return
    
    # Recursive Step: Divides the segment into thirds (1/3 scaling factor)
    # Replaces the middle third with two sides of an equilateral triangle
    length=length/3.0
    snowflake_side(length,levels-1)
    left(60)
    snowflake_side(length,levels-1)
    right(120)
    snowflake_side(length,levels-1)
    left(60)
    snowflake_side(length,levels-1)

def create_snowflake(sides,length):
    """
    Creates a fractal by combining multiple Koch curves.

    Parameters:
        sides: The number of primary polygon sides; sets number of recursion levels.
        length: Side length of the base polygon.
    """

    # Iterates through each side of the base polygon
    for n in range(sides):
        snowflake_side(length,sides)
        right(360/sides) ## Rotation

## Call for execution
create_snowflake(3,200)

## Positions turtle at top left corner of the screen
color("green")
up()
x=-300
y=275
left(90)
goto(x,y)
down()
mainloop() ## Keeps graphics window open unless closed by user
