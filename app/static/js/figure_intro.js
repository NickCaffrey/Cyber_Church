(() => {
    const panel = document.getElementById("figureIntro");
    const enterBtn = document.getElementById("introEnterBtn");
    const fx = document.getElementById("screenFx");
    const target = panel ? panel.dataset.target : "";

    if (!panel) {
        return;
    }

    let routing = false;

    function openIntro() {
        panel.classList.add("intro-open");
    }

    function goCore() {
        if (routing || !target) {
            return;
        }
        routing = true;
        if (fx) {
            fx.classList.add("flicker-on");
        }
        setTimeout(() => {
            window.location.href = target;
        }, 170);
    }

    window.requestAnimationFrame(() => {
        setTimeout(openIntro, 120);
    });

    if (enterBtn) {
        enterBtn.addEventListener("click", goCore);
    }

    window.addEventListener("keydown", (event) => {
        if (event.key === "Enter") {
            event.preventDefault();
            goCore();
        }
    });
})();
