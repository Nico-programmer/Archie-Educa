document.addEventListener("DOMContentLoaded", () => {
        const form = document.getElementById("commentForm");
        if (!form) return;

        form.addEventListener("submit", async (e) => {
            e.preventDefault();

            const text = document.getElementById("commentText").value.trim();
            if (!text) return;

            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;

            const response = await fetch("{% url 'add_comment' post.id %}", {
                method: "POST",
                headers: {
                    "X-CSRFToken": csrfToken,
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({ text: text }),
            });

            if (response.ok) {
                const data = await response.json();
                addCommentToList(data);
                form.reset();
            } else {
                alert("Error al publicar el comentario");
            }
        });

        function addCommentToList(data) {
            const commentList = document.getElementById("commentList");
            const div = document.createElement("div");
            div.classList.add("border-bottom", "pb-3", "mb-3");
            div.innerHTML = `
                <div class="d-flex align-items-start">
                    <i class="fa-solid fa-circle-user text-primary fs-4 me-2"></i>
                    <div>
                        <strong>${data.user}</strong>
                        <small class="text-muted d-block">${data.date}</small>
                        <p class="mt-2 mb-0">${data.text}</p>
                    </div>
                </div>
            `;
            commentList.prepend(div);
        }
    });