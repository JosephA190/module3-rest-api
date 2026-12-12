const BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8080";

function checkResponse(res, action) {
    if (res.status === 400) {
        throw new Error("The server rejected the input. Title and category cannot be blank.");
    }
    if (!res.ok) {
        throw new Error("Server error while trying to " + action + ". Please try again later.");
    }
    return res.json();
}

function serverUnreachable() {
    throw new Error("Cannot reach the server. Make sure the backend is running.");
}

export function getIdeas() {
    return fetch(BASE_URL + "/api/ideas").catch(serverUnreachable).then(function(res) {
        return checkResponse(res, "load ideas");
    });
}

export function createIdea(title, category) {
    return fetch(BASE_URL + "/api/ideas", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title: title, category: category })
    }).catch(serverUnreachable).then(function(res) {
        return checkResponse(res, "save the idea");
    });
}
