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

    const imageURL = URL.createObjectURL(file);

    preview.src = imageURL;
}

analyzeButton.addEventListener("click", () => {

    if (!selectedImage) {
        alert("Please select a crop image first.");
        return;
    }

    console.log("Ready to analyze:", selectedImage.name);

    alert("Image selected successfully. AI analysis will be connected next.");
});