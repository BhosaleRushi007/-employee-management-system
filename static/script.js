new Chart(document.getElementById("barChart"), {
    type: "bar",
    data: {
        labels: ["Active", "On Leave", "Remote"],
        datasets: [{
            data: [35, 30, 20],
            backgroundColor: ["#3b5bfd", "#ff9f43", "#28c76f"]
        }]
    }
});

new Chart(document.getElementById("pieChart"), {
    type: "doughnut",
    data: {
        labels: ["Present", "Absent", "Late"],
        datasets: [{
            data: [78, 15, 7],
            backgroundColor: ["#28c76f", "#ea5455", "#3b5bfd"]
        }]
    }
});