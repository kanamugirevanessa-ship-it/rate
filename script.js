document.getElementById("forecastForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    const data = {
        industry: document.getElementById("industry").value,
        experience_years: Number(document.getElementById("experience_years").value),
        education_level: document.getElementById("education_level").value,
        remote_work: Number(document.getElementById("remote_work").value),
        company_size: document.getElementById("company_size").value,
        skill_score: Number(document.getElementById("skill_score").value)
    };

    const response = await fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    document.getElementById("result").innerHTML =
        `Predicted Job Demand Score: <strong>${result.job_demand_score}</strong>`;
});
