async function loadSamples() {
    const res = await fetch("/api/samples");
    const data = await res.json();

    const select = document.getElementById("sampleSelect");
    select.innerHTML = "";

    data.forEach(sample => {
        let option = document.createElement("option");
        option.value = sample;
        option.text = sample;
        select.appendChild(option);
    });

    loadResults();
}

async function loadResults() {
    const sample = document.getElementById("sampleSelect").value;

    const res = await fetch(`/api/results/${sample}`);
    const data = await res.json();

    const tbody = document.querySelector("#resultTable tbody");
    tbody.innerHTML = "";

    data.forEach(row => {
        let tr = document.createElement("tr");

        tr.innerHTML = `
            <td>${row.tool}</td>
            <td>${row.metric_name}</td>
            <td>${row.metric_value}</td>
            <td>${row.created_at}</td>
        `;

        tbody.appendChild(tr);
    });
}

window.onload = loadSamples;