
document.getElementById("expense-form").addEventListener("submit", async function(e) {
    e.preventDefault();
    const description = document.getElementById("description").value;
    const amount = parseFloat(document.getElementById("amount").value);
    const category = document.getElementById("category").value;

    const response = await fetch("http://localhost:8000/add_expense", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ description, amount, category })
    });
    
    const result = await response.json();
    if (response.ok) {
        const item = document.createElement("li");
        item.textContent = `${description} - $${amount} [${category}]`;
        document.getElementById("expense-list").appendChild(item);
    } else {
        alert("Error adding expense.");
    }
});
