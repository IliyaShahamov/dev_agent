document.getElementById("generateBtn").addEventListener("click", async () => {
    const prompt = document.getElementById("prompt").value.trim();
    if (!prompt) {
        alert("Please enter a prompt.");
        return;
    }

    try {
        const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
        const response = await fetch("/generate/", {
            method: "POST",
            headers: {
                "Content-Type": "application/x-www-form-urlencoded",
                "X-CSRFToken": csrfToken
            },
            body: `prompt=${encodeURIComponent(prompt)}`
        });

        const data = await response.json();
        document.getElementById("jsonOutput").textContent = JSON.stringify(data, null, 2);
    } catch (err) {
        document.getElementById("jsonOutput").textContent = JSON.stringify({error: err.message}, null, 2);
    }
});
