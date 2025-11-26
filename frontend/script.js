// ==============================
// Global task list
// ==============================
let taskList = [];
let taskCounter = 1;


// ==============================
// STRATEGY WEIGHTS
// ==============================
const STRATEGIES = {
    smart: {
        urgency: 0.35,
        importance: 0.35,
        effort: 0.15,
        dependency: 0.15,
    },
    fast: {
        urgency: 0.10,
        importance: 0.10,
        effort: 0.70,
        dependency: 0.10
    },
    impact: {
        urgency: 0.10,
        importance: 0.70,
        effort: 0.10,
        dependency: 0.10
    },
    deadline: {
        urgency: 0.70,
        importance: 0.10,
        effort: 0.10,
        dependency: 0.10
    }
};


// ==============================
// ADD TASK FROM FORM
// ==============================
document.getElementById("taskForm").addEventListener("submit", function (e) {
    e.preventDefault();

    const title = document.getElementById("title").value.trim();
    const due_date = document.getElementById("due_date").value;
    const hours = parseFloat(document.getElementById("estimated_hours").value);
    const importance = parseInt(document.getElementById("importance").value);
    const deps = document.getElementById("dependencies").value
        .split(',')
        .map(d => d.trim())
        .filter(d => d.length > 0);

    if (!title || isNaN(hours) || isNaN(importance)) {
        alert("Please fill all required fields.");
        return;
    }

    const newTask = {
        id: "form-" + taskCounter++,
        title,
        due_date: due_date || null,
        estimated_hours: hours,
        importance,
        dependencies: deps
    };

    taskList.push(newTask);

    alert("Task added!");
    this.reset();
});


// ==============================
// BULK JSON INPUT
// ==============================
function loadBulkJSON() {
    const text = document.getElementById("jsonInput").value.trim();
    if (!text) return;

    try {
        const arr = JSON.parse(text);

        if (!Array.isArray(arr)) {
            alert("JSON must be an array of tasks.");
            return;
        }

        arr.forEach(t => {
            if (!t.id || !t.title) {
                throw new Error("Each task must have 'id' and 'title'");
            }
            taskList.push(t);
        });

        alert("JSON tasks added! Click on analyze to view results");

    } catch (err) {
        alert("Invalid JSON: " + err.message);
    }
}

document.getElementById("jsonInput").addEventListener("blur", loadBulkJSON);


// ==============================
// BUILD REQUEST BODY
// ==============================
function buildRequestBody() {
    if (taskList.length === 0) {
        alert("No tasks added!");
        return null;
    }

    const strategy = document.getElementById("strategy").value;

    return {
        tasks: taskList,
        weights: STRATEGIES[strategy]
    };
}


// ==============================
// CALL API — Analyze Tasks
// ==============================
document.getElementById("analyzeBtn").addEventListener("click", async () => {
    const body = buildRequestBody();
    if (!body) return;

    const resultsDiv = document.getElementById("results");
    resultsDiv.innerHTML = "<p>Loading...</p>";

    try {
        const response = await fetch("http://127.0.0.1:8000/api/tasks/analyze/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body)
        });

        const data = await response.json();

        if (!data.ok) {
            resultsDiv.innerHTML = "<p>Error processing tasks.</p>";
            return;
        }

        renderResults(data.tasks);

    } catch (err) {
        document.getElementById("results").innerHTML = "<p>Error: " + err.message + "</p>";
    }
});


// ==============================
// RENDER RESULTS
// ==============================
function renderResults(list) {
    const container = document.getElementById("results");
    container.innerHTML = "";

    list.forEach(task => {
        const div = document.createElement("div");

        // score-based color
        let scoreClass = "score-low";
        if (task.computed_score >= 75) scoreClass = "score-high";
        else if (task.computed_score >= 60) scoreClass = "score-medium";

        div.className = `task-card ${scoreClass}`;

        div.innerHTML = `
            <div class="task-title">${task.title}</div>
            <div class="task-meta">
                <strong>Score:</strong> ${task.computed_score}<br>
                <strong>Due:</strong> ${task.due_date || "None"}<br>
                <strong>Effort:</strong> ${task.estimated_hours} hrs<br>
                <strong>Importance:</strong> ${task.importance}/10<br>
                <strong>Dependencies:</strong> ${task.dependencies.join(", ") || "None"}
            </div>
            <div class="explanation">
                👉 ${task.explanation}
            </div>
        `;

        container.appendChild(div);
    });
}

