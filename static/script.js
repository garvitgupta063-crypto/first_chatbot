const chatBox = document.getElementById('chat-box');
const userInput = document.getElementById('user-input');

// Handle Enter key
userInput.addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

function sendMessage() {
    const message = userInput.value.trim();
    if (message === "") return;

    // 1. Add User Message to Chat
    appendMessage(message, 'user-message');
    userInput.value = '';

    // 2. Show Loading Indicator (Optional)
    // appendMessage("Thinking...", 'bot-message'); 

    // 3. Send to Backend
    fetch('/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        // 4. Add Bot Response
        appendMessage(data.reply, 'bot-message');
    })
    .catch(error => {
        console.error('Error:', error);
        appendMessage("Error connecting to server.", 'bot-message');
    });
}

function appendMessage(text, className) {
    const msgDiv = document.createElement('div');
    msgDiv.classList.add('message', className);
    msgDiv.innerHTML = `<p>${text}</p>`;
    chatBox.appendChild(msgDiv);
    
    // Auto scroll to bottom
    chatBox.scrollTop = chatBox.scrollHeight;
}