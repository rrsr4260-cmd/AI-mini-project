async function sendMessage(message = null) {
  const userInput = document.getElementById("user-input");
  const chatBox = document.getElementById("chat-box");
  const college = document.getElementById("college").value;
  const msg = message || userInput.value.trim();
  if (!msg) return;

  chatBox.innerHTML += `<div class="user-message">${msg}</div>`;
  userInput.value = "";

  const typing = document.createElement("div");
  typing.className = "bot-message";
  typing.textContent = "Typing...";
  chatBox.appendChild(typing);
  chatBox.scrollTop = chatBox.scrollHeight;

  const res = await fetch("/get", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ msg, college })
  });

  const data = await res.json();
  typing.remove();
  chatBox.innerHTML += `<div class="bot-message">${data.response}</div>`;
  chatBox.scrollTop = chatBox.scrollHeight;
}

function sendQuick(text) {
  sendMessage(text);
}

function checkEnter(e) {
  if (e.key === "Enter") sendMessage();
}
