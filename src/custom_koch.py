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

## The following code draws a koch shaped fractal snowflake using Python.

## Required imports
from turtle import *

## Setup
shape("turtle") ## Sets the cursor icon to a turtle shape.
speed(0) ##Sets drawing speed to maximum - changes animation speed.

color("blue") ## Sets drawing color to blue.

def snowflake_side(levels, length, scale):
    """
    Recursively draws a Koch curve shaped segment with 70-degree angles
    and dots at the vertices.

    Parameters:
        levels: Remaining levels of recursion.
        length: Length of the current segment.
        scale: Geometric scaling factor applied at each recursive level.
    """
    ## Base Case: Draws a straight line when recursion reaches the final level (0)
    if levels == 0:
        forward(length)
        return

    ## Divides current segment into 4 scaled sub segments to form a peak (70 degrees)
    snowflake_side(levels - 1, length * scale, scale)
    left(70)
    snowflake_side(levels - 1, length * scale, scale)
    if levels == 1: ## Draws dot at smallest peaks (level 1)
        dot(int(length * scale * 0.5)) ## Diameter of circle is 50% of scaled level length
    right(140)
    snowflake_side(levels - 1, length * scale, scale)
    left(70)
    snowflake_side(levels - 1, length * scale, scale)

## Call for execution
sides = 6
for n in range(sides):
    snowflake_side(3, 75, 0.4)
    right(360 / sides)

## Positions turtle at top left corner of the screen
color("green")
up()
x=-300
y=275
left(90)
goto(x,y)
down()
mainloop() ## Keeps graphics window open unless closed by user
