console.log("✅ leave_history.js loaded");

const tableBody = document.querySelector("#leaveTable tbody");

async function loadLeaveHistory() {

    try {

        const response = await fetch("http://localhost:5001/leave");

        console.log("API Status:", response.status);

        const leaves = await response.json();

        console.log("Leave Data:", leaves);

        tableBody.innerHTML = "";


        leaves.forEach((leave) => {

            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${leave.leave_id}</td>

                <td>
                    ${leave.first_name} ${leave.last_name}
                </td>

                <td>
                    ${leave.leave_type}
                </td>

                <td>
                    ${leave.start_date}
                </td>

                <td>
                    ${leave.end_date}
                </td>

                <td>
                    ${leave.status}
                </td>
            `;


            tableBody.appendChild(row);

        });


    } catch (error) {

        console.error("❌ Error loading leave history:", error);

    }

}


loadLeaveHistory();