const chat = document.getElementById("chat");
const input = document.getElementById("message");
const sendBtn = document.getElementById("send");

function addMessage(role, message) {

    const wrapper = document.createElement("div");
    wrapper.className = role;

    const bubble = document.createElement("div");
    bubble.className = "bubble";
    bubble.innerHTML = message.replace(/\n/g, "<br>");

    wrapper.appendChild(bubble);
    chat.appendChild(wrapper);

    chat.scrollTop = chat.scrollHeight;
}

async function sendMessage() {

    const text = input.value.trim();

    if (!text) return;

    addMessage("user", text);

    input.value = "";

    sendBtn.disabled = true;

    const typing = document.createElement("div");
    typing.className = "assistant";
    typing.id = "typing";

    typing.innerHTML = `
        <div class="bubble">
            KAREN is typing...
        </div>
    `;

    chat.appendChild(typing);

    chat.scrollTop = chat.scrollHeight;

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: text
            })

        });

        const data = await response.json();

        document.getElementById("typing").remove();

        addMessage("assistant", data.reply);

    }

    catch (err) {

        if (document.getElementById("typing"))
            document.getElementById("typing").remove();

        addMessage(
            "assistant",
            "Sorry, I'm currently unavailable. Please try again."
        );

    }

    sendBtn.disabled = false;

}

sendBtn.onclick = sendMessage;

input.addEventListener("keydown", (e) => {

    if (e.key === "Enter") {

        e.preventDefault();

        sendMessage();

    }

});