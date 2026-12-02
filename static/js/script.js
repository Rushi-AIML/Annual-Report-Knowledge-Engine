
document.addEventListener("DOMContentLoaded", function () {

    const uploadForm = document.getElementById("uploadForm");
    const fileInput = document.getElementById("pdfFile");
    const uploadStatus = document.getElementById("uploadStatus");

    const askButton = document.getElementById("askButton");
    const questionInput = document.getElementById("question");
    const answerDiv = document.getElementById("answer");


    // PDF Upload
    uploadForm.addEventListener("submit", async function (event) {

        event.preventDefault();

        if (!fileInput.files.length) {
            alert("Please select a PDF file.");
            return;
        }

        const formData = new FormData();
        formData.append("file", fileInput.files[0]);

        uploadStatus.innerText = "Processing PDF... Please wait.";

        try {

            const response = await fetch("/api/upload", {
                method: "POST",
                body: formData
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error || "Upload failed");
            }

            uploadStatus.innerText =
                `Upload successful! Pages: ${result.pages_extracted}, ` +
                `Tables: ${result.tables_extracted}, ` +
                `Evidence records: ${result.evidence_records}`;

        } catch (error) {

            uploadStatus.innerText = "Error: " + error.message;

        }

    });


    // Ask Question
    askButton.addEventListener("click", async function () {

        const question = questionInput.value.trim();

        if (!question) {
            alert("Please enter your question.");
            return;
        }

        answerDiv.innerHTML = "<h3>Answer</h3><p>Generating answer...</p>";

        try {

            const response = await fetch("/api/ask", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    question: question
                })
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error || "Question failed");
            }

            answerDiv.innerHTML = "";

            const heading = document.createElement("h3");
            heading.textContent = "Answer";

            const answer = document.createElement("p");
            answer.textContent = result.answer;

            answerDiv.appendChild(heading);
            answerDiv.appendChild(answer);

            const pages = document.createElement("p");
            pages.textContent =
                "Source Pages: " +
                (result.source_pages || []).join(", ");

            answerDiv.appendChild(pages);

            if (result.evidence && result.evidence.length > 0) {

                const evidenceHeading = document.createElement("h4");
                evidenceHeading.textContent = "Supporting Evidence";

                answerDiv.appendChild(evidenceHeading);

                result.evidence.forEach(function (item) {

                    const evidence = document.createElement("p");

                    evidence.textContent =
                        `Page ${item.page_number}: ${item.excerpt}`;

                    answerDiv.appendChild(evidence);

                });

            }

        } catch (error) {

            answerDiv.innerHTML = "";

            const errorMessage = document.createElement("p");
            errorMessage.textContent = "Error: " + error.message;

            answerDiv.appendChild(errorMessage);

        }

    });

});
