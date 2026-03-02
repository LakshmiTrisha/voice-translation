function translateText() {

    const text = document.getElementById("text").value;
    const lang = document.getElementById("language").value;

    fetch("/translate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            text: text,
            lang: lang
        })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("output").innerText = data.translated;
        document.getElementById("audio").src = data.audio;
    })
    .catch(error => {
        console.error("Error:", error);
    });
}