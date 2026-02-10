from flask import Flask, request, jsonify
from flask_cors import CORS
import openai

app = Flask(__name__)
CORS(app)
openai.api_key = 'your-openai-api-key'  # Replace with your actual key

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Stress Relief Chatbot</title>
        <style>
            body { font-family: Arial, sans-serif; background-image: url('https://images.unsplash.com/photo-1506905925346-21bda4d32df4?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80'); background-size: cover; background-position: center; margin: 0; padding: 0; display: flex; justify-content: center; align-items: center; height: 100vh; }
            #chat { width: 95%; max-width: 450px; background-color: rgba(255, 255, 255, 0.9); border-radius: 15px; box-shadow: 0 6px 15px rgba(0,0,0,0.1); padding: 25px; display: flex; flex-direction: column; height: 85vh; max-height: 650px; position: relative; transition: box-shadow 0.3s ease, transform 0.3s ease; }
            #chat:hover { box-shadow: 0 8px 20px rgba(0,0,0,0.2); transform: translateY(-2px); }
            #messages { flex: 1; overflow-y: auto; margin-bottom: 10px; padding: 10px; border: 1px solid #ddd; border-radius: 5px; background-color: #fafafa; }
            .message { margin: 5px 0; padding: 10px; border-radius: 10px; max-width: 80%; }
            .user { background-color: #007bff; color: white; align-self: flex-end; margin-left: auto; }
            .bot { background-color: #e9ecef; color: #333; }
            #input-container { display: flex; gap: 10px; }
            #input { flex: 1; padding: 10px; border: 1px solid #ccc; border-radius: 5px; font-size: 16px; }
            button { padding: 10px 15px; background-color: #28a745; color: white; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; }
            button:hover { background-color: #218838; }
        </style>
    </head>
    <body>
        <div id="chat">
            <div id="messages"></div>
            <div id="input-container">
                <input id="input" placeholder="How are you feeling?">
                <button onclick="sendMessage()">Send</button>
            </div>
        </div>
        <script>
            function sendMessage() {
                const input = document.getElementById('input');
                const messages = document.getElementById('messages');
                const userMsg = input.value.trim();
                if (!userMsg) return;
                const userDiv = document.createElement('div');
                userDiv.className = 'message user';
                userDiv.textContent = userMsg;
                messages.appendChild(userDiv);
                input.value = '';
                fetch('/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: userMsg })
                })
                .then(res => res.json())
                .then(data => {
                    const botDiv = document.createElement('div');
                    botDiv.className = 'message bot';
                    botDiv.textContent = data.response;
                    messages.appendChild(botDiv);
                    messages.scrollTop = messages.scrollHeight;
                })
                .catch(err => {
                    console.error('Error:', err);
                    alert('Error connecting to server. Check if Flask is running.');
                });
            }
            document.getElementById('input').addEventListener('keypress', function(e) {
                if (e.key === 'Enter') sendMessage();
            });
        </script>
    </body>
    </html>
    '''

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_msg = data.get('message', '')
        response = get_response(user_msg)
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'response': 'Sorry, something went wrong. Try again.'}), 500

def get_response(msg):
    msg_lower = msg.lower()

    if 'hi'in msg_lower or 'hi' in msg_lower:
        return"hello dear tell me how can I help you..?"
    
    if 'breathe' in msg_lower or 'breathing' in msg_lower:
        return "Let's do some deep breathing: Inhale for 4 seconds, hold for 7, exhale for 8. Repeat 5 times. How does that feel? Remember, you've got this."
    
    if 'work' in msg_lower or 'job' in msg_lower:
        return "Work stress is common, but you can manage it. Try stepping away for a 5-minute walk, listing 3 things you're grateful for, or practicing a quick affirmation like 'I am capable and calm.' What's one thing stressing you at work? Think of one thing you're proud of today."
    
    if 'sleep' in msg_lower or 'tired' in msg_lower:
        return "Sleep issues can heighten stress. Visualize a calm scene: Lie down, close your eyes, and imagine a peaceful beach with gentle waves. Did that help a bit? Every step toward rest counts."
    
    if 'anxious' in msg_lower or 'worry' in msg_lower:
        return "Anxiety can be tough. Repeat this affirmation: 'I am calm and in control.' Breathe deeply while saying it. What's making you anxious right now? You are stronger than you know."
    
    if 'overwhelmed' in msg_lower or 'too much' in msg_lower:
        return "Feeling overwhelmed? Ground yourself: Name 5 things you can see around you. It helps refocus. What's piling up? Take it one moment at a time—you've overcome challenges before."
    
    if 'lonely' in msg_lower or 'alone' in msg_lower:
        return "Loneliness is hard. Reach out to a friend for a quick chat or hug a pet. You're not alone in this. What's one thing you miss? Remember, connections are all around you."
    
    if 'exercise' in msg_lower or 'workout' in msg_lower:
        return "Exercise can melt stress and boost your mood. Try a 10-minute stretch: Reach for the sky and twist gently, or go for a brisk walk. How do you feel after? Your body and mind will thank you."
    
    if 'meditation' in msg_lower or 'mindful' in msg_lower:
        return "Meditation rocks for calm and clarity. Sit quietly, focus on your breath for 2 minutes, or try a guided app like Headspace. What thoughts come up? Embrace the peace within."
    
    if 'food' in msg_lower or 'eat' in msg_lower or 'hungry' in msg_lower:
        return "Stress eating happens. Opt for a healthy snack like nuts or fruit. Chew slowly and enjoy. What's your go-to comfort food? Nourish your body with kindness."
    
    if 'sad' in msg_lower or 'sadness' in msg_lower or 'depressed' in msg_lower or 'down' in msg_lower:
        return "I'm sorry you're feeling sad—it's completely okay to have those days. Try listening to your favorite uplifting song, journaling your thoughts, or taking a short walk outside. What's one small thing that might brighten your day? Light will return."
    
    prompt = f"""
    You are a friendly stress relief chatbot. Respond empathetically to the user's message about stress: "{msg}".
    - Acknowledge their feelings warmly.
    - Suggest a simple relaxation technique (e.g., progressive muscle relaxation, positive visualization, or a quick stretch).
    - Keep responses short (under 100 words) and encouraging.
    - Do not give medical advice; suggest professional help if it seems severe.
    - End with an open question to continue the conversation.
    - Add positive elements like affirmations, gratitude prompts, or motivational phrases.
    Example 1: If they say "I'm overwhelmed," respond: "I hear you—overwhelm is tough. Try tensing and relaxing your shoulders. What else is on your mind? You've got this."
    """
    
    try:
        ai_response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=150,
            temperature=0.7
        )
        return ai_response.choices[0].text.strip()
    except:
        return "I'm here to help with stress. Try a quick breathing exercise: Inhale for 4, exhale for 4. Tell me more about what's bothering you. Remember, you're not alone."

if __name__ == '__main__':
    app.run(debug=True)