async function loadEmployees() {

    const response = await fetch("http://localhost:5001/employees");

    const employees = await response.json();

    const tbody = document.querySelector("#employeeTable tbody");

    tbody.innerHTML = "";

    employees.forEach(employee => {

        tbody.innerHTML += `

            <tr>

                <td>${employee.employee_id}</td>

                <td>${employee.first_name} ${employee.last_name}</td>

                <td>${employee.department_name}</td>

                <td>${employee.phone}</td>

                <td>${employee.joining_date}</td>

            </tr>

        `;

    });

}

loadEmployees();