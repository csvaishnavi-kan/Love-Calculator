async function senddata() {

    const Username = document.getElementById("username").value.trim();
    const crushname = document.getElementById("crush_name").value.trim();

    // Validate input
    if (Username === "" || crushname === "") {
        alert("Please fill in both fields.");
        return;
    }

    try {
        const response = await fetch("http://127.0.0.1:8000/calculatelove", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                username: Username,
                crush_name: crushname
            })
        });

        const data = await response.json();

         document.getElementById("result").innerHTML =`${data.username} ❤️ ${data.crush_name}<br>
                        Love Percentage: ${data.love_percentage}%`;

    } catch (error) {
        console.error("Error:", error);
    }
}