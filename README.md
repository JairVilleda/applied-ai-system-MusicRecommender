# 🎵 Music Recommender Simulation - Agentic Feedback System

## Original Project: 

The original project was the Music Recommender Simulation. It loaded a dataset of songs from a CSV file and ranked them based on similarity to a user profile. Each song was scored using fixed weights for features such as genre, mood, energy, and acousticness, and explanations were provided for each recommendation. However, the system was static and did not adapt or learn from user feedback.

---

## Agentic Music Recommender

This project extends the original recommender into an agentic AI system with a feedback loop and a built-in evaluation layer (reliability harness). The system recommends songs, simulates user feedback (liked/disliked songs), updates internal feature weights, and evaluates how those changes affect future recommendations. The evaluation layer acts as a reliability mechanism by measuring behavior shift (how recommendations change after feedback) and ensuring stability through determinism checks. This creates a multi-step agentic workflow: recommend → receive feedback → update weights → re-rank → evaluate results. Although the system is rule-based, it demonstrates how a simple model can mimic adaptive AI behavior through feedback-driven updates and self-evaluation. To clearly show this behavior, the system runs across two contrasting user profiles (High-Energy Pop and Chill Jazz) and evaluates performance under multiple feedback scenarios (user liked all song recommendatinos, user disliked all song recommendations, mixed feedback).

---

## Architecture Overview

The system follows a closed-loop pipeline where recommendations are generated, evaluated, and improved through feedback.

### 1. Input Layer
- User profile containing:
  - favorite_genre
  - favorite_mood
  - target_energy
  - target_acousticness  
- Uses two contrasting profiles (High-Energy Pop and Chill Jazz)
   - Note: The two 

### 2. Scoring Engine
- Each song is scored using a weighted combination of features:
  - Genre match
  - Mood match
  - Energy similarity
  - Acousticness similarity  
- Outputs a numeric score and explanation for each song

### 3. Recommendation Output
- Songs are ranked by score
- Top-k results are returned to the user with explanations

### 4. Feedback Loop (Agentic Component)
- Simulated user feedback (like/dislike) is applied to recommended songs  
- Feedback is used to adjust internal feature weights

### 5. Learning Update
- Feature weights are increased or decreased based on feedback  
- Weights are clamped within a safe range to maintain stability

### 6. Evaluation Layer
- Behavior Shift: Measures how recommendations change after feedback  
- Stability Check: Ensures consistent results across multiple runs  

**Diagram**
![Music Recommender Agentic Diagram](assets/music-recommender-agentic-diagram.png)

---

## Setup Instructions

1. pip install -r requirements.txt
2. python main.py

When the program starts, you will see:

Select a mode:
  1 — Run profile stress tests, then agentic demo
  2 — Skip profile tests, go straight to agentic demo

Enter 1 to run all predefined profile tests
Enter 2 to skip directly to the agentic recommender demo

If you select option 1:
The program runs multiple profile stress tests. Each profile outputs top ranked songs and feature-based explanations for scoring

Then the Agentic Demo runs (or where option 2 starts at)
For each user profile:
- High-Energy Pop
- Chill Jazz
Each Profile is tested under 3 scenarios:
- All disliked songs
- All liked songs
- Mixed feedback
For each scenario, the program shows:
- Initial recommendations
- Updated weights after feedback
- New recommendations
- Behavior shift metrics (overlap + ranking changes)
- Determinism check

---

## Sample Interactions

This section demonstrates how the recommender system behaves under different user profiles and feedback conditions. It shows how recommendations change before and after learning from simulated user feedback, along with updates to internal feature weights and ranking behavior.

The system is tested across two distinct user profiles:
- High-Energy Pop (high energy, low acousticness preference)
- Chill Jazz (low energy, high acousticness preference)

Each profile is evaluated under three feedback scenarios:
- All Disliked
- All Liked
- Mixed Feedback

The results highlight adaptive learning behavior, deterministic outputs, and sensitivity to user preferences.

--------------------------------
# USER PROFILE: High-Energy Pop
   favorite_genre: pop
   favorite_mood: happy
   target_energy: 0.85
   target_acousticness: 0.15
--------------------------------
This profile prefers upbeat, energetic pop music with low acousticness.

1. ALL DISLIKED FEEDBACK TEST

### Before Learning
Initial weights:
genre: 1.00  
mood: 0.50  
energy: 1.00  
acousticness: 1.00  

Top recommendations:
Sunrise City by Neon Echo (3.44)  
Gym Hero by Max Pulse (2.82)  
Rooftop Lights by Indigo Parade (2.21)  
Block Party Anthem by DJ Cortex (1.90)  
Storm Runner by Voltline (1.89)  

### After Feedback (0 liked, 5 disliked)

Updated weights:
genre: 0.10  
mood: 0.10  
energy: 0.10  
acousticness: 0.70  

Behavior Shift:
Before: ['Sunrise City', 'Gym Hero', 'Rooftop Lights', 'Block Party Anthem', 'Storm Runner']  
After : ['Sunrise City', 'Gym Hero', 'Storm Runner', 'Rooftop Lights', 'Block Party Anthem']  

Overlap Score: 1.00  
Rank Shift Score: 0.20  

2. ALL LIKED FEEDBACK TEST

### Before Learning
Same initial recommendations and weights.

### After Feedback (5 liked, 0 disliked)

Updated weights:
genre: 3.00  
mood: 2.50  
energy: 2.72  
acousticness: 1.30  

Behavior Shift:
Before: same ordering  
After : same ordering  

