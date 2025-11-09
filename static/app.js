async function sendMsg() {
    const m = document.getElementById("msg").value;
    if (!m) return;
    document.getElementById("msg").value = "";

    const chat = document.getElementById("chat");
    chat.innerHTML += "<p><b>You:</b> " + m + "</p>";

    const res = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({ message: m })
    });

    const data = await res.json();
    chat.innerHTML += "<p><b>Orion:</b> " + data.reply + "</p>";
}

