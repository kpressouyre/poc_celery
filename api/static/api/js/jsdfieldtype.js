document.addEventListener("DOMContentLoaded", function () {
    const typeField = document.getElementById("id_type");
    const applicationField = document.getElementById("id_application");
    const modelField = document.getElementById("id_model");

    if (!typeField || !applicationField || !modelField) {
        return;
    }

    // Récupère les lignes Django Admin
    const applicationRow =
        applicationField.closest(".form-row");

    const modelRow =
        modelField.closest(".form-row");

    const modelPathField =
        document.getElementById("id_model_path");

    const modelPathRow =
        modelPathField
            ? modelPathField.closest(".form-row")
            : null;


    function updateVisibility() {
        const isModel = typeField.value === "model";

        if (applicationRow) {
            applicationRow.style.display =
                isModel ? "" : "none";
        }

        if (modelRow) {
            modelRow.style.display =
                isModel ? "" : "none";
        }

        if (modelPathRow) {
            modelPathRow.style.display =
                isModel ? "" : "none";
        }
    }


    function loadModels(application) {

        modelField.innerHTML = "";

        modelField.appendChild(
            new Option("---------", "")
        );

        if (!application) {
            return;
        }

        const url = new URL(
            "../models-by-app/",
            window.location.href
        );

        url.searchParams.set(
            "application",
            application
        );

        fetch(url)
            .then(response => response.json())
            .then(models => {

                models.forEach(model => {

                    modelField.appendChild(
                        new Option(
                            model.label,
                            model.value
                        )
                    );

                });

            })
            .catch(error => {
                console.error(
                    "Erreur récupération models:",
                    error
                );
            });
    }


    // Type
    typeField.addEventListener(
        "change",
        updateVisibility
    );


    // Application
    applicationField.addEventListener(
        "change",
        function () {

            loadModels(
                this.value
            );

        }
    );


    // Synchroniser model_path
    modelField.addEventListener(
        "change",
        function () {

            if (modelPathField) {
                modelPathField.value = this.value;
            }

        }
    );


    // Initialisation
    updateVisibility();

});
