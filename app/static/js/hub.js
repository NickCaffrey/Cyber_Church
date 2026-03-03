(() => {
    const buttons = document.querySelectorAll(".node-btn[data-target]");
    const fx = document.getElementById("screenFx");

    let audioCtx;

    function beep(freq = 95, duration = 0.05, gainValue = 0.02, type = "square") {
        try {
            if (!audioCtx) {
                audioCtx = new (window.AudioContext || window.webkitAudioContext)();
            }
            const now = audioCtx.currentTime;
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.type = type;
            osc.frequency.setValueAtTime(freq, now);
            gain.gain.setValueAtTime(gainValue, now);
            gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);
            osc.connect(gain);
            gain.connect(audioCtx.destination);
            osc.start(now);
            osc.stop(now + duration);
        } catch (_err) {
            // Audio is optional.
        }
    }

    function flickerTo(target) {
        if (!target) {
            return;
        }
        if (fx) {
            fx.classList.add("flicker-on");
        }
        beep(58, 0.12, 0.035, "sawtooth");
        setTimeout(() => {
            window.location.href = target;
        }, 180);
    }

    buttons.forEach((button) => {
        button.addEventListener("mouseenter", () => {
            beep(82, 0.035, 0.012, "square");
        });

        button.addEventListener("click", (event) => {
            event.preventDefault();
            if (button.classList.contains("disabled") || button.disabled) {
                beep(42, 0.08, 0.02, "triangle");
                return;
            }
            flickerTo(button.dataset.target);
        });
    });
})();
