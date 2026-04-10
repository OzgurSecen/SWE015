document.addEventListener("DOMContentLoaded", () => {
    const chatMessages = document.getElementById("chat-messages");
    const userInput = document.getElementById("user-input");
    const sendBtn = document.getElementById("send-btn");
    const advancedToggle = document.getElementById("advanced-toggle");

    function appendMessage(text, isUser, meta = "", htmlContent = false) {
        const msgDiv = document.createElement("div");
        msgDiv.className = `message ${isUser ? 'user' : 'bot'}`;
        
        const bubble = document.createElement("div");
        bubble.className = "bubble";
        if (htmlContent) {
            bubble.innerHTML = text;
        } else {
            bubble.innerText = text;
        }
        
        msgDiv.appendChild(bubble);

        if (meta) {
            const metaDiv = document.createElement("div");
            metaDiv.className = "meta-info";
            metaDiv.innerHTML = meta;
            msgDiv.appendChild(metaDiv);
        }

        chatMessages.appendChild(msgDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
        return msgDiv; /* Return element so we can remove/edit it (e.g. typing indicator) */
    }

    async function sendMessage() {
        const text = userInput.value.trim();
        if (!text) return;

        appendMessage(text, true);
        userInput.value = "";
        
        // Show typing indicator
        const typingHtml = `<div class="typing-indicator"><div class="dot"></div><div class="dot"></div><div class="dot"></div></div>`;
        const typingMsg = appendMessage(typingHtml, false, "", true);
        
        // Let UI breathe (small pause for dramatic typing effect)
        await new Promise(r => setTimeout(r, 600));
        
        try {
            const response = await fetch("/api/chat", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ 
                    message: text,
                    use_advanced: advancedToggle.checked
                })
            });

            // Remove typing indicator right before receiving the response
            chatMessages.removeChild(typingMsg);

            const data = await response.json();
            
            if (response.ok) {
                // Construct Top Intents HTML
                let topIntentsHtml = `Model: <b>${data.model_used}</b><br>Intent: <b>${data.intent}</b> (${(data.confidence * 100).toFixed(1)}%)`;
                if(data.top_intents && data.top_intents.length > 0) {
                    topIntentsHtml += `<div style="margin-top:4px; font-size:0.65rem; color:#bbb;">Other candidates:<br>`;
                    data.top_intents.slice(1).forEach(i => {
                         topIntentsHtml += `- ${i.intent} (${(i.score * 100).toFixed(1)}%)<br>`;
                    });
                    topIntentsHtml += `</div>`;
                }
                
                appendMessage(data.response, false, topIntentsHtml, false);
            } else {
                appendMessage("Sorry, an error occurred on the server.", false);
            }
        } catch (error) {
            chatMessages.removeChild(typingMsg);
            appendMessage("Failed to connect to the server.", false);
        }
    }

    sendBtn.addEventListener("click", sendMessage);
    userInput.addEventListener("keypress", (e) => {
        if (e.key === "Enter") sendMessage();
    });
});
