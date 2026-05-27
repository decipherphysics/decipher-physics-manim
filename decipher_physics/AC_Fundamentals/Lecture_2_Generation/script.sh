#!/bin/bash

# Manim Batch Runner Script
# This script runs multiple manim commands one after another

echo "Starting Manim batch rendering..."
echo "=================================="

# Command 1: Run IntroScene
echo "Rendering IntroScene..."
manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_2_Generation/Generator1.py Generator1 -wo --uhd
manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_2_Generation/Generator2.py Generator2 -wo --uhd
manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_2_Generation/ACGeneration.py Generator3 -wo --uhd


echo "=================================="
echo "All scenes rendered successfully!"
echo "Batch rendering complete!"

# Optional: Open the output folder
# open /path/to/your/output/folder
