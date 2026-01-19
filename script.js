async function sendMessage() {
    const userInputField = document.getElementById('user-input');
    const chatBox = document.getElementById('chat-box');
    const userInput = userInputField.value.trim();
    if (!userInput) return;

    // Add user message
    const userMsg = document.createElement('div');
    userMsg.classList.add('user-msg');
    userMsg.textContent = userInput;
    chatBox.appendChild(userMsg);
    userInputField.value = '';
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const response = await fetch('/ask', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ message: userInput })
        });

        const data = await response.json();

        // Add AI reply
        const aiMsg = document.createElement('div');
        aiMsg.classList.add('ai-msg');
        aiMsg.textContent = data.reply;
        chatBox.appendChild(aiMsg);
        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {
        console.error(error);
        const aiMsg = document.createElement('div');
        aiMsg.classList.add('ai-msg');
        aiMsg.textContent = "Oops! Something went wrong.";
        chatBox.appendChild(aiMsg);
        chatBox.scrollTop = chatBox.scrollHeight;
    }
}
