
async function calculate(operation) {

    let num1 = document.getElementById("num1").value;
    let num2 = document.getElementById("num2").value;

    if (num1 === "" || num2 === "") {
        alert("Please enter both numbers");
        return;
    }

    let response = await fetch("/" + operation, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            num1: Number(num1),
            num2: Number(num2)
        })
    });

    let data = await response.json();

    if (data.error) {
        document.getElementById("result").innerHTML =
            "Result: " + data.error;
    } else {
        document.getElementById("result").innerHTML =
            "Result: " + data.result;
    }
}
