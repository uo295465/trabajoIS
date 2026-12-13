
const API = "/api";

let selectedIncident = null;

const list = document.getElementById("incident-list");
const message = document.getElementById("message");

function showMessage(text) {
    message.textContent = text;
}

async function apiRequest(url, options = {}) {
    const response = await fetch(API + url, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...options.headers
        }
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Error en la petición");
    }

    return data;
}

// Cargar todas las incidencias
async function loadIncidents() {
    try {
        const incidents = await apiRequest("/incidents");

        list.replaceChildren();

        incidents.forEach(incident => {
            const article = document.createElement("article");
            article.className = "incident";

            const title = document.createElement("h3");
            title.textContent = `#${incident.id} - ${incident.title}`;

            const description = document.createElement("p");
            description.textContent = incident.description || "";

            const info = document.createElement("small");
            info.textContent =
                `Prioridad: ${incident.priority} | Estado: ${incident.status}`;

            const button = document.createElement("button");
            button.textContent = "Ver detalle";
            button.addEventListener("click", () => {
                loadIncident(incident.id);
            });

            article.append(title, description, info, document.createElement("br"), button);
            list.appendChild(article);
        });

        showMessage("Listado actualizado");
    } catch (error) {
        showMessage(error.message);
    }
}

// Consultar una incidencia y sus comentarios
async function loadIncident(id) {
    try {
        selectedIncident = id;

        const incident = await apiRequest(`/incidents/${id}`);
        const comments = await apiRequest(`/incidents/${id}/comments`);

        const detail = document.getElementById("incident-detail");
        detail.replaceChildren();

        const title = document.createElement("h3");
        title.textContent = incident.title;

        const description = document.createElement("p");
        description.textContent = incident.description || "";

        const info = document.createElement("p");
        info.textContent =
            `Prioridad: ${incident.priority} | Estado: ${incident.status}`;

        detail.append(title, description, info);

        document.getElementById("new-status").value = incident.status;

        const commentList = document.getElementById("comment-list");
        commentList.replaceChildren();

        comments.forEach(comment => {
            const div = document.createElement("div");
            div.className = "comment";

            const author = document.createElement("strong");
            author.textContent = comment.user_name;

            const text = document.createElement("p");
            text.textContent = comment.comment;

            div.append(author, text);
            commentList.appendChild(div);
        });

        document.getElementById("detail-panel").hidden = false;
        showMessage(`Mostrando incidencia ${id}`);
    } catch (error) {
        showMessage(error.message);
    }
}

// Crear incidencia
document.getElementById("incident-form").addEventListener("submit", async event => {
    event.preventDefault();

    try {
        await apiRequest("/incidents", {
            method: "POST",
            body: JSON.stringify({
                title: document.getElementById("title").value,
                description: document.getElementById("description").value,
                priority: document.getElementById("priority").value
            })
        });

        event.target.reset();
        showMessage("Incidencia creada correctamente");
        await loadIncidents();
    } catch (error) {
        showMessage(error.message);
    }
});

// Modificar estado
document.getElementById("update-button").addEventListener("click", async () => {
    if (selectedIncident === null) return;

    try {
        await apiRequest(`/incidents/${selectedIncident}`, {
            method: "PUT",
            body: JSON.stringify({
                status: document.getElementById("new-status").value
            })
        });

        showMessage("Estado actualizado");
        await loadIncident(selectedIncident);
        await loadIncidents();
    } catch (error) {
        showMessage(error.message);
    }
});

// Añadir comentario
document.getElementById("comment-form").addEventListener("submit", async event => {
    event.preventDefault();

    if (selectedIncident === null) return;

    try {
        await apiRequest(`/incidents/${selectedIncident}/comments`, {
            method: "POST",
            body: JSON.stringify({
                user_id: Number(document.getElementById("comment-user").value),
                comment: document.getElementById("comment-text").value
            })
        });

        document.getElementById("comment-text").value = "";
        showMessage("Comentario añadido correctamente");
        await loadIncident(selectedIncident);
    } catch (error) {
        showMessage(error.message);
    }
});

// Actualizar listado
document.getElementById("refresh-button")
    .addEventListener("click", loadIncidents);

// Carga inicial
loadIncidents();
