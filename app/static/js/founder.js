(() => {
    const stage = document.querySelector(".founder-stage");
    const connectBtn = document.getElementById("connectBtn");
    const fx = document.getElementById("screenFx");
    const target = stage ? stage.dataset.target : "";

    let isRouting = false;

    function connect() {
        if (isRouting || !target) {
            return;
        }
        isRouting = true;
        if (fx) {
            fx.classList.add("flicker-on");
        }
        setTimeout(() => {
            window.location.href = target;
        }, 170);
    }

    if (connectBtn) {
        connectBtn.addEventListener("click", connect);
    }

    if (stage) {
        stage.addEventListener("dblclick", connect);
    }

    window.addEventListener("keydown", (event) => {
        if (event.key === "Enter") {
            connect();
        }
    });
})();
