
const predictionForm = document.getElementById("predictionForm");
const predictBtn = document.getElementById("predictBtn");

const resultBox = document.getElementById("resultBox");
const predictedPrice = document.getElementById("predictedPrice");
const resultMessage = document.getElementById("resultMessage");


// Handle prediction form submission
predictionForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    // Collect form data
    const carData = {
        present_price: parseFloat(
            document.getElementById("present_price").value
        ),

        year: parseInt(
            document.getElementById("year").value
        ),

        kms_driven: parseFloat(
            document.getElementById("kms_driven").value
        ),

        fuel_type: document.getElementById("fuel_type").value,

        selling_type: document.getElementById("selling_type").value,

        transmission: document.getElementById("transmission").value,
        car_name: document.getElementById("car_name").value,
        owner: parseInt(
            document.getElementById("owner").value
        )
    };


    // Show loading state
    predictBtn.disabled = true;
    predictBtn.textContent = "Calculating Price...";

    predictedPrice.textContent = "Calculating...";
    resultMessage.textContent = "Please wait while we estimate your car value.";


    try {

        // Send data to Flask backend
        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(carData)

        });


        const result = await response.json();


        if (!response.ok || !result.success) {
            throw new Error(
                result.error || "Unable to calculate car price."
            );
        }


        // Display predicted price
        predictedPrice.textContent =
            "₹ " + result.predicted_price.toFixed(2) + " Lakhs";

        resultMessage.textContent =
            "Your estimated resale value is ready!";


        // Highlight result
        resultBox.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });


    } catch (error) {

        predictedPrice.textContent = "Prediction Failed";

        resultMessage.textContent = error.message;

        console.error("Prediction Error:", error);

    } finally {

        // Restore button
        predictBtn.disabled = false;
        predictBtn.textContent = "Predict Car Price";

    }

});
