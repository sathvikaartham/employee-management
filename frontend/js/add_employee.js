console.log("✅ add_employee.js loaded");

const form = document.getElementById("employeeForm");

console.log("Form found:", form);

if (!form) {
    console.error("❌ employeeForm not found!");
} else {

    form.addEventListener("submit", async function (event) {

        console.log("✅ Submit button clicked");

        event.preventDefault();

        const employee = {
            user_id: Number(document.getElementById("user_id").value),
            first_name: document.getElementById("first_name").value,
            last_name: document.getElementById("last_name").value,
            phone: document.getElementById("phone").value,
            department_id: Number(document.getElementById("department_id").value),
            joining_date: document.getElementById("joining_date").value
        };

        console.log("Employee Data:", employee);

        try {

            const response = await fetch("http://localhost:5001/employees", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(employee)
            });

            console.log("Response Status:", response.status);

            const result = await response.json();

            console.log("Server Response:", result);

            if (response.ok) {
                alert(result.message);
                form.reset();
            } else {
                alert(result.message || "Failed to add employee.");
            }

        } catch (error) {

            console.error("Fetch Error:", error);
            alert("Cannot connect to Flask server.");
        }

    });

}