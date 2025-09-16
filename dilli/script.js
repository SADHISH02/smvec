// Function to handle sending a message
async function sendMessage() {
    const userInput = document.getElementById('userInput');
    const message = userInput.value.trim();

    if (message === '') return;

    // Display user's message
    displayMessage(message, 'user');
    userInput.value = '';

    // Send message to the backend and get a response
    try {
        const response = await fetch('http://127.0.0.1:5000/chat', { // Your backend server URL
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message }),
        });
        const data = await response.json();
        displayMessage(data.reply, 'bot');
    } catch (error) {
        console.error('Error:', error);
        displayMessage('Sorry, something went wrong. Please try again.', 'bot');
    }
}

// Function to add a message to the chat box
function displayMessage(message, sender) {
    const chatBox = document.getElementById('chat-box');
    const msgDiv = document.createElement('div');
    msgDiv.textContent = message;
    msgDiv.className = sender === 'user' ? 'user-msg' : 'bot-msg';
    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight; // Auto-scroll to the latest message
}