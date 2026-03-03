const panel = document.querySelector(".figure-detail-panel");
const flowerBtn = document.getElementById("flowerBtn");
const brainBtn = document.getElementById("brainBtn");
const flowerCount = document.getElementById("flowerCount");
const brainCount = document.getElementById("brainCount");
const message = document.getElementById("tributeMessage");

if (panel) {
    const figureId = panel.dataset.figureId;

    function setMessage(text, isError = false) {
        message.textContent = text;
        message.classList.toggle("error", isError);
    }

    async function postAction(kind, btn) {
        btn.disabled = true;

        try {
            const res = await fetch(`/api/figures/${figureId}/${kind}`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
            });
            const data = await res.json().catch(() => ({}));

            if (!res.ok) {
                setMessage(data.error || "操作失败，请稍后再试。", true);
                btn.disabled = false;
                return;
            }

            flowerCount.textContent = data.flowerCount;
            brainCount.textContent = data.brainPurchaseCount;
            setMessage(data.message || "操作成功。", false);

            setTimeout(() => {
                btn.disabled = false;
            }, 300);
        } catch (error) {
            setMessage("网络错误，请稍后再试。", true);
            btn.disabled = false;
        }
    }

    flowerBtn.addEventListener("click", () => postAction("flower", flowerBtn));
    brainBtn.addEventListener("click", () => postAction("brain", brainBtn));
}
