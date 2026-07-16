const form = document.getElementById("predictionForm");

const loading = document.getElementById("loading");

const resultCard = document.getElementById("result");

const predictionText = document.getElementById("predictionText");

const confidenceText = document.getElementById("confidenceText");

form.addEventListener("submit", async function (e) {

    e.preventDefault();

    loading.style.display = "block";

    resultCard.style.display = "none";

    const data = {

        studytime: document.getElementById("studytime").value,

        failures: document.getElementById("failures").value,

        absences: document.getElementById("absences").value,

        g1: document.getElementById("g1").value,

        g2: document.getElementById("g2").value

    };

    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify(data)

        });

        const result = await response.json();

        loading.style.display = "none";

        resultCard.style.display = "block";

        if(result.prediction === "PASS"){

            resultCard.className = "result-card pass";

        }

        else{

            resultCard.className = "result-card fail";

        }

        predictionText.innerHTML = result.prediction;

        confidenceText.innerHTML =
            "Confidence : " + result.confidence + "%";

    }

    catch(error){

        loading.style.display = "none";

        alert("Error while making prediction.");

        console.log(error);

    }

});

form.addEventListener("reset",function(){

    resultCard.style.display="none";

    loading.style.display="none";

});