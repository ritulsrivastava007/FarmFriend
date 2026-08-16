const cropImage = document.getElementById("cropImage");
const analyzeButton = document.getElementById("analyzeButton");

let selectedImage = null;


cropImage.addEventListener("change", (event) => {
    const file = event.target.files[0];

    if (!file) {
        selectedImage = null;
        return;
    }

    selectedImage = file;

    console.log("Crop image selected:", file.name);

    showImagePreview(file);
});


function showImagePreview(file) {

    let preview = document.getElementById("imagePreview");

    if (!preview) {
        preview = document.createElement("img");

        preview.id = "imagePreview";

        preview.style.width = "100%";
        preview.style.maxHeight = "300px";
        preview.style.objectFit = "contain";
        preview.style.marginTop = "20px";
        preview.style.borderRadius = "12px";

        cropImage.parentElement.appendChild(preview);
    }

    preview.src = URL.createObjectURL(file);
}


analyzeButton.addEventListener("click", async () => {

    if (!selectedImage) {
        alert("Please select a crop image first.");
        return;
    }

    const formData = new FormData();

    formData.append("image", selectedImage);

    analyzeButton.disabled = true;
    analyzeButton.textContent = "Analyzing...";

    try {

        const response = await fetch(
            "http://localhost:8000/disease/analyze",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Failed to analyze image."
            );
        }

        console.log("Analysis result:", data);

        alert(
            `Disease: ${data.disease}\n` +
            `Confidence: ${data.confidence}\n` +
            `Severity: ${data.severity}`
        );

    } catch (error) {

        console.error("Analysis error:", error);

        alert(
            `Analysis failed: ${error.message}`
        );

    } finally {

        analyzeButton.disabled = false;
        analyzeButton.textContent = "Analyze Crop";
    }
});