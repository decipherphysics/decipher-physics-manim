# ACContext3 Storyboard
## Continuation from ACContext2 - Based on Narration Script

### PART 1: "We've Solved It... Or Have We?"
- **Visual**: Keep the updater equations visible (voltage at 400,000 V, current, power lost, percentage showing very low loss ~0.01%)
- **Animation**: 
  - FlashAround the percentage text showing low power loss
  - Fade in text: "Amazing, so we've solved the problem."
  - Brief pause (~1 second)
  - Fade in text below: "Well, not exactly."
- **Timing**: ~3 seconds

### PART 2: The DC Voltage Problem
- **Visual**: 
  - Keep equations visible
  - Fade in/keep Edison image visible on left side
  - Highlight the voltage value (400,000 V) in the I equation
- **Animation**:
  - FlashAround the voltage value (400,000 V) in the I equation
  - Fade in text: "Achieving a voltage like this, is easier said than done."
  - Below that: "In fact, when using a direct current, there is no easy, cheap, or efficient way of increasing the voltage, at least at this time in history."
  - Show a simple diagram on right side:
    - DC Generator symbol → (blocked arrow with X) → High Voltage (400,000 V)
    - Text: "Edison couldn't do it."
  - Optional: Brief note: "We'll talk a bit more about how generators work in the next part, but to cut a long story short, Edison couldn't do it."
- **Timing**: ~6-7 seconds

### PART 3: The Step-Down Problem
- **Visual**: 
  - Fade out DC generator diagram
  - Show a simple power transmission diagram:
    - Power Station (left) → High Voltage Lines (400,000 V) → House (right)
  - House should be clearly marked
- **Animation**:
  - Fade in text: "Also, just increasing the voltage to run through the power lines wasn't the end of the story."
  - Show voltage value (400,000 V) next to house with warning symbol (red X or danger sign)
  - Text: "If that amount of voltage was supplied to a house, you could basically expect the house to explode."
  - Show explosion effect on house (red flash, particles, or simple red glow expanding)
  - Text: "So we also need to change the voltage back to a normal value after going through the power lines."
  - Show step-down transformer symbol (or simple diagram) between lines and house
  - Show voltage decreasing: 400,000 V → 100 V at house
- **Timing**: ~7-8 seconds

### PART 4: Edison's Solution - Back to Low Voltage
- **Visual**: 
  - Fade out high voltage transmission diagram
  - Keep equations visible
  - Show map of New York City (same as before)
- **Animation**:
  - Fade in text: "So Edison was stumped, and proposed just leaving the voltage at the operating voltage."
  - Update voltage in equation back to 100 V (animate voltage_tracker from 400,000 to 100)
  - Show current increase back to 1000 A
  - Show power loss percentage increase back to 99.8%
  - Text: "His method still worked as long as there were power stations every mile or so."
  - Show grid of power stations on NYC map (every mile, dense grid)
  - Text: "But this was extremely inefficient, not to mention impractical."
- **Timing**: ~6 seconds

### PART 5: NYC Calculation - 100 Stations Needed
- **Visual**: 
  - Keep NYC map visible with dense power station grid
  - Show calculation area on right side
- **Animation**:
  - Fade in text: "According to my calculations..."
  - Show calculation step by step:
    - "New York City area: ~300 square miles"
    - "Power station coverage: 1 mile radius"
    - "Area per station: π × 1² ≈ 3.14 square miles"
    - "Stations needed: 300 / 3.14 ≈ 100 stations"
  - Highlight the final result: "~100 stations to cover New York City alone"
  - Text: "and these would all have to be in the city itself, which would take up a lot of space."
  - Emphasize the dense grid of 100 power stations on the map
  - Maybe show a zoom-in of a small area showing how dense they are
- **Timing**: ~8-9 seconds

### PART 6: Modern Reality - 2025 NYC
- **Visual**: 
  - Keep NYC map visible
  - Clear calculation area (or move to side)
- **Animation**:
  - Fade in text: "But in 2025..."
  - Show modern NYC map (same map, but different power station layout)
  - Text: "New York City runs perfectly fine with only 24 power stations in the city limits"
  - Show 24 power stations on map (sparse, well-distributed, clearly fewer than before)
  - Text: "and another 20 plants many miles away"
  - Show 20 stations outside city limits (far away, maybe with distance indicators)
  - Create visual contrast:
    - Fade in/out comparison: 100 stations (dense, old) vs 24 stations (sparse, new)
    - Maybe use different colors: old = RED/orange, new = GREEN
- **Timing**: ~7-8 seconds

### PART 7: The Central Question
- **Visual**: 
  - Keep modern map visible with 24 stations
  - Clear most text, keep map prominent
- **Animation**:
  - Fade in large, prominent text: "How is that possible?"
  - Brief pause (~1 second)
  - Fade in text below: "How can we avoid these huge losses in power, while still providing energy to hundreds of millions of people?"
  - FlashAround the question text (maybe twice)
  - Hold on this question
  - Optional: Fade to slightly darker background, keeping question prominent
- **Timing**: ~5-6 seconds

## Total Estimated Time: ~42-48 seconds

## Visual Elements Needed:
1. **Edison image** (reuse from ACContext1/2)
2. **DC generator diagram** (simple symbol with blocked arrow)
3. **Power transmission diagram**:
   - Power Station → High Voltage Lines → Transformer → House
   - Voltage labels: 400,000 V → 100 V
4. **NYC map** (detailed, same as ACContext1/2)
5. **Power station symbols**:
   - Dense grid (100 stations) - RED/orange color
   - Sparse grid (24 stations) - GREEN color
6. **Calculation equations** (area, coverage, number of stations)
7. **Explosion effect** (simple red flash/glow on house)
8. **Transformer symbol** (simple diagram between lines and house)
9. **Distance indicators** (for 20 plants "many miles away")

## Color Scheme:
- **RED**: Warnings, dangers (explosion, high voltage to house, old inefficient method)
- **GREEN**: Solutions, modern approach (24 stations, efficient)
- **YELLOW**: Highlights, flashes (FlashAround animations)
- **WHITE**: Main text
- **PURPLE**: Voltage values
- **ORANGE**: Old/dense power stations (100 stations)
- **BLUE**: Technical elements (transformers, calculations)

## Animation Techniques:
- **Smooth transitions**: FadeIn/FadeOut for text
- **ReplacementTransform**: For equations updating
- **FlashAround**: For emphasis on key values/questions
- **ValueTracker animations**: For voltage/current/power updates
- **Visual contrast**: Side-by-side or fade-in/out comparisons (100 vs 24 stations)
- **Zoom effects**: For emphasizing density of power stations

## Key Transitions:
1. High voltage solution → DC problem → Step-down problem → Back to low voltage
2. Low voltage → NYC calculation → Modern reality → Question
3. Use consistent map throughout, just change power station density/color

## Notes:
- Keep updater equations visible through PART 1-4, then fade out for calculations
- The map should be the central visual element for PART 4-7
- The question at the end should be the dramatic conclusion, setting up for the next scene (AC/transformers solution)
- Make sure the contrast between 100 stations (old) and 24 stations (new) is very clear visually
