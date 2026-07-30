const messageInput = document.getElementById("message");
const chat = document.getElementById("chat");
const statusText = document.getElementById("status");
const sendButton = document.getElementById("sendButton");
const clearButton = document.getElementById("clearButton");

messageInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        event.preventDefault();
        sendMessage();
    }
});

clearButton.addEventListener("click", () => {
    chat.innerHTML = "";
    statusText.textContent = "Chat cleared.";
    messageInput.focus();
});

function appendMessage(role, text) {
    const messageParagraph = document.createElement("p");
    messageParagraph.innerHTML = `<b>${role}:</b> ${text}`;
    chat.appendChild(messageParagraph);
    chat.scrollTop = chat.scrollHeight;
}

function sendMessage() {
    const message = messageInput.value.trim();
    if (message === "") {
        return;
    }

    appendMessage("You", message);
    messageInput.value = "";
    statusText.textContent = "Sending...";
    sendButton.disabled = true;
    messageInput.disabled = true;

    fetch('/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            appendMessage("Error", data.error);
        } else {
            appendMessage("Bot", data.response);
        }
    })
    .catch(() => {
        appendMessage("Error", "Unable to connect. Try again.");
    })
    .finally(() => {
        statusText.textContent = "";
        sendButton.disabled = false;
        messageInput.disabled = false;
        messageInput.focus();
    });
}
