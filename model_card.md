# 🎧 Model Card: Music Recommender Simulation - Agentic Feedback System

## Reflection and Ethics: Thinking Critically About Your AI

This project is not just about making a working recommender system, but also about thinking carefully about its limits and impact.

### Limitations and Biases
The system is limited by its small dataset and simple feature-based scoring. Because it only uses four features (genre, mood, energy, acousticness), it cannot fully capture complex user tastes. This can create bias where certain genres or styles that appear more often in the dataset get recommended more frequently, even if they are not the best match. 

### Possible Misuse and Prevention
This system could be misunderstood as a fully accurate personalization model when it is actually a simplified simulation. If used incorrectly, someone might assume the recommendations are more intelligent or “real” than they actually are. To prevent this, the system should clearly explain that it is rule-based and uses simulated feedback, not real machine learning or user behavior data.

### Reliability Observations
One surprising result was that even when weights changed significantly, the final recommendations often did not change as much as expected. This showed me that dataset size and feature overlap have a strong impact on system behavior, sometimes more than the actual weight updates.

### AI Collaboration Reflection
I used AI tools during this project for help with structuring ideas, debugging logic, and improving explanations.
- Helpful suggestion:The AI suggested adding weight clamping to prevent feature weights from becoming too extreme, which improved system stability and made behavior more consistent.
- Flawed suggestion: At one point, the AI suggested treating all features as equally important during updates, but this reduced the meaning of feedback and made personalization weaker. I changed this so updates depend on actual song features and feedback signals.

### Future Improvements
There are several ways this system could be improved. A larger and more diverse dataset would help produce more meaningful recommendation changes. Additional features, such as tempo or artist similarity, could better capture user preferences. The system could also be extended with a machine learning model or real user feedback instead of simulated signals. Adding more advanced evaluation metrics or user interaction (such as real-time input) would make the system closer to a real-world recommender.
