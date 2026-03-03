const muyuBtn = document.getElementById("globalMuyuBtn");
const muyuCount = document.getElementById("globalMuyuCount");
const muyuToast = document.getElementById("globalMuyuToast");
const WISDOM_KEY = "cyber_altar_global_wisdom";
let audioCtx;

function readWisdom() {
    const raw = localStorage.getItem(WISDOM_KEY);
    const n = Number.parseInt(raw || "0", 10);
    return Number.isNaN(n) || n < 0 ? 0 : n;
}

function setWisdom(value) {
    localStorage.setItem(WISDOM_KEY, String(value));
    if (muyuCount) {
        muyuCount.textContent = String(value);
    }
}

function playClickTone() {
    try {
        if (!audioCtx) {
            audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        }
        const now = audioCtx.currentTime;
        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.type = "triangle";
        osc.frequency.setValueAtTime(235, now);
        gain.gain.setValueAtTime(0.025, now);
        gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.06);
        osc.connect(gain);
        gain.connect(audioCtx.destination);
        osc.start(now);
        osc.stop(now + 0.06);
    } catch (_err) {
        // Audio is optional.
    }
}

if (muyuBtn && muyuCount && muyuToast) {
    setWisdom(readWisdom());

    muyuBtn.addEventListener("click", () => {
        const current = readWisdom() + 1;
        setWisdom(current);
        playClickTone();

        muyuBtn.classList.remove("tapped");
        void muyuBtn.offsetWidth;
        muyuBtn.classList.add("tapped");

        muyuToast.classList.remove("show");
        void muyuToast.offsetWidth;
        muyuToast.classList.add("show");

        setTimeout(() => {
            muyuToast.classList.remove("show");
            muyuBtn.classList.remove("tapped");
        }, 700);
    });
}
