# SPDX-License-Identifier: MIT
# Copyright (c) 2026 sanika231
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

## The following code draws a multi-colored rhombus fractal shape using Python.

## Required imports
from turtle import *

## Setup
shape("turtle") ## Sets the cursor icon to a turtle shape.
speed(0) ##Sets drawing speed to maximum - changes animation speed.

def draw_diamond(length):
    """
    Draws a single multi-colored rhombus with 70 and 110 degree angles.

    Parameters:
        length: Side length of rhombus.
    """
    left(35)
    color("red")
    forward(length)
    right(70)
    color("black")
    forward(length)
    right(110)
    color("green")
    forward(length)
    right(70)
    color("pink")
    forward(length)
    right(145)  ## Resets to initial orientation angle (35 degrees)

def snowflake_branch(levels,length):
    """
    Recursively draws one fractal snowflake arm using branching.
    
    Parameters:
        levels: Remaining recursion levels.
        length: Side length of the current rhombus.
    """
    ## Base Case: Stops animation when recursion reaches the final level (0)
    if levels == 0:
        return
    
    ## Draws the main diamond for this level
    draw_diamond(length)
    
    ## Moves to the far tip of the diamond (to branch out)
    up()
    forward(length*1.6)
    down()
    
    ## Draws left, center, and right branches of smaller diamonds
    for angle in [-45,0,45]:
        left(angle)
        snowflake_branch(levels-1, length/2)
        right(angle)
        
    ## Reorients back to the base of current diamond (backtracking)
    up()
    backward(length*1.6)
    down()

## Draws 6 branches around the center to form a complete snowflake shape - execution call
for i in range(6):
    snowflake_branch(3,60)
    right(60)

## Positions turtle at top left corner of the screen
color("green")
up()
x=-300
y=275
left(90)
goto(x,y)
down()
mainloop() ## Keeps graphics window open unless closed by user
