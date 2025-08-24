document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("patient-form");
    if (!form) return;

    form.addEventListener("submit", function (e) {
        e.preventDefault();  

        const formData = new FormData(form);
        const patientName = form.querySelector('input[name="patient_name"]').value;

        fetch("/patient/submit", {
            method: "POST",
            body: formData,
        })
        .then((res) => res.json())
        .then((data) => {
            if (data.status === "ok") {
                document.getElementById("thank-you-msg").innerText = `Thank you ${patientName}`;
                document.getElementById("thank-you-modal").style.display = "block";
                form.reset();
            } else {
                alert("Something went wrong.");
            }
        })
        .catch(() => alert("Failed to submit form."));
    });
});
