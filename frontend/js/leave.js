const employeeSelect = document.getElementById("employee_id");


// Load employees when page opens
async function loadEmployees(){

    const response = await fetch(
        "http://localhost:5001/employees"
    );

    const employees = await response.json();


    employees.forEach(emp => {

        const option = document.createElement("option");

        option.value = emp.employee_id;

        option.textContent =
            emp.first_name + " " +
            emp.last_name +
            " (ID: " +
            emp.employee_id +
            ")";

        employeeSelect.appendChild(option);

    });

}


loadEmployees();



const leaveForm = document.getElementById("leaveForm");


leaveForm.addEventListener("submit", async function(event){

    event.preventDefault();


    const leave = {

        employee_id:
            Number(employeeSelect.value),

        leave_type:
            document.getElementById("leave_type").value,

        start_date:
            document.getElementById("start_date").value,

        end_date:
            document.getElementById("end_date").value,

        reason:
            document.getElementById("reason").value

    };


    const response = await fetch(
        "http://localhost:5001/leave",
        {

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify(leave)

        }
    );


    const result = await response.json();


    alert(result.message);


    if(response.ok){
        leaveForm.reset();
    }

});