const API_BASE_URL = "http://localhost:8000";

async function apiRequest(endpoint, options = {}) {

    const response = await fetch(
        `${API_BASE_URL}${endpoint}`,
        {
            headers: {
                "Content-Type": "application/json",
                ...(options.headers || {})
            },
            ...options
        }
    );

    let data;

    try {
        data = await response.json();
    } catch {
        data = null;
    }

    if (!response.ok) {
        const message =
            data?.detail ||
            `Request failed with status ${response.status}`;

        throw new Error(message);
    }

    return data;
}


// ==============================
// Farmer API
// ==============================

async function createFarmer(farmerData) {
    return apiRequest("/farmers/", {
        method: "POST",
        body: JSON.stringify(farmerData)
    });
}


async function getFarmer(farmerId) {
    return apiRequest(`/farmers/${farmerId}`);
}


// ==============================
// Farm API
// ==============================

async function createFarm(farmData) {
    return apiRequest("/farms/", {
        method: "POST",
        body: JSON.stringify(farmData)
    });
}


async function getFarm(farmId) {
    return apiRequest(`/farms/${farmId}`);
}


async function getFarmerFarms(farmerId) {
    return apiRequest(`/farms/farmer/${farmerId}`);
}


// ==============================
// Crop Advisor API
// ==============================

async function getCropRecommendations(requestData) {
    return apiRequest("/crop-advisor/recommend", {
        method: "POST",
        body: JSON.stringify(requestData)
    });
}