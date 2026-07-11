async function loadDashboard() {

    // Total Employees
    const employeeResponse = await fetch("http://localhost:5001/employees");
    const employees = await employeeResponse.json();

    document.getElementById("employeeCount").innerText = employees.length;

    // Leave Requests
    const leaveResponse = await fetch("http://localhost:5001/leaves");
    const leaves = await leaveResponse.json();

    document.getElementById("leaveCount").innerText = leaves.length;
}

loadDashboard();