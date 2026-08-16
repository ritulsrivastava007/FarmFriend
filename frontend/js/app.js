document.addEventListener("DOMContentLoaded", () => {
    console.log("FarmFriend is running!");

    const currentPage = window.location.pathname;

    if (currentPage.endsWith("index.html") || currentPage.endsWith("/")) {
        loadHome();
    }
});

function loadHome() {
    window.location.href = "home.html";
}