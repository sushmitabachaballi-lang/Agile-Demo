
function simulateDFA() {

    let input = document.getElementById("inputString").value;
    let state = "q0";

    let steps = document.getElementById("steps");
    let result = document.getElementById("result");

    steps.innerHTML = "";
    result.innerHTML = "";

    document.getElementById("finalState").innerText =
        "Final State: Processing...";

    if (!/^[01]*$/.test(input)) {
        result.innerText = "Invalid Input! Enter only 0 and 1.";
        return;
    }

    for (let symbol of input) {

        let currentState = state;

        if (state === "q0") {
            state = symbol === "0" ? "q1" : "q0";
        }
        else if (state === "q1") {
            state = symbol === "0" ? "q2" : "q0";
        }
        else if (state === "q2") {
            state = symbol === "0" ? "q2" : "q3";
        }
        else if (state === "q3") {
            state = "q3";
        }

        let row = steps.insertRow();

        row.insertCell(0).innerText = symbol;
        row.insertCell(1).innerText = currentState;
        row.insertCell(2).innerText = state;
    }

    document.getElementById("finalState").innerText =
        "Final State Reached: " + state;

    if (state === "q3") {
        result.innerText = "String Rejected!";
        result.style.color = "red";
    } else {
        result.innerText = "String Accepted!";
        result.style.color = "green";
    }
}
