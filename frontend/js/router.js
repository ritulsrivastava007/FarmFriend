const routes = {
    home: "home.html",
    disease: "disease.html",
    weather: "weather.html",
    market: "market.html",
    crops: "crops.html",
    profile: "profile.html"
};

function navigateTo(route) {
    if (!routes[route]) {
        console.error(`Route not found: ${route}`);
        return;
    }

    console.log(`Navigating to: ${route}`);

    window.location.href = routes[route];
}