document.getElementById("form").addEventListener("submit", async function(e) {
    e.preventDefault();

    const data = {
        network_packet_size: Number(document.getElementById("network_packet_size").value),
        protocol_type: document.getElementById("protocol_type").value,
        login_attempts: Number(document.getElementById("login_attempts").value),
        session_duration: Number(document.getElementById("session_duration").value),
        encryption_used: document.getElementById("encryption_used").value,
        ip_reputation_score: Number(document.getElementById("ip_reputation_score").value),
        failed_logins: Number(document.getElementById("failed_logins").value),
        browser_type: document.getElementById("browser_type").value,
        unusual_time_access: Number(document.getElementById("unusual_time_access").value)
    };

    const res = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    });

    const result = await res.json();

    let output = document.getElementById("result");

    if(result.prediction === "Attack"){
        output.innerHTML = "⚠️ ATTACK DETECTED!";
        output.className = "attack";
    } else {
        output.innerHTML = "✅ SAFE TRAFFIC";
        output.className = "safe";
    }
});