Overlap Score: 1.00  
Rank Shift Score: 0.00  

3. MIXED FEEDBACK TEST

### After Feedback (2 liked, 3 disliked)

Updated weights:
genre: 0.60  
mood: 0.10  
energy: 0.68  
acousticness: 0.88  

Behavior Shift:
Before: ['Sunrise City', 'Gym Hero', 'Rooftop Lights', 'Block Party Anthem', 'Storm Runner']  
After : ['Sunrise City', 'Gym Hero', 'Block Party Anthem', 'Storm Runner', 'Night Drive Loop']  

Added: Night Drive Loop  
Removed: Rooftop Lights  

Overlap Score: 0.80  
Rank Shift Score: 0.12  

---------------------------
# USER PROFILE: Chill Jazz
   favorite_genre: jazz
   favorite_mood: melancholic
   target_energy: 0.3
   target_acousticness: 0.7
---------------------------
This profile prefers low-energy, acoustic-heavy, jazz/lofi-style music.

1. ALL DISLIKED FEEDBACK TEST

### Before Learning
Coffee Shop Stories by Slow Stereo  
Moonlight Sonata Reborn by Clara Voss  
Midnight Coding by LoRoom  
Focus Flow by LoRoom  
Library Rain by Paper Lanterns  

### After Feedback (0 liked, 5 disliked)

Updated weights:
genre: 0.10  
mood: 0.10  
energy: 0.30  
acousticness: 0.10  

Behavior Shift:
Before: ['Coffee Shop Stories', 'Moonlight Sonata Reborn', 'Midnight Coding', 'Focus Flow', 'Library Rain']  
After : ['Coffee Shop Stories', 'Moonlight Sonata Reborn', 'Spacewalk Thoughts', 'Library Rain', 'Midnight Coding']  

Added: Spacewalk Thoughts  
Removed: Focus Flow  

Overlap Score: 0.80  
Rank Shift Score: 0.19  


2. ALL LIKED FEEDBACK TEST

### Before Learning
Same initial recommendations and weights.

### After Feedback (5 liked, 0 disliked)

Updated weights:
genre: 3.00  
mood: 2.50  
energy: 1.70  
acousticness: 2.68  

Behavior Shift:
Before: same ordering  
After : same ordering  

Overlap Score: 1.00  
Rank Shift Score: 0.00  

3. MIXED FEEDBACK TEST

### After Feedback (2 liked, 3 disliked)

Updated weights:
genre: 0.60  
mood: 0.10  
energy: 0.77  
acousticness: 0.80  

Behavior Shift:
Before: ['Coffee Shop Stories', 'Moonlight Sonata Reborn', 'Midnight Coding', 'Focus Flow', 'Library Rain']  
After : ['Coffee Shop Stories', 'Midnight Coding', 'Focus Flow', 'Library Rain', 'Moonlight Sonata Reborn']  

Added: Night Drive Loop  
Removed: Rooftop Lights  

Overlap Score: 1.00  
Rank Shift Score: 0.30  

---

## Design Decisions

I built this system as a rule-based recommender instead of using machine learning because I wanted the behavior to be easy to understand and clearly show how feedback changes recommendations. This direction also made more sense for the goal of the project, since real-world recommenders often adjust results based on user feedback signals, even if the internal systems are more complex. The system uses a simple linear weighted scoring approach with four features: genre, mood, energy, and acousticness. This makes it easy to see why a song is ranked higher or lower. I also used a direct feedback loop where likes and dislikes update these weights, so the system can “learn” from user behavior in a visible way. Weight clamping was added to keep the values from becoming too extreme and to maintain stable recommendations over time. The main trade-off is that this approach is much simpler and more interpretable than a machine learning model, but it cannot capture complex or hidden user preferences. It also does not scale as well to large or real-world datasets. However, for this project, the simplicity helps demonstrate how an agent-like feedback loop works in a clear and controlled way.

## Testing Summary

The testing process focused on checking whether the recommender actually changes its behavior after feedback and whether it stays stable across multiple runs. Overall, the system worked as expected: feedback consistently updated the feature weights, and the recommendations changed in response to those updates. What worked well was the feedback loop. In all test cases (all liked, all disliked, and mixed feedback), the system adjusted weights in a way that matched the direction of the feedback. The determinism tests also passed, meaning the same input always produced the same output, which made the system reliable and easy to debug. What did not work as strongly at first was how noticeable the recommendation changes were. In earlier versions, the idea was that feedback would lead to large shifts in ranking, but in practice the changes were often subtle. This helped me realize that with a small dataset and only a few features, even large weight updates may not drastically change results. What I learned is that system behavior depends heavily on dataset size, feature design, and how scoring is structured. I also learned that “learning” in a system like this does not always mean dramatic changes—it can be small but still meaningful shifts in ranking and weights. This helped me understand the difference between a simple adaptive system and a full machine learning model.

## Reflection on AI and problem-solving
This project helped me understand how AI systems can be built from simple parts, not just complex machine learning models. By using a rule-based system with a feedback loop, I was able to see how “learning” can happen through small, controlled updates instead of training a model. I learned that the way a system is designed matters just as much as the data it uses. Small choices, like how features are weighted or how feedback is applied, can strongly affect the results. I also learned that testing is important because it shows whether the system is actually changing in a meaningful way or just producing similar outputs. Overall, this project showed me that problem-solving in AI is not only about choosing advanced algorithms, but also about designing clear systems that behave in predictable and understandable ways.

---

## Loom Video Link
https://www.loom.com/share/2a9b1eea487840e9a95389c2f74becde
