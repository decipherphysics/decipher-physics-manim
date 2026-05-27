#!/bin/bash

# Manim Batch Runner Script
# This script runs multiple manim commands one after another

echo "Starting Manim batch rendering..."
echo "=================================="

# Command 1: Run IntroScene
echo "Rendering IntroScene..."
manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/capacitor_copy.py Capacitor1 -wo --uhd

# Check if the previous command succeeded
if [ $? -ne 0 ]; then
    echo "Error: IntroScene failed to render!"
    exit 1
fi

echo "IntroScene completed successfully!"
echo ""

# Command 2: Add your second scene here
echo "Rendering SecondScene..."
manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/capacitor_copy.py Capacitor2 -wo --uhd
# Command 3: Add your third scene here
echo "Rendering ThirdScene..."
manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/capacitor_copy.py Capacitor3 -wo --uhd
# Add more commands as needed...
echo "Rendering FourthScene..."
manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/capacitor_copy.py Capacitor4 -wo --uhd
echo "Rendering FifthScene..."                                                                                                                                           
manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/capacitor_copy.py Capacitor5 -wo --uhd
echo "Rendering SixthScene..."                                                                                                                                           
manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/capacitor_copy.py Capacitor6 -wo --uhd

manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/capacitor_copy.py Capacitor7 -wo --uhd

manimgl /Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/capacitor_copy.py Capacitor8 -wo --uhd

echo "=================================="
echo "All scenes rendered successfully!"
echo "Batch rendering complete!"

# Optional: Open the output folder
# open /path/to/your/output/folder
