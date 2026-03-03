(() => {
    const deck = document.querySelector(".node-grid");
    const buttons = Array.from(document.querySelectorAll(".node-btn[data-target]"));
    const fx = document.getElementById("screenFx");

    if (!deck || buttons.length === 0) {
        return;
    }

    let audioCtx;
    let activeIndex = Math.max(0, buttons.findIndex((item) => !(item.disabled || item.classList.contains("disabled"))));
    let wheelLock = false;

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
        }, 170);
    }

    function bumpDeckFx() {
        deck.classList.remove("deck-shift");
        void deck.offsetWidth;
        deck.classList.add("deck-shift");
        setTimeout(() => {
            deck.classList.remove("deck-shift");
        }, 180);
    }

    function resetHoverTilt(card) {
        card.style.setProperty("--hover-rot-x", "0deg");
        card.style.setProperty("--hover-rot-y", "0deg");
    }

    function layoutDeck() {
        buttons.forEach((button, index) => {
            const offset = index - activeIndex;
            const abs = Math.abs(offset);
            const sign = offset === 0 ? 0 : offset > 0 ? 1 : -1;

            const tx = offset * 182 + sign * Math.max(0, abs - 1) * 56;
            const tz = -abs * 132;
            const rotY = offset === 0 ? 0 : offset > 0 ? -38 : 38;
            const scale = Math.max(0.58, 1 - abs * 0.13);
            const opacity = Math.max(0.2, 1 - abs * 0.16);
            const dim = Math.min(0.54, abs * 0.13);
            const blur = Math.min(2.6, abs * 0.72);

            button.style.setProperty("--tx", `${tx}px`);
            button.style.setProperty("--tz", `${tz}px`);
            button.style.setProperty("--rot-y", `${rotY}deg`);
            button.style.setProperty("--scale", `${scale}`);
            button.style.setProperty("--card-opacity", `${opacity}`);
            button.style.setProperty("--card-dim", `${dim}`);
            button.style.setProperty("--card-blur", `${blur}px`);
            button.style.setProperty("--z", `${200 - abs}`);

            button.classList.toggle("active", offset === 0);
            button.classList.toggle("is-left", offset < 0);
            button.classList.toggle("is-right", offset > 0);

            if (offset !== 0) {
                resetHoverTilt(button);
            }
        });
    }

    function clampIndex(next) {
        return Math.max(0, Math.min(buttons.length - 1, next));
    }

    function setActive(nextIndex, withFx = true) {
        const clamped = clampIndex(nextIndex);
        if (clamped === activeIndex) {
            return;
        }
        const previous = buttons[activeIndex];
        if (previous) {
            resetHoverTilt(previous);
        }

        activeIndex = clamped;
        layoutDeck();

        if (withFx) {
            bumpDeckFx();
            beep(86 + activeIndex * 2, 0.038, 0.012, "triangle");
        }
    }

    buttons.forEach((button, index) => {
        button.addEventListener("mouseenter", () => {
            if (index !== activeIndex) {
                setActive(index, false);
            }
            beep(82, 0.03, 0.01, "square");
        });

        button.addEventListener("mousemove", (event) => {
            if (index !== activeIndex) {
                return;
            }
            const rect = button.getBoundingClientRect();
            const x = (event.clientX - rect.left) / rect.width - 0.5;
            const y = (event.clientY - rect.top) / rect.height - 0.5;
            button.style.setProperty("--hover-rot-y", `${x * 8}deg`);
            button.style.setProperty("--hover-rot-x", `${-y * 7}deg`);
        });

        button.addEventListener("mouseleave", () => {
            resetHoverTilt(button);
        });

        button.addEventListener("click", (event) => {
            event.preventDefault();

            if (button.classList.contains("disabled") || button.disabled) {
                beep(42, 0.08, 0.02, "triangle");
                return;
            }

            if (index !== activeIndex) {
                setActive(index);
                return;
            }

            flickerTo(button.dataset.target || "");
        });
    });

    deck.addEventListener(
        "wheel",
        (event) => {
            event.preventDefault();
            if (wheelLock) {
                return;
            }

            const delta = Math.abs(event.deltaY) > Math.abs(event.deltaX) ? event.deltaY : event.deltaX;
            if (delta === 0) {
                return;
            }

            wheelLock = true;
            setActive(activeIndex + (delta > 0 ? 1 : -1));
            setTimeout(() => {
                wheelLock = false;
            }, 120);
        },
        { passive: false }
    );

    window.addEventListener("keydown", (event) => {
        if (event.target instanceof HTMLElement) {
            const tag = event.target.tagName.toLowerCase();
            if (["input", "textarea", "select"].includes(tag) || event.target.isContentEditable) {
                return;
            }
        }

        if (event.code === "ArrowRight") {
            event.preventDefault();
            setActive(activeIndex + 1);
        } else if (event.code === "ArrowLeft") {
            event.preventDefault();
            setActive(activeIndex - 1);
        } else if (event.code === "Enter") {
            const current = buttons[activeIndex];
            if (!current || current.disabled || current.classList.contains("disabled")) {
                return;
            }
            event.preventDefault();
            flickerTo(current.dataset.target || "");
        }
    });

    layoutDeck();
    deck.classList.add("deck-ready");
})();
