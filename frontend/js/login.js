const loginForm = document.getElementById("loginForm");

loginForm.addEventListener("submit", async function(event){

    event.preventDefault();

    const email =
        document.getElementById("email").value;

    const password =
        document.getElementById("password").value;

    try{

        const response = await fetch(
            "http://localhost:5001/login",
            {
                method:"POST",

                headers:{
                    "Content-Type":"application/json"
                },

                body:JSON.stringify({
                    email:email,
                    password:password
                })
            }
        );

        const result = await response.json();

        if(response.ok){

            alert(result.message);

            window.location.href="dashboard.html";

        }

        else{

            document.getElementById("message").innerText =
                result.message;

        }

    }

    catch(error){

        document.getElementById("message").innerText =
            "Cannot connect to Flask server.";

    }

});