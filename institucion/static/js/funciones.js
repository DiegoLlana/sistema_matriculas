document.addEventListener("DOMContentLoaded", function () {

    const crearTab = document.getElementById("crear-tab");
    const modificarTab = document.getElementById("modificar-tab");
    const listarTab = document.getElementById("listar-tab");


    const crearSection = document.getElementById("crear-section");
    const modificarSection = document.getElementById("modificar-section");
    const listarSection = document.getElementById("listar-section");


    function showSection(activeSection) {
        crearSection.style.display = "none";
        modificarSection.style.display = "none";
        listarSection.style.display = "none";

        if (activeSection === "crear") {
            crearSection.style.display = "block";
        } else if (activeSection === "modificar") {
            modificarSection.style.display = "block";
        } else if (activeSection === "listar") {
            listarSection.style.display = "block";
        }
    }

    crearTab.addEventListener("click", function () {
        crearTab.classList.add("active");
        modificarTab.classList.remove("active");
        listarTab.classList.remove("active");
        showSection("crear");
    });

    modificarTab.addEventListener("click", function () {
        modificarTab.classList.add("active");
        crearTab.classList.remove("active");
        listarTab.classList.remove("active");
        showSection("modificar");
    });

    listarTab.addEventListener("click", function () {
        listarTab.classList.add("active");
        crearTab.classList.remove("active");
        modificarTab.classList.remove("active");
        showSection("listar");
    });

    showSection("crear");
});

document.addEventListener("DOMContentLoaded", function () {
    const selectNacionalidad = document.getElementById("nacionalidad");
    const otraNacionalidadDiv = document.getElementById("otra-nacionalidad");
    const otraNacionalidadInput = document.getElementById("nacionalidad-otra");

    selectNacionalidad.addEventListener("change", function () {
        if (selectNacionalidad.value === "Otro") {
            otraNacionalidadDiv.style.display = "block";
            otraNacionalidadInput.required = true;
        } else {
            otraNacionalidadDiv.style.display = "none";
            otraNacionalidadInput.required = false; 
            otraNacionalidadInput.value = ""; 
        }
    });
});

document.addEventListener("DOMContentLoaded", function () {
    const tipoSelect = document.getElementById("tipo");
    const formularioAdmin = document.getElementById("formulario-admin");
    const formularioDocente = document.getElementById("formulario-docente");

    function mostrarFormularioSegunTipoUsuario() {
        const tipo = tipoSelect.value;
        
        if (tipo === "admin") {
            formularioAdmin.style.display = "block";
            formularioDocente.style.display = "none";
        } else if (tipo === "docente") {
            formularioAdmin.style.display = "none";
            formularioDocente.style.display = "block";
        }
    }

    tipoSelect.addEventListener("change", mostrarFormularioSegunTipoUsuario);

    mostrarFormularioSegunTipoUsuario();
});