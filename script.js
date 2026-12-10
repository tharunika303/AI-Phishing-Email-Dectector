async function checkEmail() {

    let email = document.getElementById("emailInput").value.trim();

    let result = document.getElementById("result");

    if (email === "") {
        result.innerText = "Please enter an email!";
        result.style.color = "orange";
        return;
    }

    result.innerText = "AI is analysing your email...";
    result.style.color = "blue";

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed");
        }

        result.innerText =
            "Result: " + data.result +
            "\nRisk Score: " + data.risk_score + "/100" +
            "\n" + data.explanation;

        result.style.color =
            data.result === "Phishing Suspected"
            ? "red" : "green";

    } catch (error) {

        result.innerText = "Error: " + error.message;
        result.style.color = "red";

    }
}