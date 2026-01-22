document.addEventListener("DOMContentLoaded", () => {
    const imageInput = document.getElementById("imageInput");
    const fileInput = document.getElementById("fileInput");
    const previewContainer = document.getElementById("previewContainer");

    // Crear vista previa genérica
    function createPreviewElement(content, isImage = false) {
        const wrapper = document.createElement("div");
        wrapper.className = "position-relative border rounded p-2 bg-light d-flex flex-column align-items-center";
        wrapper.style.width = "150px";

        const removeBtn = document.createElement("button");
            removeBtn.type = "button";
            removeBtn.className = "btn btn-sm btn-danger position-absolute top-0 end-0 translate-middle rounded-circle";
            removeBtn.innerHTML = "<i class='fa-solid fa-xmark'></i>";

            removeBtn.addEventListener("click", () => {
                wrapper.remove();
                if (isImage) imageInput.value = "";
                else fileInput.value = "";
            });

            wrapper.appendChild(content);
            wrapper.appendChild(removeBtn);

            previewContainer.appendChild(wrapper);
        }

        // Vista previa de imagen
        imageInput.addEventListener("change", () => {
            previewContainer.innerHTML = ""; // Limpia anteriores si se vuelve a elegir
            const file = imageInput.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = (e) => {
                    const img = document.createElement("img");
                    img.src = e.target.result;
                    img.className = "img-fluid rounded";
                    img.style.maxHeight = "120px";
                    img.style.objectFit = "cover";
                    createPreviewElement(img, true);
                };
                reader.readAsDataURL(file);
            }
        });

        // Vista previa de archivo
        fileInput.addEventListener("change", () => {
            const file = fileInput.files[0];
            if (file) {
                const fileDiv = document.createElement("div");
                fileDiv.className = "text-center text-break";
                fileDiv.innerHTML = `
                    <i class="fa-solid fa-file fs-1 text-secondary mb-2"></i>
                    <p class="small fw-semibold mb-0">${file.name}</p>
            `;
            createPreviewElement(fileDiv, false);
        }
    });
});