document.addEventListener("DOMContentLoaded", function () {

    console.log("BATTERYIQ Dashboard initialized.");

    // =====================================
    // PAGE NAVIGATION
    // =====================================

    const navigationLinks = document.querySelectorAll(".nav-link");
    const pageSections = document.querySelectorAll(".page-section");
    const pageTitle = document.getElementById("page-title");

    const pageTitles = {
        dashboard: "Dashboard Overview",
        "battery-health": "Battery Health Analysis",
        "ev-range": "EV Range Intelligence",
        about: "About BATTERYIQ"
    };

    function showPage(pageName) {

        pageSections.forEach(function (section) {
            section.hidden =
                section.dataset.pageSection !== pageName;
        });

        navigationLinks.forEach(function (link) {
            const isActive = link.dataset.page === pageName;

            link.classList.toggle("active", isActive);

            if (isActive) {
                link.setAttribute("aria-current", "page");
            } else {
                link.removeAttribute("aria-current");
            }
        });

        pageTitle.textContent =
            pageTitles[pageName] || pageTitles.dashboard;

        console.log("Current page:", pageName);
    }

    navigationLinks.forEach(function (link) {

        link.addEventListener("click", function (event) {

            event.preventDefault();

            const pageName = link.dataset.page;

            if (pageTitles[pageName]) {
                showPage(pageName);
                history.replaceState(null, "", link.getAttribute("href"));
            }
        });
    });

    document.querySelectorAll("[data-navigate]").forEach(function (button) {

        button.addEventListener("click", function () {

            const pageName = button.dataset.navigate;

            const targetLink = document.querySelector(
                '.nav-link[data-page="' + pageName + '"]'
            );

            if (targetLink) {
                targetLink.click();
            }
        });
    });

    const initialPage = window.location.hash.replace("#", "");

    if (pageTitles[initialPage]) {
        showPage(initialPage);
    } else {
        showPage("dashboard");
    }


    // =====================================
    // MOBILE NAVIGATION
    // =====================================

    const mobileMenuButton =
        document.getElementById("mobile-menu-button");

    const sidebar = document.querySelector(".sidebar");

    if (mobileMenuButton && sidebar) {

        mobileMenuButton.addEventListener("click", function () {

            const isOpen = sidebar.classList.toggle("menu-open");

            mobileMenuButton.setAttribute(
                "aria-expanded",
                String(isOpen)
            );

            mobileMenuButton.setAttribute(
                "aria-label",
                isOpen ? "Close navigation menu" : "Open navigation menu"
            );
        });

        navigationLinks.forEach(function (link) {

            link.addEventListener("click", function () {

                sidebar.classList.remove("menu-open");

                mobileMenuButton.setAttribute("aria-expanded", "false");

                mobileMenuButton.setAttribute(
                    "aria-label",
                    "Open navigation menu"
                );
            });
        });

        document.addEventListener("keydown", function (event) {

            if (event.key === "Escape") {

                sidebar.classList.remove("menu-open");

                mobileMenuButton.setAttribute("aria-expanded", "false");

                mobileMenuButton.setAttribute(
                    "aria-label",
                    "Open navigation menu"
                );
            }
        });
    }


    // =====================================
    // FORM DATA HELPER
    // =====================================

    function getFormDataAsObject(form, numericFields) {

        const formData = new FormData(form);
        const data = {};

        formData.forEach(function (value, key) {

            data[key] = numericFields.includes(key)
                ? Number(value)
                : value;
        });

        return data;
    }


    // =====================================
    // RESULT DISPLAY HELPER
    // =====================================
    function displayResult(container, heading, value, label, gaugeValue, gaugeMax = 100) {

        // Destroy an existing gauge before replacing it
        const oldCanvas = container.querySelector(".prediction-gauge");

        if (oldCanvas && typeof Chart !== "undefined") {
            const oldChart = Chart.getChart(oldCanvas);

            if (oldChart) {
                oldChart.destroy();
            }
        }

        container.replaceChildren();

        const resultCard = document.createElement("div");
        resultCard.className = "prediction-result";

        const title = document.createElement("h3");
        title.textContent = heading;

        const resultValue = document.createElement("p");
        resultValue.className = "result-value";
        resultValue.textContent = value;

        const resultLabel = document.createElement("p");
        resultLabel.className = "result-label";
        resultLabel.textContent = label;

        resultCard.append(title);

        if (
            gaugeValue !== undefined &&
            Number.isFinite(Number(gaugeValue)) &&
            Number.isFinite(Number(gaugeMax)) &&
            Number(gaugeMax) > 0 &&
            typeof Chart !== "undefined"
        ) {
            const gaugeWrapper = document.createElement("div");
            gaugeWrapper.className = "gauge-wrapper";

            const canvas = document.createElement("canvas");
            canvas.className = "prediction-gauge";

            gaugeWrapper.appendChild(canvas);
            resultCard.appendChild(gaugeWrapper);

            const percentage = Math.max(
                0,
                Math.min(100, (Number(gaugeValue) / Number(gaugeMax)) * 100)
            );

            new Chart(canvas, {
                type: "doughnut",

                data: {
                    datasets: [{
                        data: [percentage, 100 - percentage],
                        backgroundColor: ["#168C88", "#E5E9EC"],
                        borderWidth: 0
                    }]
                },

                options: {
                    responsive: true,
                    maintainAspectRatio: true,
                    aspectRatio: 2,
                    rotation: -90,
                    circumference: 180,
                    cutout: "78%",

                    plugins: {
                        legend: { display: false },
                        tooltip: { enabled: false }
                    }
                }
            });
        }

        resultCard.append(resultValue, resultLabel);
        container.appendChild(resultCard);
    }
    function displayError(container, message) {

        container.replaceChildren();

        const error = document.createElement("p");
        error.className = "result-error";
        error.textContent = message;

        container.appendChild(error);
    }


    // =====================================
    // BATTERY SOH PREDICTION
    // =====================================

    const sohForm = document.getElementById("soh-form");
    const sohResult = document.getElementById("soh-result");
    const sohButton = document.getElementById("soh-submit-button");

    if (sohForm) {

        sohForm.addEventListener("submit", async function (event) {

            event.preventDefault();

            sohButton.disabled = true;
            sohButton.textContent = "Analyzing Battery...";

            sohResult.replaceChildren();

            const numericFields = [
                "cycle_number",

                "voltage_mean",
                "duration_seconds",
                "current_mean",
                "temperature_mean",
                "temperature_max",
                "measurement_count",
                "current_max",
                "voltage_max",
                "current_min",
                "voltage_min",
                "temperature_difference",
                "voltage_difference"
            ];

            const data = getFormDataAsObject(
                sohForm,
                numericFields
            );

            try {

                const response = await fetch("/api/predict/soh", {

                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify(data)
                });

                const result = await response.json();

                if (!response.ok || !result.success) {
                    throw new Error(
                        result.error || "Battery prediction failed."
                    );
                }

                displayResult(

                    sohResult,
                    "Battery Health Prediction",
                    result.predicted_soh + "%",
                    "Health Status: " + result.health_status,
                    result.predicted_soh

                );

                console.log("SOH prediction:", result);

            } catch (error) {

                displayError(sohResult, error.message);

                console.error("SOH prediction error:", error);

            } finally {

                sohButton.disabled = false;
                sohButton.textContent = "Predict Battery Health";
            }
        });
    }


    // =====================================
    // EV RANGE PREDICTION
    // =====================================

    const evForm = document.getElementById("ev-form");
    const evResult = document.getElementById("ev-result");
    const evButton = document.getElementById("ev-submit-button");

    if (evForm) {

        evForm.addEventListener("submit", async function (event) {

            event.preventDefault();

            evButton.disabled = true;
            evButton.textContent = "Calculating Range...";

            evResult.replaceChildren();

            const numericFields = [
                "battery_capacity_kWh",
                "motor_power_kW",
                "vehicle_weight_kg",
                "drag_coefficient_Cd",
                "frontal_area_m2",
                "rolling_resistance_Cr",
                "motor_efficiency_pct",
                "avg_driving_speed_kmh",
                "ambient_temperature_C",
                "ac_usage",
                "terrain_type",
                "traffic_condition",
                "driving_style",
                "passengers",
                "battery_age_years",
                "tyre_pressure_deviation_psi"
            ];

            const data = getFormDataAsObject(
                evForm,
                numericFields
            );

            try {

                const response = await fetch("/api/predict/range", {

                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify(data)
                });

                const result = await response.json();

                if (!response.ok || !result.success) {
                    throw new Error(
                        result.error || "EV range prediction failed."
                    );
                }

                displayResult(
                    evResult,
                    "EV Driving Range Prediction",
                    result.predicted_range_km + " km",
                    "Range Category: " + result.range_category,
                    result.predicted_range_km,
                    500
                );
                console.log("EV range prediction:", result);

            } catch (error) {

                displayError(evResult, error.message);

                console.error("EV range prediction error:", error);

            } finally {

                evButton.disabled = false;
                evButton.textContent = "Predict EV Range";
            }
        });
    }
    // =====================================
    // BATTERYIQ MODEL PERFORMANCE CHARTS
    // =====================================
    const chartInstances = {};
    if (typeof Chart !== "undefined") {

        // Premium BATTERYIQ chart defaults
        Chart.defaults.font.family = "Inter, Arial, sans-serif";
        Chart.defaults.color = "#718092";

        // 1. R2 SCORE COMPARISON

        chartInstances.r2 = new Chart(document.getElementById("r2Chart"), {

            type: "bar",

            data: {
                labels: ["NASA SOH", "India EV Range"],

                datasets: [{
                    label: "R² Score",
                    data: [0.8688, 0.8383],
                    backgroundColor: ["#168C88", "#14283F"],
                    borderRadius: 7,
                    barThickness: 55
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: true,
                aspectRatio: 2,

                scales: {
                    y: {
                        beginAtZero: true,
                        max: 1,
                        title: {
                            display: true,
                            text: "R² Score"
                        }
                    }
                },

                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });


        // 2. NASA SOH ERROR CHART

        chartInstances.nasa = new Chart(document.getElementById("nasaErrorChart"), {

            type: "bar",

            data: {
                labels: ["MAE", "RMSE"],

                datasets: [{
                    label: "Error (SOH percentage points)",
                    data: [3.2587, 3.6662],
                    backgroundColor: ["#168C88", "#14283F"],
                    borderRadius: 7
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: true,
                aspectRatio: 2,


                scales: {
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: "SOH Percentage Points"
                        }
                    }
                },

                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });


        // 3. EV RANGE ERROR CHART

        chartInstances.ev = new Chart(document.getElementById("evErrorChart"), {

            type: "bar",

            data: {
                labels: ["MAE", "RMSE"],

                datasets: [{
                    label: "Error (km)",
                    data: [38.8096, 54.9981],
                    backgroundColor: ["#168C88", "#14283F"],
                    borderRadius: 7
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: true,
                aspectRatio: 2,

                scales: {
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: "Error (km)"
                        }
                    }
                },

                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });

        console.log("BATTERYIQ performance charts initialized.");

    } else {

        console.error("Chart.js could not be loaded.");

    }
    console.log("BATTERYIQ Dashboard ready.");

});